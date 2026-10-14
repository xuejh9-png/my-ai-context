# YiPex GitHub sharing audit — ChatGPT independent read
Date: 2026-10-14. Audit scope: remote files and metadata only; **no local runtime, server or production deployment test**.

## Proven facts (GitHub connector, read-only checks)
- `xuejh9-png/yipex-website` is PRIVATE; main SHA `5430bbe372fb5589951f15a9fe6eb874d7b22bff`. Remote tree: 144 tracked files (176 total tree entries). Actual source `scripts/build.mjs`, site verification scripts, and `public/assets/config.js` can be read by ChatGPT.
- `xuejh9-png/yipex-growth` is PRIVATE; main SHA `a7f429c5b8852ae5c2c1c7bb9e8e4a80970b777e`. Remote tree: **139 tracked files** (150 total tree entries). Actual source `yipex_factory/growth/service.py`, `growth/store.py`, and `tests/test_growth.py` can be read by ChatGPT.
- Both source repos have one main branch and no GitHub pull requests at the time of this audit; both return no GitHub Actions workflow runs. These are observations about **GitHub CI**, not a claim that nobody ran local tests.
- `my-ai-context/projects/yipex/` has PROJECT_CONTEXT, DECISIONS, CURRENT_STATUS, one WorkBuddy handoff; ChatGPT can read them. Existing Working Copy `CURRENT_STATUS.md` calls growth source size 159 files; actual remote currently has 139, reflecting a stale count that must be reconciled with the post-cleanup commit.
- User's Investment OS source access was **separately verified** at SHA `187249fe...` and recorded under `projects/investment-os/SOURCE_ACCESS_CHATGPT.md`. Do not write Investment OS audit events into this YiPex project.
- `yipex-website` includes explicit approved 'no App download button' rule in project decisions, and latest source includes actual build scripts. Current real-user browser behavior, crawler state and deployment SHA are unverified.
- There is a GitHub repository README/how-to for local QA but no connected CI runs in either YiPex source repo; independent fresh builds, regression runs and cross-agent read from Codex remain unverified.
- Website audit scripts use an absolute Codex runtime cache path as a fallback; that path is not portable and may fail in another agent's environment.
- `yipex-growth` context reports an older test baseline with **five failures and one error**, not rerun in this audit. This is a reported historical baseline, not the current test result.
- The local workspace `PROJECT_CONTEXT.md` is designated as the authoritative decision source, while this cloud copy calls itself publication-only. Therefore AI-only access to GitHub cannot prove this record is freshest unless publication/version checks are added.

## Gaps / suggested work, not yet accepted as complete
1. Independent Codex read + exact source SHA check for website and growth; retain test evidence in separate append-only handoffs.
2. Have WorkBuddy run real source-specific tests in clean environments (website build / static audit / backend isolated intake self-tests; growth full unittest). Record counts, failures and **no regressions**. Never use real CRM production leads as disposable test records.
3. Establish per-source-repo PR + CI gates for subsequent changes, and verify local upstream/push target is the intended GitHub private remote (website local origin reportedly still points at an older team remote).
4. Make the remote shared decision snapshot's origin revision and update time checkable; do not silently replace decisions and do not accept a stale publication as canonical.
5. Verify the real deployed website SHA, path and SEO behavior via proper live request/browser checks (not an old cached crawler snapshot). Confirm approved public claims and no App download CTA.
6. Review organization/IP policy: company source code currently sits in private repositories owned by a personal GitHub account; 'private' does not replace company authorization and access governance.
7. Verify no secrets/customer details/personal data in historical commits; filename/path filtering is not full content or history scanning.

## Honest verdict
- **Source repositories present and ChatGPT read access verified.**
- **Complete WorkBuddy → Codex → ChatGPT workflow on both YiPex projects not yet independently verified.**
- **CI, runtime, production deploy parity, and owner-facing acceptance not yet validated.**
- This audit is a factual observation, not a new approved product decision or authorization to change production.
