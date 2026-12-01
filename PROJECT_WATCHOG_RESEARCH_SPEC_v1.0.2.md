# Project Watchog Research Specification

**Version:** 1.0.2  
**Date:** 2026-12-01  
**Status:** Conditional approval for simulator development; confirmatory runs remain gated  
**Research record:** H-001, “Topological–Temporal Irreversibility Coupling — Deterministic Foundations and Stochastic Validation Protocol,” supplied 2026-11-30  
**Scope:** Stochastic simulation and validation. This specification does not claim that the phenomenon exists or that a fabricated device has been validated.

## 1. Objective and claim levels

Test whether spatially resolved, time-ordered activity around winding-sector changes adds out-of-sample information about a future completed transition after accounting for total temporal irreversibility, topological activity, and static structure. The primary controlled comparison is a four-junction ring with opposite versus adjacent weak links, under matched drive, flux, temperature, damping, and numerical protocol [H-001 §§1–3, 8–10].

Claims must be reported at one of three levels:

1. **Observation:** a prespecified pattern occurs in evaluated trajectories.
2. **Prediction:** a prespecified descriptor improves performance on held-out trajectory seeds, with uncertainty and matched baselines.
3. **New principle:** the incremental predictive relationship survives a different physical system and cannot be reduced to established measurements. This level is outside v1.0 and requires a separate preregistered protocol and literature review.

No result at one level implies the next. The working hypothesis is falsified for this testbed if the coupling feature fails the held-out incremental test or its advantage is explained by activity, dissipation, structural stability, or a simpler local statistic [H-001 §§10–12].

## 2. Frozen model

### 2.1 State, geometry, and energy

Use four compact node phases \(\theta_i\in\mathbb T\), with the common phase removed (state space \(\mathbb T^3\)). Index nodes and junctions cyclically, \(\theta_5=\theta_1\). Fix the gauge-invariant junction phase and energy as

\[
\psi_i=\theta_{i+1}-\theta_i-A_i,\qquad \sum_{i=1}^4 A_i=\Phi,\qquad
U(\theta)=-\sum_{i=1}^4 E_{J,i}\cos\psi_i.
\]

Use exactly these two energy arrays:

| Geometry | \((E_{J,1},E_{J,2},E_{J,3},E_{J,4})/E_J\) | Weak links |
|---|---|---|
| Opposite | \((0.5,1,0.5,1)\) | 1 and 3 |
| Adjacent | \((0.5,0.5,1,1)\) | 1 and 2 |

The arrays have equal total energy and weak-link count. Use the reproducible node-4 reference gauge \(A=(\Phi,0,0,0)\). Gauge-equivalent choices represent the same model, but v1.0.1 runs use this vector exactly. Junction order and the orientation of \(\Phi\) are fixed as written; do not rotate or relabel a geometry without recording that transformation [H-001 §§2, 6].

### 2.2 Drive convention

Define incidence by \((B\theta)_i=\theta_{i+1}-\theta_i\), junction force \(j_i=E_{J,i}\sin\psi_i\), and applied generalized node-force vector

\[
I_{\rm ext}=I_0(1,0,-1,0)^T.
\]

At a stationary point, \(B^Tj=I_{\rm ext}\), so \(j=(\lambda,\lambda,\lambda+I_0,\lambda+I_0)^T\). If comparing with the earlier centered convention, use \(I_0=2\tilde I_0\), without exception [H-001 §3].

### 2.3 Stochastic dynamics

Let \(P=I_4-\mathbf1\mathbf1^T/4\). Integrate the additive-noise overdamped SDE

\[
\gamma\,d\theta=[-\nabla_\theta U+I_{\rm ext}]dt+
\sqrt{2\gamma k_BT}\,P\,dW,
\]

where \(W\) is a four-component standard Wiener process. Distinguish the right-hand-side noise impulse \(d\eta=\sqrt{2\gamma k_BT}\,P\,dW\), with covariance \(\operatorname{Cov}(d\eta)=2\gamma k_BT P\,dt\), from the phase increment after division by \(\gamma\): \(\operatorname{Cov}(d\theta_{\rm noise})=(2k_BT/\gamma)P\,dt\). In dimensionless time this is \(\operatorname{Cov}(d\theta_{\rm noise})=2\vartheta P\,d\tau\). The implementation covariance test measures the phase increment and must compare it to the latter expression; it may separately test the impulse covariance if it represents that quantity explicitly. The SDE is on the global-phase quotient; the zero eigenvalue in the common-phase direction is intentional. The potential gradient is evaluated using the same incidence convention, \(\nabla_\theta U=B^Tj\) [H-001 §§3, 7].

