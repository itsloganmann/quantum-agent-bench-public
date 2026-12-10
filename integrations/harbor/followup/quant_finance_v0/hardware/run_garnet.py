"""Compile a bounded IQM payload, submit it, or recover its existing result."""

import argparse
import hashlib
import json
import os
from math import isfinite, pi, sqrt
from pathlib import Path
from uuid import UUID

from iqm.iqm_client import Circuit, CircuitJobDefinition, CircuitOperation, IQMClient
from qiskit import ClassicalRegister, QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

DEFAULT_SHOTS = 1024
SERVER = "https://resonance.iqm.tech"
DEVICE = "garnet"


def write(path, value):
    with path.open("x") as stream:
        json.dump(value, stream, indent=2)
        stream.write("\n")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def reconstruct(row):
    width = row["width"]
    payoff = row["payoff_qubit"]
    if type(width) is not int or not 3 <= width <= 6 or type(payoff) is not int or not 0 <= payoff < width:
        raise ValueError("Unexpected circuit or payoff qubit width")
    if len(row["gates"]) > 256:
        raise ValueError("Too many gates")
    circuit = QuantumCircuit(width, name=row["name"])
    for entry in row["gates"]:
        gate, qubits, params = entry["gate"], entry["qubits"], entry["parameters"]
        if any(type(q) is not int or not 0 <= q < width for q in qubits):
            raise ValueError("Invalid wire index")
        if gate == "rz" and len(qubits) == len(params) == 1 and isfinite(params[0]):
            circuit.rz(params[0], qubits[0])
        elif gate in {"x", "sx"} and len(qubits) == 1 and not params:
            getattr(circuit, gate)(qubits[0])
        elif gate == "cx" and len(qubits) == 2 and qubits[0] != qubits[1] and not params:
            circuit.cx(*qubits)
        else:
            raise ValueError(f"Unexpected gate {gate}")
    circuit.add_register(ClassicalRegister(1, "payoff"))
    circuit.measure(payoff, 0)
    return circuit


def connect():
    if not os.environ.get("IQM_TOKEN"):
        raise PermissionError("Connect an authorized IQM account in the operator process")
    client = IQMClient.from_url(SERVER, quantum_computer=DEVICE)
    tag = client.get_chip_label().lower()
    if client.quantum_computer_name.lower() != DEVICE or not tag or any(
        word in tag for word in ("mock", "facade", "simulat")
    ):
        client.close()
        raise ValueError("Expected the physical IQM Resonance Garnet device")
    return client


def calibrated_loci(arch, name):
    return {tuple(locus) for impl in arch.gates[name].implementations.values() for locus in impl.loci}


def native_circuit(row, qubits, cz_loci):
    index = {name: i for i, name in enumerate(qubits)}
    edges = sorted({orientation for a, b in cz_loci
                    for orientation in ((index[a], index[b]), (index[b], index[a]))})
    compiled = transpile(reconstruct(row), basis_gates=["rx", "ry", "cz"],
                         coupling_map=CouplingMap(edges), seed_transpiler=20261209, optimization_level=2)
    instructions = []
    measurements = []
    for instruction in compiled.data:
        op = instruction.operation
        locus = tuple(qubits[compiled.find_bit(q).index] for q in instruction.qubits)
        if op.name in {"rx", "ry"}:
            instructions.append(CircuitOperation(
                name="prx", locus=locus, args={"angle": float(op.params[0]),
                                              "phase": 0.0 if op.name == "rx" else pi / 2}
            ))
        elif op.name == "cz":
            directions = (locus, locus[::-1])
            matching_locus = next(direction for direction in directions if direction in cz_loci)
            instructions.append(CircuitOperation(name="cz", locus=matching_locus, args={}))
        elif op.name == "measure":
            measurements.append(locus)
            instructions.append(CircuitOperation(name="measure", locus=locus, args={"key": "payoff"}))
        elif op.name != "barrier":
            raise ValueError(f"Unexpected compiled operation {op.name}")
    if len(measurements) != 1:
        raise ValueError("Expected one terminal payoff measurement")
    return Circuit(name=row["name"], instructions=tuple(instructions)), {
        "compiled_depth": compiled.depth(),
        "two_qubit_gates": int(compiled.count_ops().get("cz", 0)),
        "measurement_key": "payoff",
        "measurement_locus": list(measurements[0]),
    }


def prepare(client, spec, output):
    source = json.loads(spec.read_bytes())
    cases = source["cases"]
    if source["shots_per_circuit"] != DEFAULT_SHOTS or len(cases) != 2 or any(
        len(case["circuits"]) != 2 for case in cases
    ):
        raise ValueError("Expected the fixed two-case, four-circuit pilot")
    plans = [dict(row, case_id=case["case_id"], truth=case["exact_discrete_price"])
             for case in cases for row in case["circuits"]]
    architecture = client.get_dynamic_quantum_architecture()
    rotations = calibrated_loci(architecture, "prx")
    readout = calibrated_loci(architecture, "measure")
    active = {q for q in architecture.qubits if (q,) in rotations & readout}
    available_cz = {pair for pair in calibrated_loci(architecture, "cz") if set(pair) <= active}
    qubits = sorted({q for locus in available_cz for q in locus})
    batch = []
    for plan in plans:
        circuit, details = native_circuit(plan, qubits, available_cz)
        batch.append(circuit)
        plan.pop("gates")
        plan.update(details)
    job = client.create_circuit_job_definition(
        batch, calibration_set_id=architecture.calibration_set_id, shots=DEFAULT_SHOTS
    )
    output.mkdir(mode=0o700)
    write(output / "sealed-circuit-job.json", job.model_dump(mode="json"))
    write(output / "plan.json", {
        "source_sha256": digest(spec),
        "sealed_sha256": digest(output / "sealed-circuit-job.json"),
        "backend": DEVICE,
        "chip": client.get_chip_label(),
        "shot_count_per_circuit": DEFAULT_SHOTS,
        "circuits": plans,
    })


