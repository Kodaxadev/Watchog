# Project Watchog

**Research program:** Topological–Temporal Irreversibility Coupling (H-001)  
**Current testbed:** Four-junction Josephson ring  
**Project status:** Research hypothesis and numerical protocol defined; simulation validation has not yet been completed.  
**Current research specification:** [`PROJECT_WATCHOG_RESEARCH_SPEC_v1.0.md`](./PROJECT_WATCHOG_RESEARCH_SPEC_v1.0.md)

---

## 1. What Project Watchog is

Project Watchog investigates whether the *spatial and temporal organization of irreversible activity* in a complex system can reveal an approaching transition or loss of stability earlier—or more reliably—than measurements of global activity, global irreversibility, or static structure alone.

The central idea is simple to state:

> A complex system may reveal that it is approaching a major change not only through how much activity is occurring, but through where that activity occurs, how it moves, and how it develops in relation to the system's evolving structure.

Watchog is an attempt to turn that idea into a mathematically defined, falsifiable, and reproducible research program.

It is **not currently a product, a validated predictive technology, or a demonstrated physical law**. It is a research hypothesis with a controlled numerical test planned as its first evaluation.

## 2. The question being tested

The working hypothesis, H-001, is called **Topological–Temporal Irreversibility Coupling**.

It proposes that spatially resolved, time-ordered irreversible activity associated with evolving topological structures may contain predictive information about a future transition that is not available from the following information considered separately:

- global temporal irreversibility;
- global topological activity;
- static structural or stability descriptors.

For the first test, the target is a future, completed transition between dynamically characterized winding-sector basins in a four-junction Josephson-ring model.

The key question is not simply whether a pattern appears before a transition. It is whether a prespecified spatial-temporal feature improves **out-of-sample prediction** after fair comparison with global and simpler local measurements.

## 3. Why the first testbed is a Josephson ring

The initial model is a four-junction ring with compact node phases and two arrangements of weak junctions:

1. **Opposite weak links:** junctions 1 and 3 are weaker.
2. **Adjacent weak links:** junctions 1 and 2 are weaker.

The two arrangements have the same total Josephson energy and the same number and strength of weak links. Their placement differs. The model is driven using the frozen node-injection convention defined in the research specification.

This small system is useful because it provides:

- a clearly specified spatial arrangement;
- deterministic stationary states and stability structure to check against;
- phase evolution and winding-sector labels;
- stochastic transitions that can be recorded at junction-level resolution;
- a controlled comparison between two structures without changing the total energy or weak-link count.

The ring is a **testbed**, not the intended limit of the research. A result in this model would establish, at most, evidence for the hypothesis in this model and parameter regime. Broader claims require separate tests in other systems.

## 4. What Watchog is trying to measure

The research separates three kinds of information.

### 4.1 Global temporal irreversibility

Measures how distinguishable a system's observed forward-time behavior is from its appropriately defined time-reversed behavior. The precise time-reversal convention and estimator must be documented for the model being analyzed.

### 4.2 Global topological activity

Measures completed changes between winding-sector basins over a specified time window. A phase crossing at a branch cut is not, by itself, a completed physical transition.

### 4.3 Spatial-temporal coupling

Describes how local irreversible activity is organized in space and time in relation to winding-sector changes. Candidate information may include where events occur, their order and direction, their persistence or clustering, and how local activity develops before a later transition.

The primary predictive comparison asks whether adding one prespecified spatial-temporal coupling feature improves a held-out prediction score beyond a baseline containing global irreversibility, global topological activity, and static structure.

A positive predictive result would not automatically prove a new physical mechanism, establish information-theoretic synergy, or demonstrate a universal principle. Those are stronger claims and require additional evidence.

## 5. Research objectives

Project Watchog has the following objectives, in order:

1. **Specify the model:** keep the equations, sign conventions, units, geometry, drive, and assumptions explicit.
2. **Implement a reproducible simulator:** make the numerical dynamics and all run settings inspectable and reproducible.
3. **Validate the implementation:** test deterministic algebra, noise covariance, equilibrium behavior, event detection, and numerical convergence before interpreting driven results.
4. **Characterize transitions:** record junction-level activity and completed winding-sector basin transitions for both weak-link arrangements.
5. **Test predictive value:** compare a prespecified coupling feature against global and simpler local baselines on independent held-out trajectories.
6. **Attempt to falsify H-001:** report null, negative, and inconclusive results as carefully as positive results.
7. **Test generality only after evidence:** if the first test supports the hypothesis, define a separate protocol for another physical system and review the relevant literature before making broader claims.

