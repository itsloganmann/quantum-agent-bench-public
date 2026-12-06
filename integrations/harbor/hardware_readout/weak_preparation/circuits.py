"""Native IQM circuits used for balanced weak-preparation readout."""

import math

TASK = "hardware-readout-weak-preparation-v3"
REGISTERS = ("first", "second", "third")

ANGLE = math.acos(0.34)

PUBS = (
    ("calibration", "a0"),
    ("evaluation", "b1"),
    ("calibration", "b0"),
    ("evaluation", "a1"),
    ("calibration", "a1"),
    ("evaluation", "b0"),
    ("calibration", "b1"),
    ("evaluation", "a0"),
)


def circuits(qubit):
    from iqm.iqm_client import Circuit, CircuitOperation

    result = []
    locus = (qubit,)
    for split, code in PUBS:
        angle = ANGLE if int(code[1]) == int(code[0] == "b") else math.pi - ANGLE
        operations = [
            CircuitOperation(name="prx", locus=locus, args={"angle": angle, "phase": 0.0})
        ]
        for index, name in enumerate(REGISTERS):
            operations.append(CircuitOperation(name="measure", locus=locus, args={"key": name}))
            if index + 1 < len(REGISTERS):
                operations.append(CircuitOperation(name="barrier", locus=locus, args={}))
        result.append(Circuit(name=f"{TASK}_{split}_{code}", instructions=tuple(operations)))
    return result