Use dimensionless variables \(\tau=E_Jt/\gamma\), \(\vartheta=k_BT/E_J\), and \(\iota=I_0/E_J\). Configurations, parameter values, and random seeds must be recorded in dimensionless units, plus any declared conversion to physical units [H-001 §7.1].

### 2.4 Winding label and completed transition

At each sampled state calculate

\[
n(\theta)=\frac{\Phi+\sum_i\operatorname{Arg}(e^{i\psi_i})}{2\pi},
\]

with principal arguments in \((-\pi,\pi]\), consistently applied at the branch cut. Assert that the computed value is integer-valued to numerical tolerance before rounding. A principal-phase branch crossing is only a candidate event. For every tested parameter combination, the manifest must identify and characterize the deterministic attractors and their basins before transition labeling. This characterization must allow for stationary, periodic, or running attractors; a static fixed-point basin map alone is insufficient if the deterministic dynamics exhibit nonstationary attractors. Count a completed transition only after entry into a distinct characterized basin and persistence for the frozen confirmation rule appropriate to that attractor. Record candidate crossings, basin entry, confirmation, reversals, recrossings, junction involvement, direction, duration, and waiting time separately [H-001 §6, §9.2].

## 3. Physical assumptions and limits

The model is a fixed-external-flux, phase-only, overdamped approximation with scalar damping and additive thermal noise. It omits capacitive/inertial dynamics, explicit electromagnetic modes, finite-inductance screening, and the physical shunt-network noise model [H-001 §7]. These are excluded from v1.0 and must not be silently added.

The supplied record does not define a hardware calibration mapping between \(I_0,\gamma,E_J\) and measured current, resistance, and time, nor a fabrication/measurement setup. Therefore v1.0 qualifies a numerical stochastic model, not a laboratory Josephson-ring experiment. Any physical-unit conversion or experimental claim requires a separately reviewed circuit derivation and calibration protocol.

