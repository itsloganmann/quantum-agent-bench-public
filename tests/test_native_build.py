import pytest
from qec_drift.agent import native, sandbox


def test_optional_native_stage(tmp_path):
    assert not native.build(tmp_path)
    (tmp_path / "decoder.cpp").write_text(
        '#include <vector>\nextern "C" int test() { return std::vector<int>{7}.at(0); }'
    )
    assert native.build(tmp_path)
    status, out = sandbox.run(
        ["-I", "-c", "import ctypes; assert ctypes.CDLL('./decoder_native.so').test() == 7"],
        tmp_path,
        10,
        fork=False,
        writable_work=False,
    )
    assert status == 0, out
    with pytest.raises(ValueError, match="Reserved"):
        native.build(tmp_path)


def test_source_does_not_get_access_to_other_files(tmp_path):
    work = tmp_path / "work"
    work.mkdir()
    hidden = tmp_path / "grader.hpp"
    hidden.write_text("int private_record = 2;")
    (work / "decoder.cpp").symlink_to(hidden)
    with pytest.raises(ValueError, match="regular"):
        native.build(work)
    (work / "decoder.cpp").unlink()
    (work / "decoder.cpp").write_text(f'#include "{hidden}"')
    with pytest.raises(ValueError, match="compilation failed"):
        native.build(work)
    assert not (work / "decoder_native.so").exists()


@pytest.mark.parametrize("use_work", [True, False])
def test_do_not_allow_scratch_executables(tmp_path, use_work):
    work = tmp_path / "work"
    work.mkdir()
    other = tmp_path / "scratch"
    other.mkdir()
    program = (work if use_work else other) / "tool"
    program.touch()
    with pytest.raises(ValueError, match="Compiler tools"):
        sandbox.run(["-c", "pass"], work, 5, write=[other], _tools=[program])
