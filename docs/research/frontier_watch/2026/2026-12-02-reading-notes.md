# From WeChat discoveries to technical understanding: first source audit

**Date:** 2026-12-02, Asia/Shanghai. **Evidence:** original-source reading and analysis, not reproduction. This is a supplementary reading note, not a new weekly scan or an architecture decision.

## Intake and coverage

The owner supplied two WeChat/Yuanbao discovery indexes: 232 and 42 item headings, 274 before deduplication, with recorded dates from August 9 through December 1. These are reading/discovery records, not 274 distinct papers or completed technical reviews. The first export ends with a truncated entry; the second reuses one summary link for two unrelated titles. Preserve uncertainty rather than treating the export as an authoritative bibliography. Original private exports and conversation-share links are not included here.

Cross-checked AURA's [November 26 report](2026-11-26.md), its [current index](../CURRENT.md), and the companion [Embodied-AI November 30 report](https://github.com/NoctisBaguette/Embodied-AI-Research/blob/f9a82f01d9ffa14a5f1fe0f45628756bc369ee1e/reports/frontier_watch/2026/2026-11-30.md). FoveaWAM already appears in the latter. The four exact paper titles audited below do not appear in either of those two dated reports; this is not a search of their entire histories. No scheduled watch, upstream repository or Feishu record was modified.

Three intake streams now have a concrete use: the broad weekly watch supplies coverage, AURA's watch supplies project-specific questions, and informal discoveries supply additional leads. A duplicate can still be valuable when it contributes a new mechanism, revision, limitation or question.

## Questions worth following

These are reading options, not teammate assignments or commitments to implement every component.

| Thread in the exports | Question for AURA | First useful output |
| --- | --- | --- |
| Harnesses, coding agents, reusable skills | What persists after an episode, and what must be adapted on a new task or robot? | Separate code, memory, routing and policy updates |
| Efficient world/action models | Which predictive computation changes actions enough to justify its cost? | Identify the prediction target, attention access and matched timing baseline |
| Tactile sensing and representation | What does a particular sensor measure, and what can its representation transfer to? | Trace raw signal, geometry, encoder and downstream head |
| Memory and experience | Is the gain from reusable knowledge, extra observations, or repeated search? | Specify what is stored, retrieved and invalidated |
| Ego/robot data and geometry | Which correspondences make human experience usable by a robot? | Document frames, units, action labels and missing correspondence |
| Real-to-sim-to-real | Does more environment diversity help at a fixed interaction budget? | Distinguish scene reconstruction, physical calibration and policy learning |

## Four original-source readings

### R1 — Sparse-WAM: action-relevant future computation

