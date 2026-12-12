#!/usr/bin/env python3
"""Recover genus graphs, validate official solutions, and run serial multi_genus.

This script deliberately uses no generic MIP solve.  The external exact-genus
executable is serial and each invocation is protected by an explicit timeout.
"""

from __future__ import annotations

import argparse
import collections
import gzip
import hashlib
import math
from pathlib import Path
import re
import subprocess
import tarfile
import time


INSTANCES = (
    "genus-g31-8",
    "genus-sym-g31-8",
    "genus-sym-grafo5708-48",
    "genus-g61-25",
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def parse_mps(path: Path) -> dict:
    section = None
    row_type: dict[str, str] = {}
    rhs: collections.defaultdict[str, float] = collections.defaultdict(float)
    coefficients: collections.defaultdict[str, dict[str, float]] = collections.defaultdict(dict)
    objective: dict[str, float] = {}
    variables: set[str] = set()
    lower: collections.defaultdict[str, float] = collections.defaultdict(float)
    upper: collections.defaultdict[str, float] = collections.defaultdict(lambda: math.inf)
    integer: set[str] = set()
    integer_mode = False

    with gzip.open(path, "rt", encoding="latin1") as stream:
        for line in stream:
            words = line.split()
            if not words:
                continue
            if words[0] in {"NAME", "ROWS", "COLUMNS", "RHS", "RANGES", "BOUNDS", "ENDATA"}:
                section = words[0]
                continue
            if section == "ROWS":
                row_type[words[1]] = words[0]
            elif section == "COLUMNS":
                if len(words) > 1 and words[1] == "'MARKER'":
                    integer_mode = words[2] == "'INTORG'"
                    continue
                variable = words[0]
                variables.add(variable)
                if integer_mode:
                    integer.add(variable)
                for i in range(1, len(words), 2):
                    row, value = words[i], float(words[i + 1])
                    if row_type.get(row) == "N":
                        objective[variable] = value
                    else:
                        coefficients[row][variable] = value
            elif section == "RHS":
                for i in range(1, len(words), 2):
                    rhs[words[i]] = float(words[i + 1])
            elif section == "BOUNDS":
                bound_type, _, variable = words[:3]
                value = float(words[3]) if len(words) > 3 else None
                variables.add(variable)
                if bound_type == "UP":
                    upper[variable] = value
                elif bound_type == "LO":
                    lower[variable] = value
                elif bound_type == "FX":
                    lower[variable] = upper[variable] = value
                elif bound_type == "FR":
                    lower[variable], upper[variable] = -math.inf, math.inf
                elif bound_type == "MI":
                    lower[variable] = -math.inf
                elif bound_type == "BV":
                    lower[variable], upper[variable] = 0.0, 1.0
                    integer.add(variable)

    edges = set()
    for variable in variables:
        match = re.fullmatch(r"c0_(\d+)_(\d+)", variable)
        if match:
            edges.add(tuple(sorted(map(int, match.groups()))))
    vertices = sorted({vertex for edge in edges for vertex in edge})
    adjacency = {vertex: set() for vertex in vertices}
    for u, v in edges:
        adjacency[u].add(v)
        adjacency[v].add(u)

    return {
        "row_type": row_type,
        "rhs": rhs,
        "coefficients": coefficients,
        "objective": objective,
        "variables": variables,
        "lower": lower,
        "upper": upper,
        "integer": integer,
        "edges": edges,
        "adjacency": adjacency,
    }


def parse_solution(path: Path) -> tuple[dict[str, float], float | None]:
    values: dict[str, float] = {}
    claimed = None
    with gzip.open(path, "rt", encoding="latin1") as stream:
        for line in stream:
            text = line.strip()
            if not text:
                continue
            if text.startswith("=obj="):
                claimed = float(text.split()[-1])
                continue
            if text.startswith("#"):
                continue
            words = text.split()
            if len(words) >= 2:
                values[words[0]] = float(words[1])
    return values, claimed


def validate_solution(model: dict, sparse_values: dict[str, float]) -> dict:
    values = {variable: sparse_values.get(variable, 0.0) for variable in model["variables"]}
    unknown = sorted(set(sparse_values) - model["variables"])
    objective = sum(coefficient * values[variable] for variable, coefficient in model["objective"].items())

    max_bound_violation = (0.0, None)
    max_integrality_violation = (0.0, None)
    for variable, value in values.items():
        bound_violation = max(model["lower"][variable] - value, value - model["upper"][variable], 0.0)
        if bound_violation > max_bound_violation[0]:
            max_bound_violation = (bound_violation, variable)
        if variable in model["integer"]:
            integrality_violation = abs(value - round(value))
            if integrality_violation > max_integrality_violation[0]:
                max_integrality_violation = (integrality_violation, variable)

    max_row_violation = (0.0, None, None, None, None)
    for row, kind in model["row_type"].items():
        if kind == "N":
            continue
        activity = sum(
            coefficient * values[variable]
            for variable, coefficient in model["coefficients"][row].items()
        )
        right = model["rhs"][row]
        if kind == "E":
            violation = abs(activity - right)
        elif kind == "G":
            violation = max(0.0, right - activity)
        else:
            violation = max(0.0, activity - right)
        candidate = (violation, row, kind, activity, right)
        if candidate[0] > max_row_violation[0]:
            max_row_violation = candidate

    return {
        "objective": objective,
        "unknown": unknown,
        "specified": len(sparse_values),
        "default_zero": len(model["variables"] - sparse_values.keys()),
        "max_bound_violation": max_bound_violation,
        "max_integrality_violation": max_integrality_violation,
        "max_row_violation": max_row_violation,
    }


def rotation_from_solution(model: dict, sparse_values: dict[str, float]) -> dict[int, list[int]]:
    rotation: dict[int, list[int]] = {}
    for vertex, neighbors in model["adjacency"].items():
        if len(neighbors) == 3:
            pattern = re.compile(rf"p{vertex}_(\d+)_(\d+)_(\d+)")
            choices = []
            for name in model["variables"]:
                match = pattern.fullmatch(name)
                if match:
                    choices.append((name, tuple(map(int, match.groups()))))
            if len(choices) != 1:
                raise ValueError(f"Expected one degree-3 rotation variable for vertex {vertex}")
            name, (a, b, c) = choices[0]
            rotation[vertex] = [a, b, c] if sparse_values.get(name, 0.0) > 0.5 else [a, c, b]
            continue

        successor = {}
        pattern = re.compile(rf"p{vertex}_(\d+)_(\d+)")
        for name, value in sparse_values.items():
            match = pattern.fullmatch(name)
            if match and value > 0.5:
                predecessor, following = map(int, match.groups())
                successor[predecessor] = following
        if len(successor) != len(neighbors):
            raise ValueError(f"Incomplete rotation at vertex {vertex}: {successor}")
        start = min(neighbors)
        order = [start]
        while successor[order[-1]] != start:
            order.append(successor[order[-1]])
            if len(order) > len(neighbors):
                raise ValueError(f"Noncyclic rotation at vertex {vertex}")
        if len(order) != len(neighbors):
            raise ValueError(f"Short rotation at vertex {vertex}")
        rotation[vertex] = order
    return rotation


def trace_faces(rotation: dict[int, list[int]]) -> list[list[tuple[int, int]]]:
    successor = {}
    for vertex, order in rotation.items():
        for index, predecessor in enumerate(order):
            successor[(predecessor, vertex)] = (vertex, order[(index + 1) % len(order)])
    unseen = set(successor)
    faces = []
    while unseen:
        dart = next(iter(unseen))
        face = []
        while dart in unseen:
            unseen.remove(dart)
            face.append(dart)
            dart = successor[dart]
        if dart != face[0]:
            raise ValueError("Face tracing did not close at its initial dart")
        faces.append(face)
    return faces


def check_rotation(model: dict, rotation: dict[int, list[int]]) -> dict:
    rotation_edges = {
        tuple(sorted((vertex, neighbor)))
        for vertex, order in rotation.items()
        for neighbor in order
    }
    faces = trace_faces(rotation)
    n = len(rotation)
    m = len(model["edges"])
    genus_numerator = 2 - n + m - len(faces)
    return {
        "edge_exact": rotation_edges == model["edges"],
        "faces": faces,
        "genus": genus_numerator // 2,
        "genus_numerator": genus_numerator,
        "dart_total": sum(map(len, faces)),
    }


def check_face_assignment(model: dict, sparse_values: dict[str, float], rotation: dict[int, list[int]]) -> dict:
    """Compare positive c<i>_<u>_<v> variables with traced face dart sets."""
    selected = {
        int(match.group(1))
        for name, coefficient in model["objective"].items()
        if (match := re.fullmatch(r"x(\d+)", name)) and sparse_values.get(name, 0.0) > 0.5
    }
    assigned: collections.defaultdict[int, set[tuple[int, int]]] = collections.defaultdict(set)
    for name, value in sparse_values.items():
        match = re.fullmatch(r"c(\d+)_(\d+)_(\d+)", name)
        if match and value > 0.5:
            face, u, v = map(int, match.groups())
            assigned[face].add((u, v))
    traced = trace_faces(rotation)
    assigned_multiset = collections.Counter(frozenset(assigned[index]) for index in selected)
    traced_multiset = collections.Counter(frozenset(face) for face in traced)
    return {
        "selected_indices": sorted(selected),
        "positive_c_indices": sorted(index for index, darts in assigned.items() if darts),
        "selected_count": len(selected),
        "traced_count": len(traced),
        "exact_dart_set_match": assigned_multiset == traced_multiset,
    }


def multicode(model: dict) -> bytes:
    n = len(model["adjacency"])
    if sorted(model["adjacency"]) != list(range(n)):
        raise ValueError("multi_genus encoder requires consecutive zero-based vertices")
    code = bytearray([n])
    for u in range(n - 1):
        code.extend(v + 1 for v in sorted(model["adjacency"][u]) if v > u)
        code.append(0)
    return bytes(code)


def decode_rotation(code: bytes) -> dict[int, list[int]]:
    if not code:
        raise ValueError("Empty embedding output")
    n = code[0]
    position = 1
    rotation = {}
    for vertex in range(n):
        order = []
        while position < len(code) and code[position] != 0:
            order.append(code[position] - 1)
            position += 1
        if position >= len(code):
            raise ValueError("Truncated embedding output")
        position += 1
        rotation[vertex] = order
    if position != len(code):
        raise ValueError("Trailing bytes in embedding output")
    return rotation


def run_multi_genus(binary: Path, model: dict, timeout: float, options: list[str] | None = None) -> dict:
    command = [str(binary), *(options or ["w"])]
    started = time.monotonic()
    process = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    try:
        stdout, stderr = process.communicate(multicode(model), timeout=timeout)
        timed_out = False
    except subprocess.TimeoutExpired:
        process.kill()
        stdout, stderr = process.communicate()
        timed_out = True
    elapsed = time.monotonic() - started
    result = {
        "command": command,
        "timeout": timeout,
        "elapsed": elapsed,
        "returncode": process.returncode,
        "timed_out": timed_out,
        "stdout": stdout,
        "stderr": stderr.decode("utf-8", "replace"),
        "rotation": None,
        "check": None,
    }
    if not timed_out and process.returncode == 0 and stdout and "w" in command[1:]:
        result["rotation"] = decode_rotation(stdout)
        result["check"] = check_rotation(model, result["rotation"])
    return result


def adjacency_text(name: str, model: dict) -> str:
    n, m = len(model["adjacency"]), len(model["edges"])
    degrees = collections.Counter(map(len, model["adjacency"].values()))
    lines = [
        f"# {name}: graph recovered from c0_u_v variables",
        f"# vertices={n} edges={m} degree_histogram={dict(sorted(degrees.items()))}",
    ]
    lines.extend(
        f"{vertex}: {' '.join(map(str, sorted(neighbors)))}"
        for vertex, neighbors in sorted(model["adjacency"].items())
    )
    return "\n".join(lines) + "\n"


def rotation_text(name: str, provenance: str, model: dict, rotation: dict[int, list[int]]) -> str:
    check = check_rotation(model, rotation)
    lengths = sorted(map(len, check["faces"]))
    lines = [
        f"# {name}: orientable rotation system",
        f"# provenance={provenance}",
        f"# edge_exact={check['edge_exact']} faces={len(check['faces'])} dart_total={check['dart_total']} genus={check['genus']}",
        f"# face_lengths={' '.join(map(str, lengths))}",
    ]
    lines.extend(f"{vertex}: {' '.join(map(str, order))}" for vertex, order in sorted(rotation.items()))
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--multi-genus", type=Path, required=True)
    parser.add_argument("--source-archive", type=Path)
    parser.add_argument("--source-file", type=Path)
    parser.add_argument("--north-archive", type=Path)
    parser.add_argument("--rome-archive", type=Path)
    parser.add_argument("--timeout", type=float, default=30.0)
    args = parser.parse_args()

    reports = args.root / "reports"
    logs = args.root / "logs"
    reports.mkdir(exist_ok=True)
    logs.mkdir(exist_ok=True)

    models = {}
    for name in INSTANCES:
        model_path = args.root / "models" / f"{name}.mps.gz"
        model = parse_mps(model_path)
        models[name] = model
        (reports / f"{name}.adjacency.txt").write_text(adjacency_text(name, model))
        (reports / f"{name}.mc").write_bytes(multicode(model))

    for name in ("genus-sym-grafo5708-48", "genus-g61-25"):
        solution_path = args.root / "solutions" / f"{name}.sol.gz"
        values, claimed = parse_solution(solution_path)
        validation = validate_solution(models[name], values)
        rotation = rotation_from_solution(models[name], values)
        rotation_check = check_rotation(models[name], rotation)
        face_assignment_check = check_face_assignment(models[name], values, rotation)
        (reports / f"{name}.official-rotation.txt").write_text(
            rotation_text(name, "official MIPLIB incumbent solution", models[name], rotation)
        )
        log_lines = [
            f"instance={name}",
            f"model_sha256={sha256(args.root / 'models' / f'{name}.mps.gz')}",
            f"solution_sha256={sha256(solution_path)}",
            f"claimed_objective={claimed}",
            f"computed_objective={validation['objective']}",
            f"solution_entries={validation['specified']}",
            f"default_zero_variables={validation['default_zero']}",
            f"unknown_variables={validation['unknown']}",
            f"max_bound_violation={validation['max_bound_violation']}",
            f"max_integrality_violation={validation['max_integrality_violation']}",
            f"max_row_violation={validation['max_row_violation']}",
            f"rotation_edge_exact={rotation_check['edge_exact']}",
            f"rotation_faces={len(rotation_check['faces'])}",
            f"rotation_face_lengths={sorted(map(len, rotation_check['faces']))}",
            f"rotation_dart_total={rotation_check['dart_total']}",
            f"rotation_genus={rotation_check['genus']}",
            f"selected_face_indices={face_assignment_check['selected_indices']}",
            f"positive_c_face_indices={face_assignment_check['positive_c_indices']}",
            f"face_assignment_exact_dart_set_match={face_assignment_check['exact_dart_set_match']}",
        ]
        (logs / f"{name}.official-solution-validation.log").write_text("\n".join(log_lines) + "\n")

    # The two symmetry twins share a graph, so only one exact run is needed.
    for name in ("genus-g31-8", "genus-sym-grafo5708-48", "genus-g61-25"):
        result = run_multi_genus(args.multi_genus, models[name], args.timeout)
        log_lines = [
            f"instance={name}",
            "algorithm=multi_genus (serial)",
            f"command={' '.join(result['command'])}",
            f"stdin=multicode recovered from {name}.mps.gz c0_u_v variables",
            f"timeout_seconds={result['timeout']}",
            f"elapsed_seconds={result['elapsed']:.6f}",
            f"timed_out={result['timed_out']}",
            f"returncode={result['returncode']}",
            "stderr_begin",
            result["stderr"].rstrip(),
            "stderr_end",
        ]
        if result["check"] is not None:
            check = result["check"]
            log_lines.extend(
                [
                    f"rotation_edge_exact={check['edge_exact']}",
                    f"rotation_faces={len(check['faces'])}",
                    f"rotation_face_lengths={sorted(map(len, check['faces']))}",
                    f"rotation_dart_total={check['dart_total']}",
                    f"rotation_genus={check['genus']}",
                ]
            )
            (reports / f"{name}.exact-rotation.txt").write_text(
                rotation_text(name, "serial multi_genus exact run", models[name], result["rotation"])
            )
        (logs / f"{name}.multi-genus.log").write_text("\n".join(log_lines) + "\n")

    # Targeted decision checks.  In combination with F, l<g> emits the input
    # graph iff its genus is strictly larger than g.
    for name, bound in (("genus-g31-8", 2), ("genus-g61-25", 9)):
        result = run_multi_genus(
            args.multi_genus, models[name], args.timeout, [f"l{bound}", "F"]
        )
        input_code = multicode(models[name])
        log_lines = [
            f"instance={name}",
            "algorithm=multi_genus (serial decision mode)",
            f"claim_tested=orientable_genus>{bound}",
            f"command={' '.join(result['command'])}",
            f"stdin=reports/{name}.mc",
            f"timeout_seconds={result['timeout']}",
            f"elapsed_seconds={result['elapsed']:.6f}",
            f"timed_out={result['timed_out']}",
            f"returncode={result['returncode']}",
            f"stdout_bytes={len(result['stdout'])}",
            f"stdout_sha256={hashlib.sha256(result['stdout']).hexdigest()}",
            f"stdout_equals_input_multicode={result['stdout'] == input_code}",
            "stderr_begin",
            result["stderr"].rstrip(),
            "stderr_end",
        ]
        (logs / f"{name}.multi-genus-decision-gt-{bound}.log").write_text(
            "\n".join(log_lines) + "\n"
        )

    # Point the symmetric twin to the common graph-level exact computation.
    (logs / "genus-sym-g31-8.multi-genus.log").write_text(
        "instance=genus-sym-g31-8\n"
        "graph_equivalent_to=genus-g31-8\n"
        "equivalence=all 32047 base rows plus 26 WLOG face-ordering rows x0>=...>=x26\n"
        "exact_run=see genus-g31-8.multi-genus.log and genus-g31-8.exact-rotation.txt\n"
    )

    fingerprint_paths = [args.multi_genus]
    if args.source_archive:
        fingerprint_paths.append(args.source_archive)
    if args.source_file:
        fingerprint_paths.append(args.source_file)
    if args.north_archive:
        fingerprint_paths.append(args.north_archive)
    if args.rome_archive:
        fingerprint_paths.append(args.rome_archive)
    lines = [
        "source_project=SanderGi/Genus",
        "build_command=gcc -O3 -DLONG -march=native -o multi_genus multi_genus.c -lm",
    ]
    lines.extend(f"sha256 {sha256(path)} {path}" for path in fingerprint_paths)
    for name in INSTANCES:
        lines.append(f"sha256 {sha256(args.root / 'models' / f'{name}.mps.gz')} models/{name}.mps.gz")
    for name in ("genus-sym-grafo5708-48", "genus-g61-25"):
        lines.append(
            f"sha256 {sha256(args.root / 'solutions' / f'{name}.sol.gz')} "
            f"solutions/{name}.sol.gz"
        )
    (reports / "genus-source-fingerprint.txt").write_text("\n".join(lines) + "\n")

    original_dir = reports / "original-graphs"
    original_dir.mkdir(exist_ok=True)
    archive_members = []
    if args.north_archive:
        archive_members.extend(
            [
                (args.north_archive, "graphdrawing/data/graphs/north/g.31.8.graphml"),
                (args.north_archive, "graphdrawing/data/graphs/north/g.61.25.graphml"),
            ]
        )
    if args.rome_archive:
        archive_members.append(
            (
                args.rome_archive,
                "graphdrawing/data/graphs/rome-lib/graficon48nodi/grafo5708.48",
            )
        )
    for archive, member in archive_members:
        with tarfile.open(archive, "r:gz") as bundle:
            stream = bundle.extractfile(member)
            if stream is None:
                raise FileNotFoundError(f"Missing {member} in {archive}")
            (original_dir / Path(member).name).write_bytes(stream.read())


if __name__ == "__main__":
    main()
