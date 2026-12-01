# AURA week 01 handoff

Package `AURA-W01-20261202`, version `1.0.0`, prepared 2026-12-02 in Asia/Shanghai.

[Chinese member entry](START_HERE.zh-CN.md) · [Sources and boundaries](SOURCES.md) · [AI contract](AI_CONTRACT.md) · [Machine-readable tasks](task_registry.json).

This is a proposed first-week task package requested by the coordinator. It is not a report of completed member work, a model evaluation, or authorization to change shared runtime resources. Owner acceptance, workload and hardware remain pending. The operator-reported M9 pause must be reconciled with current resource status before native work; old repository resume text alone is insufficient.

## Intended use

Members select one task, upload/paste its self-contained Markdown packet to their AI, and check its first-response readback. Each packet embeds the same versioned facts and collaboration rules. The evidence packet also embeds a 120-row reduced CSV for laptop-only analysis. Original repository snapshots and exact identities are bundled for checking; no third-party paper content is silently claimed to be supplied.

No provider-specific system message, plugin, paid API, GPU or GitHub access is needed to read the packet. Actual literature access and code execution remain capability-dependent. An AI without browsing must identify unread sources; an AI without execution must identify commands as unexecuted.

## Proposed dates

| Checkpoint | Proposed output |
|---|---|
| Dec 2–3 | Members confirm task/time/equipment; first small artifact or precise blocker |
| Dec 5 | Brief progress exchange; reduce scope where dependencies block work |
| Dec 8 | Minimum deliverables and member explanations |
| Dec 9–12 | Integration, evidence checking and inspection materials |
| Dec 13–14 | Rehearse and verify claims against artifacts |
| Dec 15 | Coordinator-reported midterm inspection; official format/rubric not supplied |

The following month can target one selected sensing/verification mechanism under a controlled protocol and a reliable arm skill interface. This remains a planning direction, not a newly approved experiment family. Frontier Watch supplies candidates; task owners inspect sources and evidence before adopting them.

## Updating the package

The JSON registries carry task IDs, plan status and source facts. When any task scope, source snapshot, deadline or operational state changes, update the registries, affected prose and all self-contained packets together, increment the package version, regenerate hashes and ZIP, and retain the previous published version. Do not silently change a frozen evidence snapshot or treat a newer prose date as a completed runtime check. Check first for later coordinator/resource-owner instructions.

## Local integrity check

After extracting the ZIP, run `python tools/check_package.py` (or `python3` for systems where that is the Python 3 command). Python 3.9+ and the standard library suffice. It checks file identities, upstream Git blob identities, packet/task consistency, the reduced CSV against the original, and local Markdown links. It does not run a simulator, inspect a robot, judge literature truth or prove an AI will follow instructions.

Member analysis code is intentionally not pre-completed: the task is to write/run/explain it, using these real inputs. Integrity checking the input is a separate operation from reproducing the analysis.