## 6. What would count as success

Use the following claim levels. Do not skip from one level to another.

| Level | Evidence required | Permitted conclusion |
|---|---|---|
| **Observation** | A prespecified pattern is found in the evaluated trajectories. | The pattern was observed under the tested conditions. |
| **Prediction** | A prespecified feature improves a proper predictive score on independent, held-out trajectory seeds, with uncertainty and matched baselines. | The feature added predictive value in the tested model and conditions. |
| **Generality / new principle** | The relationship replicates in a different physical system, survives comparison with established measurements, and passes a separate literature and theory review. | A broader principle may be supported, with scope limited to the evidence. |

A successful result in the Josephson-ring simulation would not by itself establish a working detector for electrical grids, batteries, materials, machinery, fluids, biological systems, or any other application. Those are possible future research domains, not demonstrated applications.

## 7. Current model boundaries

The first test is a **numerical stochastic simulation protocol**, not a laboratory experiment.

The frozen v1.0 model is a fixed-external-flux, phase-only, overdamped approximation with scalar damping and additive thermal noise. It does not include:

- capacitive or inertial junction dynamics;
- explicit electromagnetic modes;
- finite-inductance screening;
- a fully specified physical shunt-network noise model;
- a calibrated mapping from generalized model units to measured hardware current, resistance, energy, or time;
- a fabrication or laboratory measurement procedure.

Do not silently add these features or describe the simulation as a calibrated physical device. Any such extension requires a separately reviewed model and protocol version.

## 8. Scientific and engineering rules

Every contributor—human or AI—must follow these rules.

### Evidence before claims

- Separate **derived**, **simulated**, **measured**, **inferred**, and **hypothesized** statements.
- Do not describe H-001 as validated before the required tests pass.
- Do not claim novelty without an appropriate literature review.
- Do not treat citations supporting general methods as evidence that Watchog itself works.

### Preserve the experiment

- Treat the current research specification and the applicable immutable run manifest as the authority for the experiment.
- Do not silently change equations, phase orientation, junction ordering, drive convention, geometry, units, event detector, target, features, thresholds, or statistical endpoints.
- Record every substantive change in a new version with a reason, impact assessment, and statement of which tests or data must be regenerated.
- Keep exploratory and confirmatory data separate. Exploratory outcomes must not leak into confirmatory evaluation.

### Make results reproducible

- Record source revision, configuration and data hashes, software/runtime versions, random seeds, parameter values, commands, and exclusions.
- Use independent trajectory seeds for training, validation, and final testing. Do not split neighboring samples from one trajectory across those partitions.
- Retain failed runs and document why any run is excluded.
- Report uncertainty, convergence, calibration, and relevant baseline performance—not just a favorable metric or plot.

### Challenge the hypothesis

Compare any apparent benefit against, at minimum, global activity, irreversibility or dissipation measures, structural stability, geometry identity, simple local event counts, and waiting-time statistics, as specified by the active protocol.

If a simpler descriptor explains the result, report that. If the coupling feature fails the preregistered test, report the failure. Do not search post hoc for a replacement feature and present it as confirmatory evidence.

### Keep the implementation auditable

- Prefer small modules with one clear responsibility.
- Keep simulator code blocks and source files within the project's 400-line limit.
- Keep equations and numerical conventions traceable from implementation back to the research specification.
- Add tests for mathematical identities and synthetic event-detector cases, not only end-to-end runs.

## 9. Project stages and evidence gates

The intended sequence is:

1. **Protocol review and versioning** — resolve specification issues and record all remaining protocol decisions.
2. **Deterministic implementation** — implement the energy, gradient, drive, projection, winding label, and deterministic basin characterization.
3. **Numerical verification** — verify gradients, matrix identities, noise covariance, reproducibility, and time-step refinement.
4. **Equilibrium validation** — at zero drive, test the Boltzmann distribution, equilibrium probability current, entropy-production estimator, winding detection, and convergence.
5. **Driven validation** — establish stationarity and reliable completed-transition detection under nonzero drive.
6. **Exploratory characterization** — inspect parameter behavior and choose justified settings without treating exploratory outcomes as confirmatory evidence.
7. **Manifest freeze** — lock the parameter grid, detector, feature extraction, prediction horizon, sample sizes, models, endpoints, uncertainty method, and stop rules.
8. **Confirmatory comparison** — run independent trajectories and evaluate the frozen predictive comparison on untouched test seeds.
9. **Independent replication and generality** — only after a supported result, design a separate test in another system.