def read_plan(output):
    plan = json.loads((output / "plan.json").read_bytes())
    path = output / "sealed-circuit-job.json"
    if digest(path) != plan["sealed_sha256"] or plan["backend"] != DEVICE:
        raise ValueError("Sealed payload and plan do not match")
    return plan, CircuitJobDefinition.model_validate_json(path.read_bytes())


def submit(client, output):
    if (output / "job.json").exists() or (output / "dispatch-started.json").exists():
        raise FileExistsError("Recover the original job before a submission can be reconciled")
    plan, job = read_plan(output)
    manifest = {
        "sealed_sha256": plan["sealed_sha256"],
        "plan_sha256": digest(output / "plan.json"),
        "source_sha256": plan["source_sha256"],
    }
    write(output / "dispatch-started.json", manifest)
    tracker = client.submit_circuit_job(job)
    write(output / "job.json", {**manifest, "job_id": str(tracker.job_id)})


def wilson(ones, shots):
    z = 1.959963984540054
    p = ones / shots
    scale = 1 + z * z / shots
    center = (p + z * z / (2 * shots)) / scale
    delta = z * sqrt(p * (1 - p) / shots + z * z / (4 * shots * shots)) / scale
    return max(0.0, center - delta), min(1.0, center + delta)


def collect(client, output):
    plan, sealed = read_plan(output)
    recorded = json.loads((output / "job.json").read_bytes())
    dispatch = json.loads((output / "dispatch-started.json").read_bytes())
    manifest = {
        "sealed_sha256": plan["sealed_sha256"],
        "plan_sha256": digest(output / "plan.json"),
        "source_sha256": plan["source_sha256"],
    }
    if dispatch != manifest or any(recorded.get(k) != v for k, v in manifest.items()):
        raise ValueError("Request, source, or pricing decoder differs from the dispatch record")
    expected_id = UUID(recorded["job_id"])
    tracker = client.get_job(expected_id)
    if tracker.wait_for_completion(timeout_secs=120, polling_interval=5) != "completed":
        raise RuntimeError("Physical job is not complete")
    timeline = {entry.status: entry.timestamp for entry in tracker.job_data.timeline}
    if (
        tracker.job_id != expected_id
        or client.get_chip_label() != plan["chip"]
        or tracker.payload().model_dump(mode="json") != sealed.model_dump(mode="json")
    ):
        raise ValueError("Provider receipt differs from the submitted payload")
    if not {"execution_started", "execution_ended", "completed"} <= timeline.keys() or (
        timeline["execution_ended"] <= timeline["execution_started"]
    ):
        raise ValueError("Provider did not record a complete physical execution")
    bundle = tracker.result()
    report = []
    for circuit, measurement in zip(plan["circuits"], bundle, strict=True):
        if set(measurement) != {circuit["measurement_key"]}:
            raise ValueError("Provider returned a different register")
        rows = measurement[circuit["measurement_key"]]
        if len(rows) != DEFAULT_SHOTS or any(list(row) not in ([0], [1]) for row in rows):
            raise ValueError("Expected the exact number of binary payoff shots")
        ones = sum(row[0] for row in rows)
        result = circuit["price_offset"] + circuit["price_multiplier"] * ones / DEFAULT_SHOTS
        interval = [circuit["price_offset"] + circuit["price_multiplier"] * p
                    for p in wilson(ones, DEFAULT_SHOTS)]
        report.append({**circuit, "ones": ones, "shots": DEFAULT_SHOTS, "price": result,
                       "shot_interval_95": interval, "absolute_error": abs(result - circuit["truth"])})
    raw = output / "individual-measurements.json"
    if raw.exists():
        if json.loads(raw.read_bytes()) != bundle:
            raise ValueError("Saved shot data differs from the recorded hardware result")
    else:
        write(raw, bundle)
    write(output / "physical-result.json",
          {"backend": DEVICE, "source": "physical hardware", "job_id": str(expected_id),
           "timestamps": {k: v.isoformat() for k, v in timeline.items()}, "results": report})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["prepare", "submit", "collect"])
    parser.add_argument("output", type=Path)
    parser.add_argument("--spec", type=Path)
    args = parser.parse_args()
    if args.action == "prepare" and not args.spec:
        parser.error("prepare requires the approved synthetic circuit spec")
    client = connect()
    try:
        if args.action == "prepare":
            prepare(client, args.spec, args.output)
        elif args.action == "submit":
            submit(client, args.output)
        else:
            collect(client, args.output)
    finally:
        client.close()


if __name__ == "__main__":
    main()
