import json
import sys

import numpy as np
import pytest

from qec_drift.agent import score


def test_frozen_native_decoder(tmp_path, monkeypatch, capsys):
    submission = tmp_path / "input"
    submission.mkdir()
    (submission / "decoder.cpp").write_text('extern "C" int parity(int a, int b) {return a^b;}')
    (submission / "decoder.py").write_text(
        "import ctypes\nf=ctypes.CDLL('./decoder_native.so').parity\n"
        "def decode(x):\n assert x.shape==(1,2)\n return f(int(x[0,0]), int(x[0,1]))\n"
    )
    batch = tmp_path / "reference.npz"
    np.savez(
        batch,
        det=np.asarray([[0, 0], [0, 1], [1, 1]], bool),
        obs=[0, 1, 1],
        ordinary=[1, 0, 1],
        reference=[0, 1, 0],
    )
    monkeypatch.setattr(sys, "argv", ["score", str(submission), str(batch)])
    score.main()
    receipt = json.loads(capsys.readouterr().out)["paired"]
    assert receipt["errors"] == 1 and receipt["shots"] == 3
    assert receipt["comparisons"]["reference"]["identical_predictions"]
    assert receipt["comparisons"]["ordinary"]["fixed"] == 2
    assert receipt["comparisons"]["ordinary"]["introduced"] == 1
    assert not (submission / "decoder_native.so").exists()


def test_reject_untrusted_files(tmp_path):
    (tmp_path / "decoder.py").write_text("pass")
    (tmp_path / "decoder_native.so").write_text("unexpected")
    with pytest.raises(ValueError):
        score.snapshot(tmp_path)
    (tmp_path / "decoder_native.so").unlink()
    (tmp_path / "decoder.cpp").symlink_to("decoder.py")
    with pytest.raises((OSError, ValueError)):
        score.snapshot(tmp_path)


@pytest.mark.parametrize("extra", ["deploy.npz", "test.npz", "train.npz", "val.npz"])
def test_batch_files_are_never_admitted(tmp_path, extra):
    (tmp_path / "decoder.py").write_text("pass")
    (tmp_path / extra).write_bytes(b"not code")
    with pytest.raises(ValueError, match="Unexpected file"):
        score.snapshot(tmp_path)
    with pytest.raises(ValueError, match="Missing causal evidence"):
        score.causal.compare_runs({}, {})