The equilibrium target at zero drive is the Boltzmann density proportional to \(e^{-U/(k_BT)}\) with respect to uniform measure on the compact quotient. This follows for overdamped Langevin dynamics with fluctuation–dissipation matched drift and diffusion; the protocol must test it rather than assume the implementation is correct [H-001 §8; Thompson & Jack, “Dynamical phase transitions in one-dimensional hard-particle systems,” *Phys. Rev. E* 92, 052115 (2015), https://doi.org/10.1103/PhysRevE.92.052115].

Because noise is degenerate in the removed global-phase direction, calculate probability currents and any current-based irreversibility measure only in an orthonormal three-dimensional quotient basis. Do not invert the four-dimensional singular diffusion matrix. For v1.0.2, call the trajectory descriptor **model-level path irreversibility** and its rate **model-level steady path-irreversibility rate**. Define observational reversal as \(\theta^{R}(\tau)=\theta(T-\tau)\), with externally fixed \(\Phi\) and \(I_{\rm ext}\). Do not identify this fixed-parameter, even-coordinate path comparison or its current-based rate with physical thermodynamic entropy production in a superconducting circuit. A physical time-reversal analysis must separately account for phase, flux, and current parity and a validated circuit local-detailed-balance model; it is outside this version. Use the model-level terminology for every simulator observable and acceptance criterion below. Freeze estimator, quotient basis/resolution, and uncertainty procedure before driven outcome analysis [H-001 §§8–10; Martin & Ford, “Stochastic entropy production in diffusive systems,” *J. Phys. A* 53, 255001 (2020), https://doi.org/10.1088/1751-8121/ab78d0].

## 4. Protocol decisions to freeze before the first outcome run

Equations and geometry above are frozen. The following numerical choices are intentionally **not supplied by H-001**. They must be written to a dated, immutable run manifest before looking at transition outcomes; changing one creates a new protocol version and requires rerunning affected validation and evaluation:

- integrator and stochastic interpretation; base step \(\Delta\tau\) and refinement levels;
- values/ranges and sampling grid for \(\vartheta,\iota,\Phi\), and damping normalization;
- initialization and burn-in rule; independent trajectory-seed counts per split, with a sample-size rationale and precision/power target;
- basin solver, basin map, relaxation rule, and transition confirmation duration;
- observation cadence, prediction horizon(s), and feature windows;
- primary coupling descriptor and fixed extraction procedure;
- temporal-irreversibility estimator and topological-activity definition;
- structural baseline variables, matching/caliper rule, and allowable residual imbalance;
- primary prediction model, score, minimum useful predictive improvement and its justification, uncertainty method, significance threshold, and multiplicity correction;
- stopping rule and treatment of trajectories with no observed transitions.

Exploratory runs may debug implementation, test convergence, characterize attractors/basins, and estimate computational feasibility. Their transition outcomes must not enter confirmatory data or feature selection. Confirmatory runs require a frozen manifest and feature/endpoint definitions plus new independent seeds not used during exploration. Until all choices above are recorded, confirmatory discovery runs are not approved.

## 5. Simulation requirements

The implementation must:

- expose the frozen equations, geometry, parameters, seeds, integrator, and output cadence in a machine-readable manifest;
- generate zero-mean Gaussian increments and verify the phase-increment covariance against \((2k_BT/\gamma)P\Delta t\) in dimensional coordinates or \(2\vartheta P\Delta\tau\) in dimensionless coordinates; label any separate impulse-covariance test explicitly;
- preserve compact node phases while maintaining any separate unwrapped coordinates needed for diagnostics;
- compute energy, drift, winding label, and basin labels from shared tested functions;
- save raw trajectory samples or a lossless reproducible representation, event tables, run manifest, software revision, and diagnostics;
- use independent trajectory seeds for training, validation, and final test; never split adjacent samples from one trajectory across these sets;
- retain failed runs and exclusions with reasons. No undocumented filtering or seed replacement.

One module/function must have one auditable responsibility. No source file or code block implementing the simulator may exceed 400 lines, per project instructions.

## 6. Numerical acceptance tests

All validation runs must include code/configuration revision, seeds, sample counts, uncertainty intervals, and machine-readable results. Thresholds below are protocol tolerances, not physical laws.

### 6.1 Deterministic algebra and geometry

- Finite-difference \(\nabla U\) agrees with the analytic gradient over random states and both geometries; maximum relative error \(\le 10^{-7}\) in float64, excluding near-zero reference components (use a declared absolute tolerance there).
- \(\mathbf1^T I_{\rm ext}=0\), \(P\mathbf1=0\), \(P^T=P\), and \(P^2=P\) to float64 roundoff.
- The two geometries have identical \(\sum_iE_{J,i}\), equal weak-link strengths/counts, and exactly the vectors specified in §2.1.
- Reproduce the H-001 zero-flux deterministic thresholds in direct-injection units: opposite-link threshold 1.0 and adjacent-link threshold 1.5 (normalized by \(E_J\)); document branch and constrained-Hessian checks, not just a scalar root [H-001 §§4–5].

### 6.2 Noise and equilibrium

- Empirical projected increment mean is consistent with zero and covariance eigenvalues agree with the target on the three-dimensional subspace within Monte Carlo 99% confidence intervals; common-mode variance is below \(10^{-10}\) of the mean physical-mode variance.
- At \(I_0=0\), compare sampled energy and preregistered observables to an independent reference Boltzmann calculation on \(\mathbb T^3\). The reference method, resolution/error bound, mixing diagnostics, and comparison statistic must be frozen. Require calibrated goodness-of-fit at \(p\ge0.01\) and no practically material discrepancy under the predeclared effect-size bound; a nonsignificant test alone is not a pass.
- Estimate stationary probability current in the quotient basis. Its equilibrium norm and model-level steady path-irreversibility rate estimate must be consistent with zero within a 99% uncertainty interval, and the interval must exclude the preregistered material-artifact bound. State the bound and estimator before the run.
- Across at least three successively halved time steps, equilibrium observables and event rates (where estimable) must agree within combined 99% uncertainty or the preregistered discretization-error tolerance. Report both; do not hide rare-event nonconvergence behind a distributional pass.
- Synthetic trajectories with known branch-cut crossings, returns to the original basin, and confirmed basin changes must yield the expected event labels exactly. Crossings alone must never count as completed transitions.

### 6.3 Driven validation

- Below a selected deterministic threshold, demonstrate stationarity using preregistered rolling-distribution and current diagnostics; state the equilibration and observation windows.
- The model-level steady path-irreversibility rate must be nonnegative within uncertainty; negative values beyond the 99% interval fail the estimator or implementation check.
- Event counts and rates must be stable under time-step refinement and confirmation-duration sensitivity analysis within the predeclared error bounds.
- Both geometries use matched \(\iota,\Phi,\vartheta,\gamma\), integrator, initialization protocol, and observation window. Report deviations and exclusions.

No analysis of the primary predictive hypothesis begins until §§6.1–6.3 pass or a deviation is explicitly recorded as a failed gate.

## 7. Measurements and primary comparison

For every trajectory, record time, compact phases, junction phase differences, energy, basin and winding labels, candidate and completed events, and (when available) quotient-space probability current and model-level path-irreversibility estimates. Preserve junction-resolved event location and timing, not only aggregate counts [H-001 §§9–10].

Primary target: \(Y_{t,H}=1\) if a completed basin transition occurs within preregistered horizon \(H\), else 0. Primary baseline: prespecified temporal irreversibility, global completed-transition activity, and static structural/stability descriptors. Primary augmented model adds the single preregistered spatial-temporal coupling feature. The feature must be computed without future-window leakage.

Primary endpoint: held-out change in a proper predictive score (choose log loss or Brier score in the run manifest) versus the baseline, with uncertainty clustered at trajectory level. Report calibration and discrimination, confidence interval, and baseline performance. Conditional mutual information may be reported as a secondary estimator with its bias/uncertainty controls; it is not by itself evidence of mechanism or synergy. Any additional coupling descriptors/horizons are secondary and multiplicity-adjusted [H-001 §10].

Challenge controls: compare against total activity, the model-level steady path-irreversibility rate, structural stability/soft-mode descriptors, simple local event counts, waiting-time features, and geometry identity. Match global activity and the model-level rate where feasible; otherwise use only a prespecified adjustment with balance diagnostics. Evaluate on seeds untouched by feature selection, threshold selection, and model tuning.

## 8. Falsification and stop rules

The primary Watchog hypothesis is unsupported for this testbed if any of the following holds:

1. The primary coupling feature does not improve the held-out primary score beyond the preregistered minimum useful effect.
2. Its uncertainty interval includes no improvement or the result fails the prespecified statistical criterion.
3. The gain disappears after matching/adjusting for global activity, model-level steady path-irreversibility rate, static stability, or geometry.
4. A simpler local activity or waiting-time feature accounts for the same gain.
5. The effect is unstable across numerical refinement, event-confirmation sensitivity, reasonable preregistered horizons, or independent seeds.
6. The result depends on post hoc feature selection, exclusions, or a particular arbitrary detector threshold.

If any Stage 2 acceptance gate fails, stop discovery claims and repair or revise the model under a new version. A failed gate is evidence about the simulation, not a negative physical result. A valid null result at Stage 4 is reportable and does not authorize unplanned feature searching.

## 9. Milestones and evidence package

| Milestone | Required evidence to close |
|---|---|
| M0 Protocol freeze | This versioned specification; completed immutable manifest for §4 choices; source references; change log. |
| M1 Simulator | Source with modular responsibilities; deterministic algebra/gradient checks; reproducible seeded trajectories; saved manifests and raw outputs. |
| M2 Validation | Results for every §6 gate, uncertainty and convergence reports, event-detector synthetic cases, explicit pass/fail per gate. |
| M3 Observation | Prespecified geometry/drive comparison, junction-level and winding-level traces, no predictive claim. |
| M4 Prediction challenge | Locked feature/model; training/validation/test seed provenance; matched-baseline diagnostics; held-out scores, uncertainty, calibration, multiplicity handling, and falsification decision. |
| M5 Generality (future) | New physical system and separately frozen model/protocol; replication; reduction against existing measurements; literature review before any new-principle claim. |

Every milestone package must include exact commands, software/runtime versions, source and configuration hashes, random seeds, machine-readable data, plots with axis units, and a concise evidence ledger separating observed, inferred, and unverified statements. Preserve negative and failed runs. The geometry comparison covers only the stated weak-link arrangements under the stated drive orientation; it cannot establish a universal placement rule without additional orientation controls.

## 10. Change control and source record

This is v1.0.2, a terminology clarification that preserves the v1.0.1 model and adds no confirmatory outcomes. It consistently names the simulated quantity the model-level steady path-irreversibility rate; it does not claim calibrated thermodynamic entropy production. Corrections to typographical errors may be logged without changing the model. Any change to equations, units, phase orientation, geometry, drive, detector, validation threshold, feature, target, or statistical endpoint requires a new version, a reasoned decision entry, and a statement of which data must be rerun. Do not overwrite prior manifests or results. The v1.0 and v1.0.1 files remain unchanged.

Primary internal model source: H-001, supplied research record dated 2026-11-30, especially §§2–10 and §§11–14. The external references below support the stated equilibrium and stochastic-thermodynamic framework; they do not validate this implementation or the Watchog hypothesis.

## References

- Thompson, I. R. & Jack, R. L. “Dynamical phase transitions in one-dimensional hard-particle systems.” *Physical Review E* 92, 052115 (2015). https://doi.org/10.1103/PhysRevE.92.052115
- Martin, R. J. & Ford, I. J. “Stochastic entropy production in diffusive systems.” *Journal of Physics A: Mathematical and Theoretical* 53, 255001 (2020). https://doi.org/10.1088/1751-8121/ab78d0