[Paper v2, arXiv:2609.38984](https://arxiv.org/html/2609.38984v2), first submitted September 30, revised November 25. The method selects future tokens using action-to-future attention, retains frame-specific regions plus shared anchors, and reuses selections across denoising steps. Pilot reduces selection/execution overhead. Table 5 reports 1.98x acceleration against dense eager inference but 1.58x against optimized dense inference for FastWAM-Joint. Table 4's physical results trade 77.78% for 75.00% average success while latency falls from 501 to 242 ms. These are author measurements.

The similarly named driving project SparseWAM is a different work. The manipulation project's linked site was inaccessible in this check; runnable artifact availability remains unverified.

**AURA interpretation:** an attractive attention map is a selection heuristic, not proof of causal relevance. A future comparison should count scoring/packing overhead, match backend optimizations and measure task outcomes at the same operating point.

### R2 — RoboEvo²: experience can update different parts of a system

[Paper v1, arXiv:2611.34675](https://arxiv.org/html/2611.34675v1), November 25. P2H keeps policy weights fixed while searching code, demonstration-guided code, and code-plus-policy repairs; accepted skills, memory and routing persist. H2P trains the policy using successful trajectories and matched failure/correction preferences. Section 4.4 and Table 8 report 38/40 physical hybrid successes over four tasks, after 120 automatically collected demonstrations. An operator restores scenes after failures. This is not a frozen-policy-only or fully unattended result.

The [official repository](https://github.com/kaiknower/RoboEvo2) is public, but its inspected README still identifies placeholder companion-runtime and v8-checkpoint locations. A visible repository is not a verified laptop reproduction.

**AURA interpretation:** existing-model adaptation and foundation-model development are different resource decisions. AURA can investigate where experience should persist without committing to the full co-evolution system. Changing a skill and learning that skill into policy weights need separate evidence.

### R3 — Real2Worlds2Real: simulation worlds are a different prediction resource

[Paper v1, arXiv:2611.31098](https://arxiv.org/html/2611.31098v1), November 23, and [official repository](https://github.com/real2worlds2real/real2worlds2real). The agent builds digital twins and varied digital cousins, checks geometry/physical behavior, and orchestrates policy development. Section 3.2.3 uses PhysX/Newton simulation; this is not simply an online video-generating WAM. Section 4.2 varies 10–1,000 training worlds with 1,000 demonstrations, evaluating 100 unseen scenes on Stack Cups. Table 1 also contains physical task results below 100%; the export's broad “100%” wording cannot describe the whole evaluation. Other headline percentages remain unadopted unless their exact figure and conditions are located.

**AURA interpretation:** environment diversity and interaction volume should be separate experimental variables. A result on one task is a useful hypothesis about generalization, not a universal scaling law or evidence that we can skip physical calibration.

### R4 — Tactile-JEPA: sensor topology changes the learning problem

[Paper v1, arXiv:2609.24385](https://arxiv.org/html/2609.24385v1), September 21, and [official project](https://bosbobos.github.io/Tactile-JEPA/). The input is multivariate signals from distributed tactile elements, not ordinary camera images. Local and global masks follow a sensor-connectivity graph. A predictor learns hidden-element embeddings from context against an EMA target encoder; downstream heads reuse a frozen tactile encoder. This is representation pretraining, not an entire manipulation policy. Paper/project reading does not establish compatibility with our gripper, zero-shot transfer to arbitrary sensors, or locally usable checkpoints.

**AURA interpretation:** a tactile exploration can begin with the signal and representation, without purchasing a sensor. Any later deployment needs explicit sensor layout, channel semantics, calibration, sampling and task relevance.

## First discussion: what does “the robot learned” mean?

Use R2 first. Before comparing success rates, reconstruct two episode histories in our own words:

1. The robot succeeds after changing an executable procedure. Identify the inputs, editable procedure, retained knowledge and next-episode initialization.
2. The same kind of correction becomes training data. Identify the model whose parameters change, the paired examples, and how independent execution is evaluated afterward.

Then compare a new layout, a new object and a new robot. These need not transfer the same thing. For each case, state:

| Field | What we must make explicit |
| --- | --- |
| Retained component | The actual code, representation, policy or experience that stays fixed |
| Target change | Object, layout, task, sensing or embodiment; isolate one initially |
| Adapter work | Coordinate changes, perception, skill arguments, new labels or training |
| Information | What the executor observes versus what only the evaluator knows |
| Budget | New data, calls, resets, human effort, compute and elapsed time |
| Counterevidence | An outcome that would make us reject the claimed benefit |

A useful AURA question is whether object-relative reusable procedures retain enough capability across a held-out change to justify their adaptation cost. That is an **unresolved hypothesis**, not a novelty claim. Existing harness literature makes a generic “planner + memory + recovery” contribution insufficient.

The outcome of a reading session is a mechanism we can explain, one important limitation, and one discriminating comparison. “We should use this” is optional; “we understand why it works under these assumptions” is required. This chat can host the first discussion; move a lengthy paper walkthrough to 01/01W, architectural conclusions to 02, and an executable study to 06 when appropriate. The watch remains the discovery/selection record.

## Repair reuse: source-code audit

**Inspected December 2:** official RoboEvo² source at commit [e017554c5ebd8d011f60846546d8952a4947ab82](https://github.com/kaiknower/RoboEvo2/tree/e017554c5ebd8d011f60846546d8952a4947ab82). Source inspection only; no native run.

- [Integration code](https://github.com/kaiknower/RoboEvo2/blob/e017554c5ebd8d011f60846546d8952a4947ab82/evolution/integrate.py) requires scope, applicability/completion descriptions, typed arguments and a bounded procedure. It filters persistent prose for instance-specific coordinates/IDs and privileged-state references, requires fresh invocation arguments for visual targets, and defers conflicting edits. These checks constrain representation; they do not establish the truth of a physical precondition.
- [Round runner](https://github.com/kaiknower/RoboEvo2/blob/e017554c5ebd8d011f60846546d8952a4947ab82/evolution/run.py) tests an integrated candidate with the incoming frozen policy on repaired cases and earlier successful training cases. All protected targets must pass. It separately selects a policy by standalone development success, then compares parent/candidate harnesses using that selected policy on development cases. A tie keeps the parent. This is finite-sample selection, not a universal transfer guarantee.
- [Hybrid retrieval](https://github.com/kaiknower/RoboEvo2/blob/e017554c5ebd8d011f60846546d8952a4947ab82/hybrid/full_campaign/lharness/experience.py) loads fixed, reviewed cards, ranks instruction-keyword/intent matches, checks sensor-field presence and uses selected execution-status flags. This function does not inspect image content. Its selection is a relevance proposal, not confirmation that the current scene satisfies every textual condition.
- The [public cards](https://github.com/kaiknower/RoboEvo2/blob/e017554c5ebd8d011f60846546d8952a4947ab82/hybrid/full_campaign/memory/experiences/public_index.json) describe conditions, action templates, prerequisites and limits. For example, the grasp card calls for a visible target and clear approach. Those descriptions require grounding at execution.
- The fresh [evolution workflow](https://github.com/kaiknower/RoboEvo2/blob/e017554c5ebd8d011f60846546d8952a4947ab82/evolution/README.md) starts with empty memory. Do not use the presence of curated Hybrid cards as evidence that they were autonomously acquired, or assume this inspected source revision reproduces the reported measurements.

**AURA interpretation:** retrieval relevance (finding a related experience), physical applicability (evidence that it can be used now), and measured transfer (performance under a held-out change) are separate claims. Keeping applicability descriptions is useful engineering; a research contribution requires prior-art comparison and a discriminating evaluation. Any future study should keep skills, information and budgets comparable and treat uncertain applicability explicitly.

## Sparse-WAM evaluation: AURA reading criteria

Checked the [v2 component, robustness and backend comparisons](https://arxiv.org/html/2609.38984v2), especially Tables 12, 6 and 5. The discussion now separates token-selection quality, behavior under changed scenes, and implementation-dependent timing.

**Proposed evaluation criteria for AURA:** compare a heuristic with random allocation at a matched budget; inspect held-out changes individually; match execution backends; and distinguish component latency from complete robot-task time. Recomputing predicted representations and obtaining new sensor observations are separate operations. Specify what evidence would make us abandon an approximation, including failed preservation of previously supported conditions. These are study-design criteria, not an implemented AURA experiment.

## Completion and next step

Completed here: intake inventory, targeted cross-watch check, original-source checks for four works, corrections to headline interpretation, and the first discussion question. This is source-audited literature work; human understanding has not yet been checked. No model inference, installation, simulator or robot experiment was performed. The owner's later M9 pause remains in effect; this reading note does not resume server work.

Next reading: Real2Worlds2Real—separate training-world diversity, interaction-data volume and physical fidelity; trace its fixed-data comparison and target-side adaptation assumptions. Then examine Tactile-JEPA's sensor representation and topology. Implementation choices remain open until the questions, available artifacts and resource costs are concrete.
