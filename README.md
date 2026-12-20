# AURA-Embodied

## Adaptive Unified Robotic Agents

Research project exploring generalizable physical agents through adaptive manipulation intelligence, memory, and embodied AI systems.

---

[物理验证 · 末端执行器进展 / Physical verification · End effector](docs/physical-verification/end-effector/README.md)

## Research Direction

**Adaptive Robotic Manipulation Intelligence**

**面向多场景迁移的自主机器人操作智能系统研究**

Long-term vision:

**Towards Generalizable Physical Agents: Adaptive Manipulation, Memory, and Self-Improving Robotics**

---

## Core Philosophy

The robot is the body.

The intelligence system is the research object.

AURA-Embodied studies how physical agents acquire, transfer, maintain, recover, and improve manipulation intelligence across:

- objects;
- tasks;
- environments;
- embodiments;
- experiences.

The project is not defined by a single trend or architecture. VLA, VLM, world models, memory, planning, policies, and learning methods are treated as components of larger physical intelligence systems.

---

## Research Workflow

```
Study existing systems
        ↓
Reproduce
        ↓
Build experiments
        ↓
Modify components
        ↓
Measure results
        ↓
Identify limitations
        ↓
Develop improvements
```

---

## Architecture Concept

AETHER Framework:

```
Perception
    ↓
World Understanding
    ↓
Reasoning
    ↓
Action
    ↓
Verification
    ↓
Failure Diagnosis
    ↓
Recovery
    ↓
Learning
```

---

## Challenge Cup Physical-System Focus / 挑战杯方向

**面向多品类无序堆叠场景的自适应柔性抓取机器人系统**

融合物体空间理解、抓取可供性推理、末端执行器构型调整与抓取策略自主选择，实现复杂非结构化场景下多品类、未知物体的自适应柔性抓取。

This competition branch connects three contributions: an actively reconfigurable composite compliant end effector; affordance-driven joint selection of grasp mode, tool configuration and pose; and feedback-aware parameterized skills with bounded recovery. These are implementation and evaluation goals, with claims tied to physical evidence.

Read the [2026-12-12 scope and implementation baseline](docs/competition/CHALLENGE_CUP_SCOPE_2026-12-12.md) for agreed priorities, hardware coverage, evaluation definitions and the immediate plan. Detailed mechanical engineering remains in the NoctiGrip implementation repository. AURA's broader manipulation-intelligence research scope continues alongside this focused physical track.

---

## Repository Structure

- `aura-core` — core architecture and shared interfaces
- `aura-perception` — visual understanding and perception
- `aura-manipulation` — manipulation skills and policies
- `aura-memory` — memory and adaptation systems
- `aura-sim` — simulation experiments and benchmarks
- `aura-system` — robotics integration and deployment
- `aura-research` — research notes, experiments, and analysis
- `aura-docs` — project documentation

---

## Research Memory

This repository is also the external memory of AURA-Embodied.

It records:

- research decisions;
- literature analysis;
- experiments;
- failures;
- hypotheses;
- architectural evolution.
