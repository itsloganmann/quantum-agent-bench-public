"""Collect one prepared-state readout job on IQM Resonance Garnet."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from math import pi
from pathlib import Path
from uuid import UUID

from protocol import PUBS, REGISTERS, SHOTS, pattern_counts, write_json
from verify import TASK

URL = "https://resonance.iqm.tech"
BACKEND = "garnet"
SOURCE = "iqm-resonance-hardware"
IQM_EVENTS = ("created", "execution_started", "execution_ended", "completed")


def connect():
    from iqm.iqm_client import IQMClient

    if not os.environ.get("IQM_TOKEN"):
        raise RuntimeError("Configure IQM_TOKEN in the local process environment")
    client = IQMClient.from_url(URL, quantum_computer=BACKEND)
    if client.quantum_computer_name.lower() != BACKEND:
        client.close()
        raise RuntimeError("The connection did not select physical Garnet")
    return client


def circuits(qubit):
    from iqm.iqm_client import Circuit, CircuitOperation

    locus = (qubit,)
    batch = []
    for split, label in PUBS:
        operations = []
        if label == "1":
            operations.append(
                CircuitOperation(
                    name="prx",
                    locus=locus,
                    args={"angle": pi, "phase": 0.0},
                )
            )
        for i, register in enumerate(REGISTERS):
            operations.append(CircuitOperation(name="measure", locus=locus, args={"key": register}))
            if i + 1 < len(REGISTERS):
                operations.append(CircuitOperation(name="barrier", locus=locus, args={}))
        batch.append(Circuit(name=f"{TASK}_{split}_{label}", instructions=tuple(operations)))
    return batch


def prepare(client, qubit):
    architecture = client.get_dynamic_quantum_architecture()
    if qubit not in architecture.qubits or any(
        gate not in architecture.gates
        or not any(
            (qubit,) in implementation.loci
            for implementation in architecture.gates[gate].implementations.values()
        )
        for gate in ("prx", "measure")
    ):
        raise ValueError("The selected Garnet qubit lacks the required calibrated operations")
    payload = client.create_circuit_job_definition(
        circuits(qubit),
        calibration_set_id=architecture.calibration_set_id,
        shots=SHOTS,
    )
    return payload, client.get_chip_label()


def submit(client, qubit, destination):
    payload, chip = prepare(client, qubit)
    if not chip or "mock" in chip.lower() or "simulat" in chip.lower():
        raise ValueError("Expected an identified physical Garnet chip")
    destination.mkdir(mode=0o700)
    path = destination / "circuits.json"
    write_json(path, payload.model_dump(mode="json"))
    write_json(
        destination / "dispatch.json",
        {
            "task": TASK,
            "backend": BACKEND,
            "physical_qubit": qubit,
            "circuit_file": path.name,
            "circuit_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "chip": chip,
            "calibration_set_id": str(payload.calibration_set_id),
            "pubs": PUBS,
            "shots_per_pub": SHOTS,
        },
    )
    # Keep one normal job. On an interrupted submission, recover it by the sealed request.
    job = client.submit_circuit_job(payload)
    write_json(destination / "job.json", {"job_id": str(job.job_id)})
    return str(job.job_id)


def pub_patterns(measurements):
    if set(measurements) != set(REGISTERS):
        raise ValueError("Garnet did not return all three planned measurement keys")
    reads = []
    for name in REGISTERS:
        rows = measurements[name]
        if len(rows) != SHOTS or any(
            len(row) != 1 or type(row[0]) is not int or row[0] not in (0, 1) for row in rows
        ):
            raise ValueError("Unexpected Garnet measurement shape or values")
        reads.append([str(row[0]) for row in rows])
    return ["".join(bits) for bits in zip(*reads, strict=True)]


def collect(client, destination):
    dispatch = json.loads((destination / "dispatch.json").read_bytes())
    path = destination / "circuits.json"
    if (
        dispatch["task"] != TASK
        or dispatch["backend"] != BACKEND
        or dispatch["pubs"] != [list(pub) for pub in PUBS]
        or dispatch["shots_per_pub"] != SHOTS
        or dispatch["chip"] != client.get_chip_label()
        or hashlib.sha256(path.read_bytes()).hexdigest() != dispatch["circuit_sha256"]
    ):
        raise ValueError("The selected hardware and sealed circuit request differ")
    job_id = UUID(json.loads((destination / "job.json").read_bytes())["job_id"])
    job = client.get_job(job_id)
    if (
        job.job_id != job_id
        or job.wait_for_completion(timeout_secs=900, polling_interval=5) != "completed"
    ):
        raise RuntimeError("The recorded Garnet job has not completed")
    if job.payload().model_dump(mode="json") != json.loads(path.read_bytes()):
        raise ValueError("The service-reported payload differs from the sealed request")
    timeline = {entry.status: entry.timestamp for entry in job.job_data.timeline}
    if not all(key in timeline for key in IQM_EVENTS):
        raise ValueError("The provider receipt does not establish physical execution")
    duration = (timeline["execution_ended"] - timeline["execution_started"]).total_seconds()
    if (
        duration <= 0
        or str(job.job_data.compilation.calibration_set_id) != dispatch["calibration_set_id"]
    ):
        raise ValueError("Missing physical execution duration or matching calibration identity")
    results = job.result()
    if results is None or len(results) != len(PUBS):
        raise ValueError("Expected four distinct provider circuit results")
    rows = []
    for index, ((split, label), item) in enumerate(zip(PUBS, results, strict=True)):
        patterns = pub_patterns(item)
        rows.append(
            {
                "pub_index": index,
                "split": split,
                "preparation": label,
                "counts": pattern_counts(patterns),
                "bitstrings": patterns,
            }
        )
    write_json(
        destination / "capture.json",
        {
            **dispatch,
            "source": SOURCE,
            "job_id": str(job_id),
            "timestamps": {
                "created": timeline["created"].isoformat(),
                "running": timeline["execution_started"].isoformat(),
                "finished": timeline["completed"].isoformat(),
                "execution_ended": timeline["execution_ended"].isoformat(),
            },
            "usage": {"quantum_seconds": duration},
            "pub_results": rows,
        },
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("preflight", "submit", "collect"))
    parser.add_argument("qubit")
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    client = connect()
    try:
        if args.action == "preflight":
            prepare(client, args.qubit)
            print(f"Physical Garnet, {args.qubit}, one job with four batches of {SHOTS} shots")
        elif args.action == "submit":
            print(submit(client, args.qubit, args.archive))
        else:
            collect(client, args.archive)
    finally:
        client.close()


if __name__ == "__main__":
    main()
