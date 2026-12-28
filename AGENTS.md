# GitHub pull request ownership

This is the repository owner's standing rule for every GitHub repository they own or manage.

- Agent threads may implement authorized work, create branches, commit, push a feature branch, open/update a PR, and collect evidence. Agent threads must never merge any PR, including their own work or another thread's PR. Do not enable auto-merge, enqueue a merge, use a different identity, or direct-push PR changes to a target branch to evade review.
- Submit the PR URL, latest head commit, summary of changes, required evidence and check status to the repository owner or their Dot for independent review. Leave the PR open. Only the owner's Dot is authorized as an agent to review and merge qualifying submitted PRs; human owners retain their authority.
- The Dot must independently review the latest diff/head, applicable repository requirements and existing GitHub checks/protections; leave the PR open and identify the blocker if anything is missing or fails. This rule supersedes any previous individual-agent merge permission.

## Engineering workflow

Adapted from Lauren Tan's [pstack principles](https://github.com/cursor/plugins/tree/main/pstack), applied regardless of model/provider.

- Establish the actual current behavior and reproduce failures before editing. Agree on a checkable goal and test the smallest coherent change; remove redundant complexity instead of adding speculative code.
- Prefer a reliable test or tool over repeated manual instructions. Keep tests focused on observable behavior; run the real entry point where feasible, and report what the checks do not cover.
- Make each branch/PR one verifiable unit. Provide the exact commit, evidence, passing/failing checks and limits. Preserve the repository's merge ownership rules above. Do not weaken a failing check just to make it pass.

### Verification

Run `python checks/verify.py --raylib-include <path-to-raylib-src>` with a genuine installed raylib header and GCC/Clang C++ compiler on PATH, or MSVC cl from a Visual Studio Developer Command Prompt; optionally specify `--compiler <path>` (use `--compiler cl` for MSVC). It checks the actual C++ source in syntax-only mode (C++14). A missing compiler/header fails with a setup diagnostic rather than claiming green. It does not link or run the game. For full verification build with the existing Makefile using `OBJS=axe-game.cpp`, the real local raylib install and appropriate platform/compiler paths, launch the game and exercise movement, boundary behavior, collision and restart with video evidence; do not claim those tests unless run.

In the handoff, name the principle that changed a concrete decision. Keep the scope and worktree isolated; recurring lessons become checks rather than extra prose.
