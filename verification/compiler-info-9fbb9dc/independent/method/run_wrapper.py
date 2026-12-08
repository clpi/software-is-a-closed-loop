#!/usr/bin/env python3
"""Independent cold public-policy check with literal expected results."""
import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import subprocess
import time

LEAN = Path("/workspace/scratch/fd71d82d18da/recovered-toolchains/independent/lean-4.19.0-linux/bin/lean")


def same(actual, expected):
    if type(actual) is not type(expected):
        return False
    if isinstance(expected, list):
        return len(actual) == len(expected) and all(same(a, b) for a, b in zip(actual, expected))
    if isinstance(expected, dict):
        return actual.keys() == expected.keys() and all(same(actual[k], expected[k]) for k in expected)
    return actual == expected


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("pin")
    parser.add_argument("checkout", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    root = args.checkout.resolve()
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    assert git(root, "rev-parse", "HEAD").decode().strip() == args.pin
    assert git(root, "status", "--porcelain") == b""
    inputs = ["aliased-observations.json", "revealed-observations.json",
              "external-redundant-certificate.json", "coordinatewise-worst.json"]
    requests = []
    fingerprints = {}
    for name in inputs:
        relative = "examples/policies/" + name
        raw = (root / relative).read_bytes()
        assert raw == git(root, "show", args.pin + ":" + relative)
        fingerprints[relative] = hashlib.sha256(raw).hexdigest()
        requests.append(json.loads(raw))
    request_path = output / "batch-input.json"
    request_path.write_text(json.dumps(requests, indent=2) + "\n")
    wrapper = root / "tools/repair.py"
    module_lists = [ast.literal_eval(node.value) for node in ast.walk(ast.parse(wrapper.read_text()))
                    if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "modules" for t in node.targets)]
    assert len(module_lists) == 1
    environment = {**os.environ, "LEAN": str(LEAN),
                   "PATH": str(LEAN.parent) + os.pathsep + os.environ.get("PATH", "")}
    command = ["python3", "-I", str(wrapper), str(request_path)]
    started = time.monotonic()
    with (output / "stdout.json").open("w") as stdout, (output / "stderr.log").open("w") as stderr:
        process = subprocess.run(command, cwd=root, env=environment, stdout=stdout, stderr=stderr)
    receipt = {
        "reviewer": "fresh nonauthor final_independent_review",
        "pin": args.pin, "command": command, "exit_code": process.returncode,
        "elapsed_seconds": time.monotonic() - started,
        "input_fixture_sha256": fingerprints,
        "batch_sha256": hashlib.sha256(request_path.read_bytes()).hexdigest(),
        "lean": str(LEAN), "lean_sha256": hashlib.sha256(LEAN.read_bytes()).hexdigest(),
        "runner_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "wrapper_sha256": hashlib.sha256(wrapper.read_bytes()).hexdigest(),
        "cold_build": "The unchanged tools/repair.py creates a fresh temporary directory and compiles every listed public dependency with warnings as errors.",
        "public_module_count": len(module_lists[0]),
        "public_modules": module_lists[0],
        "stdout_sha256": hashlib.sha256((output / "stdout.json").read_bytes()).hexdigest(),
        "stderr_sha256": hashlib.sha256((output / "stderr.log").read_bytes()).hexdigest(),
        "verdict": "FAIL",
    }
    try:
        assert process.returncode == 0, "public wrapper returned nonzero"
        answers = json.loads((output / "stdout.json").read_text())
        assert type(answers) is list and len(answers) == 4
        done = ["done"]
        alias_policy = ["left", ["right", ["left", done]]]
        reveal_policy = ["left", ["both", ["left", done], ["right", ["left", done]]]]
        alias_program = ["action", 0, [[0, ["action", 1, [[0, done]]]]]]
        reveal_program = ["action", 0, [
            [0, ["action", 0, [[0, done]]]],
            [1, ["action", 1, [[0, done]]]],
        ]]
        joint_policy = ["both", done, done]
        dead = ["dead"]
        choose = lambda left, right: ["choose", left, right]
        terminal = lambda score: ["terminal", score]
        alias_game = choose(choose(terminal([9]), choose(terminal([7]), dead)), dead)
        reveal_game = choose(["observe",
            choose(terminal([0]), choose(terminal([7]), dead)),
            choose(terminal([9]), choose(terminal([0]), dead))], dead)
        expected = [
            (1, [7], alias_policy, alias_program, alias_game, 1, "solve"),
            (1, [0], reveal_policy, reveal_program, reveal_game, 1, "solve"),
            (1, [7], alias_policy, alias_program, alias_game, 3, "verify"),
            (2, [10, 10], joint_policy, ["game", joint_policy], requests[3]["game"], 1, "solve"),
        ]
        checked = []
        for index, (d, score, policy, instructions, game, cover_size, operation) in enumerate(expected):
            actual = answers[index]
            fields = {"accepted": True, "kind": "policy", "operation": operation,
                      "dimensions": d, "frontier_size": 1, "cover_size": cover_size,
                      "game": game, "verified_frontier": [[policy, score]],
                      "frontier": [{"controller": instructions, "policy": policy, "score": score}]}
            for key, value in fields.items():
                assert same(actual[key], value), f"{inputs[index]}: {key}"
            if operation == "verify":
                assert same(actual["certificate"], requests[index]["certificate"]), "external certificate not preserved"
            else:
                assert same(actual["certificate"][1], [[policy, score]]), "emitted cover mismatch"
            checked.append({"fixture": inputs[index], "expected_score": score,
                            "expected_policy": policy, "expected_controller": instructions,
                            "checked_fields": list(fields)})
        receipt.update(
            verdict="PASS", cases=checked,
            direct_arithmetic="One hidden observation forces a common last action: risks 9 and 7, so choose action 1 with guarantee 7. Distinct labels permit action 0 after state-1 label and action 1 after state-2 label, both cost 0. The independent external cover is redundant but gives the same 7 frontier. Adversarial vectors (10,0)/(0,10) produce guarantee (10,10) without any joint attaining play.",
            comparison="Recursive JSON type equality: booleans cannot equal natural-number coordinates or metadata.",
        )
    except Exception as error:
        receipt["validation_error"] = repr(error)
    receipt["clean_after"] = git(root, "status", "--porcelain") == b""
    if not receipt["clean_after"]:
        receipt["verdict"] = "FAIL"
    (output / "execution.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt, indent=2), flush=True)
    raise SystemExit(0 if receipt["verdict"] == "PASS" else 1)


if __name__ == "__main__":
    main()

