# YiPex 工作台 v0.6.0 · Implementation Kickoff Handoff
Date: 2026-10-20
Owner: ChatGPT (requirement / task handoff; no Mac access)
Status: **READY_FOR_LOCAL_IMPLEMENTATION** / code **NOT MODIFIED** / Mac tests **NOT RUN** / release **NOT DEPLOYED**

## Context + authority
- Current source of truth: `projects/yipex/DECISIONS.md` with **D-067, D-068, D-069** recorded (commit `00778a402f7b66c43d43285ec88dbdc285e53989`).
- Task specification: `projects/yipex/YIPEX_WORKBENCH_V0.6.0_PHASE1_ENGINEERING_SPEC_20261020.md` (initial commit `dae06d23c115b322d36ec12235abea2a50b47ac0`).
- GitHub task: https://github.com/xuejh9-png/yipex-growth/issues/6
- Source baseline observed **remotely** before task launch: `xuejh9-png/yipex-growth` main @ `5e93bafe6dfdcc44993427bec6ad30cb4635c714`. A remote SHA is not the user's Mac checkout SHA.
- `SYNC_PROTOCOL.md` read during task preparation; local agent must re-read latest source SHA before executing.

## Agreed business decisions
1. Single product name: **YiPex 工作台**, Mac App v0.6.0 **target** (preexisting `VERSION`/`build_mac_app.command` = 0.5.0; `pyproject.toml` = 0.4.0; V1.6 is internal content production capability, not App version).
2. Channel phase 1: use only approved website articles, X + 微信公众号, split Round 1 production reliability vs Round 2 attribution/learning.
3. Retire old standalone web product entry points only after proving they are unused. Native Mac WKWebView is backed by local `./yipex web` and requires `web.py`, `web_ui.py`, `web_ui_distribution.py`: don't delete active dependencies. Never delete customer-facing yipex.tech.
4. Preserve D-014 release permissions and D-066 free X manual posting. No X paid API, new paid service, unattended posting or automatic production deployment.

## Next owner action (requires local runtime)
- WorkBuddy / Codex on user's Mac: read Issue #6 + spec + latest decisions; `git status`, preserve uncommitted changes, inspect PR #4 (Draft) / PR #5 (closed) / Issue #1; collect baseline tests; execute Round 1 in feature branch; Mac App UAT and real browser tests.
- Submit tests/errors by test ID, source SHA, rollback and migration notes as **new append-only handoff**. Never claim a Mac QA pass without executing it. After verification, ask for necessary merge/versioned-release/production authorization.
- Round 2 not started and not part of current engineering work.

## Actual completed operations
- Created architecture/implementation task spec in Context Hub.
- Appended approved D-067–D-069; preserved historical D-003; started separate GitHub Issue #6.
- Did not alter application code, rename installed app, delete files, open implementation PR, change AWS/S3, or run Mac tests.

## Test evidence
- No tests run (documentation / Issue-only change).
- Github document writes returned commit SHAs noted above.
- `yipex-growth` source was read remotely, not executed.

## Risks / known open items
- One codebase serves local Mac WKWebView and browser-based local UI. Inadvertent deletion of UI/backend can break the App.
- PR #4 unmerged and PR #5 closed due to scope error; local WorkBuddy must avoid cherry-picking unauthorized code.
- Prior Release Issue #1 remains open; new work must not overwrite ongoing repairs or assume same local commit.
- Versioned App v0.6.0 does not exist or have Mac/UAT evidence yet.

## Rollback
- This handoff and specification are documentation-only; if approval changes, create a new reversing decision entry and use ordinary `git revert` for approved documents/commits. Never force-push or erase approved historical decisions.