A failed numerical validation gate is a simulator or protocol failure, not evidence for or against the physical hypothesis. Discovery analysis must not begin until its required validation gates pass or a documented protocol revision explains the deviation.

## 10. Guidance for AI agents and automated contributors

AI systems working in this project should treat this README as **orientation**, not as permission to invent or alter the experiment. The detailed, current research specification and the active run manifest take precedence for technical definitions and acceptance criteria.

Before changing code or research documents:

1. Read this README and the current research specification.
2. Identify the exact milestone and acceptance tests the proposed work supports.
3. Inspect the existing implementation and evidence; do not assume a feature or test exists because a document describes it.
4. State assumptions and uncertainties explicitly. Ask for clarification when a required scientific choice is genuinely unspecified; do not quietly choose a value and call it frozen.
5. Make the smallest auditable change that serves the milestone.
6. Run the relevant tests and report exact commands, results, failures, and unrun tests.
7. Preserve prior records and update the evidence ledger.

AI agents must not:

- fabricate simulation results, measurements, citations, test outputs, or literature coverage;
- claim to have run code or tests that were not executed;
- change frozen scientific choices to make results look better;
- use future information when constructing predictive features;
- treat random sample splits as independent trajectory validation;
- relabel exploratory results as confirmatory;
- expand the claim beyond the evidence.

When a task is ambiguous, the safe default is to preserve the existing model and document the unresolved choice rather than make an undocumented scientific decision.

## 11. Current project status

As of **2026-12-01**:

- H-001 has been formulated as a research hypothesis.
- Deterministic foundations and the four-junction model conventions have been documented.
- `PROJECT_WATCHOG_RESEARCH_SPEC_v1.0.md` has been created as the initial numerical research protocol.
- The protocol distinguishes a numerical simulation from a calibrated laboratory experiment.
- The simulator has **not** yet been validated.
- No equilibrium or driven simulation results have been established.
- The predictive claim has **not** been tested.
- No cross-system replication or novelty claim has been established.
- A specification audit identified items that should be clarified in a subsequent version before confirmatory runs, including implementation-level noise-covariance wording, source-reference metadata, time-reversal conventions, gauge selection, and basin characterization.

The next practical milestone is to resolve and version those protocol clarifications, then implement and test the deterministic model and projected-noise generator. Do not begin confirmatory discovery analysis until the required numerical gates and immutable manifest are complete.

## 12. Terminology

- **H-001:** The working research hypothesis, Topological–Temporal Irreversibility Coupling.
- **Winding sector:** An integer label derived from the wrapped junction phase differences under the specified flux and orientation convention.
- **Phase-slip candidate:** A phase-branch crossing that may indicate an event but is not automatically a completed transition.
- **Completed transition:** Entry into a different characterized deterministic basin followed by the protocol's required confirmation period.
- **Irreversibility:** A quantified asymmetry between forward and appropriately time-reversed dynamics; its exact physical interpretation depends on the declared reversal convention and model.
- **Spatial-temporal coupling feature:** A prespecified descriptor of how local activity is organized across junctions and time in relation to transitions.
- **Exploratory run:** A run used for development, debugging, or parameter/design decisions, not confirmatory evidence.
- **Confirmatory run:** A run performed under a frozen protocol and manifest for the predeclared evaluation.

## 13. Source of truth and document roles

- **This README:** project purpose, goals, boundaries, contributor expectations, and current status.
- **Research specification:** the detailed mathematical model, validation gates, predictive comparison, falsification rules, and milestone evidence requirements.
- **Run manifest:** the immutable record of numerical and statistical choices for a particular experiment.
- **Source code and tests:** the executable implementation and evidence that specific implementation requirements were checked.
- **Results and evidence ledger:** the record of what was actually run, observed, passed, failed, or remains unknown.

If these documents disagree, do not silently reconcile them. Identify the conflict, preserve the existing record, and resolve it through documented change control.

---

**Project Watchog's standard is not whether a result looks promising. It is whether the result survives explicit tests designed to prove it wrong.**
