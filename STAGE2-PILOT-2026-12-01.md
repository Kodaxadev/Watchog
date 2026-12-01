# Stage 2 opening checks — exploratory record

**Date:** 2026-12-01  
**Protocol:** Project Watchog Research Specification v1.0.1  
**Status:** Simulator development permitted; equilibrium validation not passed; confirmatory discovery runs not authorized by the protocol.

## Scope and commands

Environment: Python 3.14.3 on Windows PowerShell. The simulator currently uses only the Python standard library. Euler–Maruyama is the exploratory integrator used here; it is not yet frozen for confirmatory runs.

```powershell
$env:PYTHONPATH='D:\ProjectWatchog\src'
python -m unittest discover -s tests -v
python scripts/equilibrium_probe.py --steps 500000 --dt 0.002 --temperature 0.5 --grid 12 --seed 20261201
```

The equilibrium probe output is retained in [zero_drive_opposite_seed_20261201.json](./zero_drive_opposite_seed_20261201.json). The probe is one trajectory and is explicitly exploratory.

## Results

- **4 implementation checks passed:** analytic energy gradient versus finite differences; force balance at H-001's reported zero-flux threshold points for both geometries; integer winding labels over sampled states; projected phase-noise covariance. The force-balance examples do not verify that these values are the stability thresholds; constrained-Hessian validation remains open.
- **Noise implementation check:** 50,000 seeded increments; each empirical covariance entry was within the test's fixed `2.2e-4` smoke-test tolerance of `2 vartheta dt P`; common-mode variance was below `1e-28`. This does not yet satisfy the protocol gate requiring covariance-eigenvalue comparison with Monte Carlo 99% confidence intervals.
- **Equilibrium pilot:** opposite links, zero flux and drive, `vartheta=0.5`, `dt=0.002`, 500,000 steps, 100,000 burn-in steps, 20,000 recorded energy samples. Sample mean energy was `-2.0093083 E_J`; 12³/24³ midpoint Boltzmann quadrature gave `-2.0522498 E_J`, a difference of `+0.0429415 E_J`. The quadrature refinement difference was below `2.4e-14 E_J`.

The energy comparison is **inconclusive**, not a pass or failure: the trajectory is single-seed, the reported block spread is not a calibrated standard error, and mixing/autocorrelation have not been established. Detailed balance, stationary current, zero model-level steady path-irreversibility rate, multi-seed uncertainty, and time-step convergence remain untested. The quadrature implementation in the pilot reuses `model.energy`; an independent direct-formula quadrature check is recorded in the M1 audit.

## Provenance

SHA-256 hashes:

- v1.0 (preserved): `5AB93079718257E75B37F99771B1AD216CFA36247947081C575D4428F95C847A`
- v1.0.1: `0B8C59DDA3946ECA7740F33B31F41E3042E96CF625C1812D5E2C8C4C83A5279D`
- `src/watchog/model.py`: `47860FF0DB49054BC538F209C031545CD53A23CA6FAE01D12BDF05D1294C4BB9`
- `src/watchog/noise.py`: `092B055E98E9729F83140ED90028190846DD1339775F60EB653BFCA7635C691A`
- `src/watchog/integrator.py`: `8DD546A44CC97A0FD0BED598FF173C529B6815CBA128ECBB5951A4D6CC826422`
- `tests/test_core.py`: `41AAC66AAE89C6A96D91567E79666E6747980DB134053075B6E8B81230F584B9`
- `scripts/equilibrium_probe.py`: `579DA0A87110B227C82C764E5A7939903A8B20D9A0B09280A1FF8CE5A69B8DEB`
- Probe JSON: `336EB291CE3BF286497DB756BE9ABD73E36170F6125C9923AF9E459509091AB2`
