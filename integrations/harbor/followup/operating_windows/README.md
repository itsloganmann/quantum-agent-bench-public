# Simulated control pulses and readout under variable operating conditions

Each task has eight operating windows. The agent sees separate calibration observations, several candidate policies, and a short, separately sampled rehearsal for each policy. It chooses one policy per window. The verifier tests that choice on independent simulations. Every window has equal weight.

- **Control pulses.** The agent picks a correction on the three axes of a simulated qubit drive. The score is the fraction of newly simulated gates with fidelity of at least 0.993 to the intended X gate. The single-qubit unitary fidelity follows [Nielsen, Eqs. (3) and (17)](https://arxiv.org/abs/quant-ph/0205035). Independent matrix simulation checks the implemented formula. Random drive variations leave some gates below the fidelity threshold even with a good correction.
- **Readout.** The agent picks a linear rule for assigning a prepared qubit state from its two measurement coordinates, I and Q. The score is the fraction of labels assigned correctly, weighting the two preparations equally. The simulator uses overlapping Gaussian distributions. New windows vary their rotation, offset and covariance.

The known method compares pulse corrections at the measured mean drive and scores readout rules against Gaussian fits to the labeled calibration. The nominal baseline keeps the old setting. On the changed windows, the known method must reduce the nominal failure rate by at least 20% relative during qualification. The best observed policy uses the independent test outcomes for retrospective comparison. Its score helps separate operating variability from points lost through the submitted choice.

These measurements reflect simulated operating conditions and the supplied policy options. The tasks and metrics changed relative to their earlier versions.

## Try a new set of windows in Harbor

Run these commands from the repository root with uv and Docker available.

```sh
umask 077
qab_example_dir=$(mktemp -d)
uv run python -c 'import secrets; print(secrets.token_hex(32))' > "$qab_example_dir/seed"
uv run --with numpy==2.5.4 python integrations/harbor/followup/operating_windows/export.py \
  --seed-file "$qab_example_dir/seed" --output "$qab_example_dir/tasks" \
  --task control-pulses-04 --task readout-01
uvx --from harbor==0.27.0 harbor run \
  -p "$qab_example_dir/tasks/readout-01-operating-windows-v2" -a oracle
```

Keep the generated directory and seed private for scored runs. The agent container sees only the instruction and calibration observations. The verifier receives reference outcomes in a separate, offline container.
