# Solo Operator AI Workspace Lite

A free, inspectable starter workspace for founders and independent operators who use AI coding agents but need the work to stay bounded, reviewable, and releasable.

This Lite edition demonstrates the operating method behind the paid **Solo Operator AI Workspace**. It gives you a working project contract, a job-routing matrix, one bounded work order, two reusable agent skills, and a local workspace doctor.

## What it helps you do

- route a job by risk and duration before choosing an agent or effort level;
- give an agent a clear current-state file and protected-path boundary;
- stop external effects at an explicit approval gate;
- preserve release evidence without claiming that a build is already live;
- inspect an unfamiliar project before changing it.

## Try it in five minutes

Requirements: Python 3.10 or newer. The included tools use only the Python standard library.

```powershell
python tools/harness_doctor.py --target sample-workspace
```

The expected result is `status: pass`. Then open:

1. `sample-workspace/docs/PROJECT-MAP.md`
2. `sample-workspace/work-orders/QUICK-BOUNDED.md`
3. `sample-workspace/policy/approval-gates.json`
4. `.agents/skills/orient-project/SKILL.md`

Copy `sample-workspace` into a test project, replace the example facts, and run the doctor again.

## Job-routing matrix

| Job | Suggested profile | Evidence checkpoint | Human gate |
| --- | --- | --- | --- |
| Small, reversible edit | `quick-bounded` | completion | before any external effect |
| Multi-file build | `deep-build` | each milestone | before push, deploy, or publication |
| Interface refinement | `visual-refinement` | each accepted direction | before production release |
| Browser or desktop task | `computer-use` | each sensitive transition | credentials, payment, legal claims |
| Package or release | `release-proof` | before external action | signing, publishing, spending |

## Lite versus Pro

Lite is a public learning edition, not the paid workspace.

| Lite includes | Pro adds |
| --- | --- |
| One guided sample workspace | Full adaptable starter workspace |
| One bounded work-order example | Full work-order and role library |
| Two agent skills | Complete four-skill operating pack |
| Workspace doctor and safety scan | Bootstrapper, packager, richer examples and complete manual |
| MIT licence for Lite files | Separate paid-product licence and support boundary |

## Get the complete workspace

- [Product page and visual proof](https://chaseintech.com/products/solo-operator-ai-workspace/)
- [Gumroad](https://isilaenq.gumroad.com/l/solo-operator-ai-workspace)
- [Payhip](https://payhip.com/b/O13Wq)
- [Ko-fi](https://ko-fi.com/s/8884d3a7fb)
- [itch.io](https://chaseintech.itch.io/solo-operator-ai-workspace)

Verified buying routes may change. The ChaseInTech product page is the canonical catalogue entry.

## Important boundaries

The workspace helps structure work; it does not make an AI system autonomous, secure, or correct by itself. Keep credentials out of repositories, review generated changes, and require human approval for payments, publication, account changes, destructive operations, and other external effects.

Support: [chase@chasintech.com](mailto:chase@chasintech.com)
