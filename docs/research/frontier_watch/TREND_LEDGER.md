# AURA Frontier Watch — Trend Ledger

## December 3 — Transfer diagnosis and computation require closed-loop checks

[Report](2026/2026-12-03.md) · [中文](2026/2026-12-03.zh-CN.md). Material refinement of existing transfer/efficiency hypothesis, not an approved architecture. [Robot transfer](https://arxiv.org/abs/2611.41730v1) separates appearance and physics, shows policy-specific correction and one replication-label reversal; visual features miss physical failure. Thus interface compatibility and visual similarity are insufficient, test causal shift axes separately and jointly. [Relate2Act](https://arxiv.org/abs/2612.02433v1) provides policy-native explicit relationship state but rollout progress errors survive high offline accuracy. [CliffStop](https://arxiv.org/abs/2612.02072v1) shows offline reference-action fidelity can select efficient schedules but cannot guarantee success; one further reduction triggered physical protection. Evaluate matched end-to-end time, clean/target outcome, safety and adaptation memory/compute, rather than proxy-only selection. Counterevidence: simple calibration or current-only control matches richer system; schedule saves compute but worsens target reliability. MONITOR/BACKLOG, no new experiment; retain existing freshness question after sensing acceptance.

---


## November 26 — Refine transfer interfaces: geometry, skill coverage and executor cost

[Issue](2026/2026-11-26.md) · [中文](2026/2026-11-26.zh-CN.md). **Material hypothesis refinement, not an architecture decision.** OmniAct (Nov24 v1/Nov25 v2) learns morphology-conditioned joint actions; Screw Attention (Nov24 v1) instead supplies geometry to compact end-effector control, with frozen perception/language and mesh assumptions. MPQ and Keypose/Dense (Nov24 v1) show that even when skill selection or abstraction works, placement/correction or executor mismatch can dominate failures; offline representation error does not establish closed-loop benefit. Thus the prior transfer-interface hypothesis must distinguish representation compatibility, sensing fidelity, library coverage, selection and physical execution. A small geometry-based system may outperform a larger policy, or lose when geometry is unavailable. Measure entire stack, nonprivileged sensing, matched source/target adaptation and controller costs. [OmniAct](https://arxiv.org/abs/2611.33158v2) · [Screw Attention](https://arxiv.org/abs/2611.32797v1) · [MPQ](https://arxiv.org/abs/2611.32858v1) · [Keypose/Dense](https://arxiv.org/abs/2611.32788v1).

Prediction refinement: [iWAM](https://arxiv.org/abs/2611.33141v1) reports a substantial shifted-DROID loss from discarding future conditioning and recovery via a learned one-pass proxy; not proof that explicit future video or a separate world model is necessary. Match operating-point success and latency, rather than combining success and timing from different action denoising budgets. Include PhysVAM task-value and Z-sight latent-token alternatives. No training or new experiment. MONITOR/BACKLOG.

---

## November 19, 2026 — Transfer-aware policy interfaces are emerging as a separate research axis

**Status: emerging, material hypothesis refinement, not an approved module or experiment.** [Full dated review](2026/2026-11-19.md) · [中文](2026/2026-11-19.zh-CN.md).

New evidence contrasts **InteractVLA (Nov17)**, a frozen flow policy exposed through geometric target guidance and inspectable action chunks; **CoBoVLA (Nov17)**, explicit step/action codes in a 250M learned policy; and **MARS (Nov14)**, stage-conditioned skill routing. Upstream **PEAR (Nov13)** uses robot-use RL inside a reasoning model, whereas **Reins (Nov12)** uses guarded external actions and fresh observations. They represent **competing implementation locations for robot intelligence**: policy-native, policy interface, or external execution structure. None proves arbitrary trained parts are interchangeable. [InteractVLA](https://arxiv.org/abs/2611.22584) · [CoBoVLA](https://arxiv.org/abs/2611.22395) · [PEAR](https://arxiv.org/abs/2611.18562) · [Reins](https://arxiv.org/abs/2611.16632).

**Falsifiable hypothesis:** under a common frozen policy and task, a transparent, versioned geometric/action interface may reduce the target-scene adaptation or correction cost relative to an opaque language-only call, **only when its coordinate frames, action semantics and sensing satisfy compatibility**. An integrated learned policy or cheap retrieval/control may still win, especially after counting tool calls, gradient guidance, calibration and wall time. “Modular software” does **not** imply “interchangeable learned representation” or “transfer accomplished.”

**Evaluation guard:** source/target objects, layouts, sensor configurations, data, robot/action frames and target demonstrations must be explicit, with matched policy, success predicates, full latency and interventions. [Nov13 sensor-bias study](https://arxiv.org/abs/2611.17658) further requires testing **persistent closed-loop calibration bias**, not just random open-loop noise. Compare with Nov12 phantom-progress negative control, without altering M9a.

**Execution:** MONITOR/BACKLOG; no current architecture decision, new experiment or change to Core-authorized M9a commissioning. This entry extends earlier architecture/intervention/transfer trends; it does not invalidate previous evidence.


---



## November 12, 2026 — T17: event-grounded progress, cheap baselines and transfer claims

**Status:** material counterevidence to naive 'more memory/architecture' reasoning; **hypothesis refinement, not implementation mandate**. Sources: [Nov 12 watch](2026/2026-11-12.md), [memory-clock](https://arxiv.org/abs/2611.14488), [kNN](https://arxiv.org/abs/2611.13160), [AMP1](https://arxiv.org/abs/2611.09892), [sensor adapter](https://arxiv.org/abs/2611.13229), [RoboColosseum](https://arxiv.org/abs/2611.02497).

- A temporal memory may confuse idle time with physical progress. **Time elapsed, observations collected, effect evidence, and actual task-state transitions must be distinguished.** A simpler event-indexed representation may suffice; do not mandate a large external state graph.
- Training-free retrieval of demonstration action chunks can score surprisingly well on certain manipulation benchmarks. **Compare against cheap retrieval, no-extra-memory and unchanged-controller controls** before attributing a benchmark gain to reasoning/adaptation.
- Agentic tool controllers are credible alternative routes; their reasoning/tool wall-clock and simulation pause, sensing privilege, external API and human-correction costs must be included in fair comparisons.
- Transfer must be measured by specific **object, scene, dataset, sensing and embodiment axes**, with source/target performance and adaptation budget; successful integration or compression alone is not transfer evidence.
- Small calibrated sensor/semantic correction adapters deserve attention within realistic compute budgets, but a reconstruction or correction-data metric does not automatically mean improved closed-loop manipulation success.

**Status/impact:** preserve active M9a approval boundary. Refine only the *existing proposed* post-M9a evidence-freshness question with null-event/phantom-progress controls. No new experiment authorization. New multiple-route research workbench is a **proposal**, not a deployed system.

---



This file tracks persistent research patterns relevant to AURA-Embodied. It should evolve more slowly than `CURRENT.md`.

## October 19 refinement — freshness, computation timing and actionable collaboration

**Evidence:** [combined decision checkpoint](2026/2026-10-19.md) and [primary-source register](2026/2026-10-19-evidence.md). This entry refines existing T4/T8/T10/T14 rather than declaring a new required architecture.

REMM, TacitVLA and the once-per-episode Fast-VLA address different parts of a shared problem: retained history, current task beliefs and computation on the action critical path. A long history or a fixed task-context cache does not by itself establish that a completion condition is still true. Conversely, useful reasoning supervision does not require every generated reasoning token to precede the current action. Whether a validity check must be synchronous is a task-specific question, not answered by an aggregate inference-speed result.

**Refined testable hypothesis:** keep the information needed for the next physical decision current, and move only demonstrably noncritical computation away from the action path. Compare simple temporal rules, explicit evidence-linked validity and learned context under matched observations and timing budgets. Missing evidence is not the same as observed contradiction.

Robota-Embed adds a concrete action-aware retrieval mechanism to T4, but task-local context improvement does not establish general experience transfer. Artifact readiness and a usable action/episode interface remain prerequisites. The two similarly named FastVLA systems must be tracked separately: fixed task memory versus adaptive visual-token selection.

**Execution consequence:** no new mechanism is inserted into M9a. Evidence freshness/invalidation is a proposed next-checkpoint comparison after sensing acceptance. Intervention-value evaluation remains a strong alternative. Source review, interface fixtures, feasibility checks and annotation design can be allocated as bounded preparation tasks through the [team packet](2026/2026-10-19-team-work.md).

**Evidence caution:** historical strengthening labels below preserve earlier judgments; they are not a claim that every cited paper, release or company number was independently revalidated on October 19. The evidence register explicitly identifies retained upstream leads. Repeated agreement between the two reports is not independent experimental corroboration.

**Naming/status note:** T11 below records the earlier collision concern. Current `ARCHITECTURE.md` already uses AURA publicly, preserves historical AETHER-CL identifiers and treats BAGUETTE as provisional internal naming. Do not reopen that naming decision automatically. Current engineering records include M9a commissioning on the experiment branch; use that record rather than an older main-branch summary.

---

## T1 — From action prediction to governed manipulation-agent loops

**Status:** strengthening strongly

Independent systems increasingly add capabilities around a foundation policy:

- task/subtask state;
- memory;
- bounded execution;
- verification;
- failure attribution;
- replanning;
- recovery;
- persistent adaptation.

Representative signals now include DynaHarness, HELM, CRIS-0, RoboCoach, FineART, RoboICL, FailBank, D²-VLA, and FoldBack.

**AURA interpretation**

The VLA/WAM/policy increasingly looks like one powerful capability inside a larger physical-intelligence loop rather than the entire agent.

**Open question**

Which surrounding capabilities must be explicit, and which can remain latent/integrated inside learned models?

---

## T2 — World models are becoming bounded, actionable, and physically constrained

**Status:** strengthening strongly

Signals:

- Planning Limits: predictive ranking degrades beyond practical planning horizons; nearby subgoals and feedback help.
- RoboCoach: world-model imagination is used for targeted failure diagnosis.
- Magic-W0: structured physical transition modeling is coupled to control.
- CtrlWAM: action/future supervision is made physically consistent.
- ATI-VLA: predictive representations are aligned with action generation.
- VPP2: manipulation-specific video pretraining and a distilled visual planner are used for action generation.
- CRIS-0: predicted action consequences are compared against physical outcomes during execution.

**AURA interpretation**

A world model should not automatically be treated as the long-horizon planner.

Current stronger hypothesis:

```
long-horizon task reasoning
    -> nearby subgoal / candidate action
    -> bounded physical prediction
    -> action selection / verification
    -> execute
    -> reobserve / update state
```

World models should be evaluated by whether they improve physical decisions, not by visual fidelity alone.

---

## T3 — Recovery and learning are separate capabilities

**Status:** strengthening

Signals:

- DynaHarness emphasizes monitored execution, failure attribution, and recovery/replanning.
- HELM performs rollback/replanning around a verifier.
- FoldBack repairs a failed trajectory segment while preserving successful progress.
- RoboCoach uses failure localization to decide what new supervision to collect.
- FailBank turns useful runtime corrections into persistent policy updates.
- Online-ES uses failed trajectories as negative feedback.

**AURA interpretation**

A system can recover successfully and still fail to improve.

Distinguish:

- **Recovery:** survive the current failure.
- **Learning:** reduce the probability or cost of repeating it later.

AURA should test both explicitly.

---

## T4 — Embodied memory is decomposing into functional alternatives

**Status:** strengthening

Signals:

- D²-VLA: persistent history plus fast recent-state memory.
- FineART: explicit next-subtask/task-progress representation.
- RoboICL: episodic interaction memory.
- HELM: retrieved keyframe episodic memory.
- Optimus-R: reusable query-skill memory.
- FailBank: failure/correction memory.
- EvoMem-VLA: state-evolution / transition memory.
- Long-WAM: long historical context integrated directly into a causal world-action model.

**AURA interpretation**

"Memory" should not automatically mean one context buffer or one external database.

Candidate functional distinctions:

- working/recent-state memory;
- long integrated temporal context;
- task-state/progress memory;
- episodic interaction memory;
- state-evolution / action-outcome memory;
- failure/recovery memory;
- skill/procedural memory;
- longer-term semantic/world knowledge.

The architecture question is increasingly:

> **Which information should be represented explicitly, which should be compressed into learned temporal state, and which should be retrieved externally?**

---

## T5 — Transferable intelligence and embodiment-specific execution are separating

**Status:** strengthening

Signals:

- Rho: embodiment midtraining plus corrective adaptation.
- human-behavior pretraining directions such as Light-O1 / Figure.
- visual-tactile work that attempts to transfer interaction structure across embodiments.
- SCAR-style embodiment-invariant action representations.
- bimanual and multi-arm work separating shared semantics from embodiment-specific coordination.

**AURA interpretation**

A central architecture question remains:

> What manipulation knowledge should transfer across bodies, and what must remain embodiment-specific?

This should be tested with smaller controlled cross-end-effector or cross-robot experiments rather than assumed from scaling claims.

---

## T6 — Evaluation is broadening beyond first-attempt task success

**Status:** strengthening strongly

Relevant dimensions increasingly include:

- task progress;
- task-state correctness;
- failure location;
- recovery success;
- repeated-failure rate;
- adaptation efficiency;
- memory dependence;
- generalization;
- sensor robustness;
- controllability / physical consistency;
- false task-completion declarations;
- information-gathering cost;
- latency and observation age;
- cost of replanning/recovery.

Signals include RoboDojo, WorldArena 2.0, RobotWorld, RoboQuest, RawVLA-style robustness, and recovery/adaptation systems.

**AURA interpretation**

A single binary episode-success metric is insufficient for AETHER experiments.

---

## T7 — AETHER's easy novelty space is narrowing

**Status:** high priority / strengthening

The competitive picture now includes several systems overlapping AETHER themes:

- **DynaHarness:** governed physical execution, failure attribution, substitution/replanning;
- **HELM:** episodic memory, learned verification, rollback/replanning;
- **CRIS-0:** explicit task state, causal prediction, verification, retry/replanning;
- **FoldBack:** selective rollback and trajectory repair;
- **RoboCoach:** failure-localized supervision;
- **FailBank:** persistent learning from runtime corrections.

**AURA interpretation**

AETHER cannot rely on "policy + memory + verifier + recovery wrapper" as a novelty claim.

Possible differentiated research space must be established experimentally, potentially around:

- richer failure diagnosis;
- hierarchical minimum-cost recovery;
- explicit task-state / state-transition representations;
- hybrid integrated + external memory;
- recovery-to-learning;
- bounded predictive verification;
- cross-embodiment interfaces;
- latency-aware architecture selection;
- ablation-driven evidence for the smallest sufficient architecture.

**Required action**

Branch 02 should compare AETHER against DynaHarness, HELM, and CRIS-0 before making stronger architecture or novelty commitments.

---

## T8 — Task state and action outcomes are becoming first-class representations

**Status:** emerging / strengthening

Signals:

- FineART exposes subtask state.
- EvoMem-VLA records state evolution rather than isolated history.
- CRIS-0 organizes execution around task-relevant variables, predicted consequences, and outcome checks.
- RoboCoach records the first failing subtask.
- RobotWorld exposes false completion and physical-state tracking failures.

**AURA interpretation**

Long-horizon manipulation may benefit from representing not only "what do I see?" but:

```
what matters for the current task?
what changed after my action?
did the intended condition become true?
what condition must hold before the next step?
```

This is a strong candidate for controlled experiments, not yet a mandate for one fixed symbolic state representation.

---

## T9 — Long history and long prediction horizon are different resources

**Status:** new / important

Long-WAM shows substantial gains from longer **historical context** when temporal pretraining lets the policy use it effectively.

Planning-limit work simultaneously shows that reliable **future rollout horizon** can remain bounded.

**AURA interpretation**

These findings are complementary, not contradictory:

```
longer useful past
does not imply
longer reliable imagined future
```

AURA should separately measure:

- historical memory horizon;
- prediction horizon;
- planning horizon;
- action/replanning frequency.

---

## T10 — Latency is becoming an architectural constraint, not a deployment footnote

**Status:** emerging

Signals:

- Long-WAM co-designs long-context prediction with real-time runtime.
- RealtimeWAM targets one-step generation and asynchronous execution.
- ESP targets one-forward-pass multimodal action generation.
- CRIS-0 reports fast interruption / replanning in controlled demonstrations.

**AURA interpretation**

Adding reasoning, world models, verification, or memory can reduce physical reliability if the robot reacts too late.

Future AETHER evaluations should measure:

- observation age;
- action-generation latency;
- verification latency;
- perturbation-detection latency;
- replanning/recovery latency;
- total intervention cost.

---

## T11 — Aether AI creates a naming and communication collision with AETHER

**Status:** project-risk signal

Aether AI is now publicly working on causal world models, task-state reasoning, verification, recovery, and physical-agent intelligence — close to AURA's AETHER architecture territory.

**AURA interpretation**

This is not a scientific trend, but it is a serious external-communication issue:

- searchability;
- naming ambiguity;
- attribution;
- paper / presentation clarity;
- confusion between company work and AURA architecture.

**Required action**

HQ + Branch 02 should decide whether **AETHER** remains an internal codename or should be renamed before external publication. Frontier Watch does not make that decision.


## October 15 research trend: selective intervention

RESCUE and ForkCast evaluate whether recovery actions improve expected outcomes relative to continuing. Intervention cost and detection confidence must be measured together. RoboRSI and SEAR challenge AETHER skill learning novelty.


## T13 — Verified transferable skills are not just more attempts (2026-10-15)

RoboRSI and SEAR stress skill-scoped updates and held-out transfer under matched trial budgets; EmbodiedEvo stores executable skills/lessons; LoopWAM uses failed futures without blindly imitating them. Test retention, regressions and generalization before calling a system self-improving.

## T14 — Reasoning cadence and physical time matter (2026-10-15)

ChunkAct compiles known routines to reduce high-level deliberation; Chronos Policy uses actual sensor and action timestamps. Compare per-primitive, subtask-boundary and event-driven reasoning while retaining fast local safety feedback.

## T15 — Physical-interface fidelity is distinct from image OOD (2026-10-15)

WorldOracle scores action predictions against executed physical outcomes; ForceWAM models wrench/contact; LIBERO-RIG perturbs camera, calibration, actuation and grippers. Future AURA benchmarks should include these shifts, with clean/perturbed results reported separately.


---

## T16 — Predictive intelligence can be distilled into the fast actor (2026-10-29)

**Status:** emerging; **architecture-hypothesis challenge, not yet an AURA experiment.**

**New source:** [PDRVLA, arXiv:2610.37381, first posted Oct 27](https://arxiv.org/abs/2610.37381) trains a lightweight action-conditioning physical-dynamics representation using future RGB/depth/flow prediction and a frozen video-world-model teacher; its deployed policy does **not** generate online future videos. Contrast this with earlier bounded *runtime* predictive selection (Planning Limits, RoboCoach/ForkCast) and integrated joint future/action streams (AW-0, UniWALM, E0.5).

**Refinement:** The hypothesis that action-relevant physical prediction helps manipulation is consistent with several *different* mechanisms. AURA should **not assume an online world model is necessary**. A cheaper policy-native physical representation, teacher-distilled future features, a small explicit state verifier, or a bounded runtime model may each be sufficient in different regimes.

**Discriminating comparison (later, only after Core approval and compatible learned baseline):** under matched task, observations, training data, control frequency and end-to-end latency, compare action-only, training-time predictive physical tokens and an online action-conditional predictor. Measure physical effect correctness under perturbation, calibrated uncertainty, healthy-case preservation and total inference/intervention cost. An accuracy score alone cannot justify the additional runtime model.

**Prior-art addendum to T7 (2026-10-29):** [RoboDoctor](https://arxiv.org/abs/2610.35604) (policy/agent allocation, selective correction, linked experience), [RoboAuto](https://arxiv.org/abs/2610.36533) (object/scene/interaction knowledge, active physical probes and effect checks), and [UniManip](https://arxiv.org/abs/2602.13086) (February original, October 24 revision of hierarchical object-centric graph and recovery) make generic AURA/AETHER “planner + state + verification + recovery + reusable skills” novelty claims particularly weak. RoboDoctor's available code is not a locally audited reproduction and its cross-episode experience contribution is not causally isolated. The remaining publishable claim must be demonstrated by rigorous ablations, nonprivileged sensing, matched cost, realistic physics effects, and independent held-out transfer.

**Execution impact:** MONITOR/BACKLOG; add to existing WP1 comparison only, not M9a. [Oct 29 source and decision report](2026/2026-10-29.md).


## T17 — Frozen-policy harness evolution and multilevel recovery narrow novelty (2026-11-05)

**Status: strengthening; prior-art signal, not AURA implementation authorization.** [RoboArchitect 2610.42141 (Oct 30)](https://arxiv.org/abs/2610.42141) automatically revises the harness and persistent memory around a frozen VLA; [DiMuRe 2611.04226 (Nov 3)](https://arxiv.org/abs/2611.04226) combines diagnosed prerequisites, skill reuse and post-program corrective code; [REA 2610.42053 (Oct 30)](https://arxiv.org/abs/2610.42053) coordinates nonblocking policy execution, boundary gates and shared recovery budget. Alongside DynaHarness, LOGIV and previous RoboDoctor, these undermine generic claims based on composing these elements. **AURA should study** what reliably restores observed physical conditions under nonprivileged sensing and *equal* policy, tool, action, time and correction budgets, including cases a simple controller already solves. RoboArchitect's author averages mix different setups; DiMuRe Full uses extra steps. Check held-out retention and healthy-case regressions before calling system improvement.

## T18 — Reasoning and predictive-state representations need not run synchronously or as future video (2026-11-05)

**Status: strengthened mixed evidence, not architecture freeze.** [DreamFree 2611.04527v2](https://arxiv.org/abs/2611.04527) adds representation distillation from future-video priors without inference-time generation; together with JAM/PDRVLA this reinforces **online future visual generation is optional**. [HiLo-WAM 2611.05023](https://arxiv.org/abs/2611.05023) instead models sparse long-range and dense local futures jointly, so do not declare runtime prediction useless. [ARP 2611.05155](https://arxiv.org/abs/2611.05155) conditions fast action on the age of asynchronous semantic memory, but its broad RoboLab result falls behind the compared baseline. [Geometric abstraction 2611.05058](https://arxiv.org/abs/2611.05058) achieves efficient deliberation from refreshed calibrated RGB-D facts. [LoopQ 2611.05093](https://arxiv.org/abs/2611.05093) cautions that apparent memory/FLOP improvements may not translate into closed-loop speed or OOD robustness. **Discriminating question:** minimal *fresh, trustworthy* information and affordable timing for the intended physical transition. Do not add all mechanisms to M9a. Original Nov 5 English/Chinese watch has the exact source/evidence boundaries.


## December 10 — material refinement of T6/T15: path safety and action semantics
[ManiGuard v2](https://arxiv.org/abs/2608.17386v2) author-reported 6–21% of successful rollouts violate safety specifications. [WrenchVLA v1](https://arxiv.org/abs/2612.12116v1) native wrench vs position improves simulated Press Plate pi0.5 34.2→96.7% but LIBERO 97.0→90.5%; real insertion differences not significant (20 trials/condition). A physical interface can improve one effect and degrade another; final success cannot certify path safety. Future matched transfer tests must separate independent path violations, final effect, clean retention and false holds under equal sensing/cost; oracle evaluator cannot feed policy. Not a new M9a metric or authorization. [Dec10 report](2026/2026-12-10.md).


## December 17 — material refinement of T8/T10/T13: commitment viability versus later correction
[Exact Recoverability Audit v2](https://arxiv.org/abs/2612.18240v2) identifies irreversible loss of reachable goals after an action in bounded simulated fixtures; its first-command gate reports 57→20/189 losses at same two-call budget. [RoboPRM v1](https://arxiv.org/abs/2612.23627v1) separates global progress and local ranking, but eight-candidate simulator/render cost ~5s/decision. [SCALPEL v1](https://arxiv.org/abs/2612.23648v1) local patch checks reduce verification cost but select only a subset of past successes. **Refined hypothesis:** preserve feasible continuations before committing physical action, not merely repair invalidated state afterward; test cheaper bounded commitment/admissibility against post-action detection, and distinguish verification scope from repair scope. Exact simulator reachability is an oracle, not an available sensor; local checks do not establish global retention. Future matched test requires independent final outcome, viable-option loss, false hold, full-regression and total time. Design-only backlog, not a new M9a arm or nomination. [Dec17 report](2026/2026-12-17.md).

## December 24 — A nominally correct trace is not necessarily a transferable physical effect

[Report](2026/2026-12-24.md) · [中文](2026/2026-12-24.zh-CN.md). Material refinement, not a new architecture decision. [Successful but Lucky](https://arxiv.org/abs/2612.36489v1) separates nominal demonstration success from mass/friction margin and identifies cross-robot loss in simulation; [PIVOT](https://arxiv.org/abs/2612.36440v1) reference progress helps preview selection but penalizes alternate valid order; [CALM](https://arxiv.org/abs/2612.30370v1) loses gain when failures are not last-mile; [SLOVA](https://arxiv.org/abs/2612.36421v1) improves joint perturbation while worsening camera sensitivity. Distinguish reference fidelity, current physical effect, causal failure localization and robustness margin. Test alternate valid orders and separate physical/visual shifts; matched cheap current-evidence baseline, data budget, path and clean retention. Falsification: no gain or clean regression, or nominal-reference disagreement is harmless. MONITOR/BACKLOG; N2 existing freshness design reference only after sensing gate. Zero new experiment nominations.
