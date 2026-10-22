# YiPex 工作台 0.6.10 — WorkBuddy CLI 自动正式上线

- Status: VERIFIED for local App installation, isolated continuation integration, real WorkBuddy CLI deployment and live verification.
- Context revision pinned: 9f3da4dd29a5861b15818ea3af45e7e6e993ef0d (D-071).
- User requirement: approved package → WorkBuddy CLI implementation → automatic technical QA → WorkBuddy CLI production deploy → live ZH/EN verification → published, waiting for distribution. No second publication approval or reopening Codex/WorkBuddy required.
- This supersedes D-014 only for the authorized workbench article workflow. It does not authorize whole-site redesign, cloud permission expansion, automatic X/WeChat sending or rewriting approved content.

## Local source and scope

Factory base HEAD: 5f8128e595f2faf8f43a58fd5d124d43726b27c5; website base HEAD: 120fc1ab800dce7055c0fb4ee787635b93027a22. Both have uncommitted local changes; no code commit/push was performed. Do not overwrite the working trees.

Factory changes in this phase: web.py, web_ui.py, workbuddy_runner.py, project.py, publication/WorkBuddy tests, VERSION, README, CHANGELOG. Previous fixes to desktop signing/process cleanup, bilingual checks and FAQ parsing remain present. Runtime policy is saved in .factory/project.json, publication.mode=workbuddy_cli_after_qa, backed by D-071.

The existing serial worker continues through publication before starting the next article. New installs remain manual; Mock jobs and unstamped historical jobs do not auto-publish. Publication uses the existing deployment script and credentials, without pruning. Failed checks/deployment remain visible and can be retried with the saved authorization.

The publisher independently rebuilds and verifies the current website before approved-body QA. WorkBuddy CLI then runs only the deployment command. A fresh script exit receipt, successful CLI completion, unchanged source and real online content checks are required. Success also fills the existing verified official URL fields for distribution.

## Real acceptance

Existing approved article: service-trade-stablecoin-contract-invoice-acceptance.
Actual runner: workbuddy_cli; runtime model: deepseek-v4.1-flash.
Deployment exit code: 0; source_unchanged=true; live verification ok=true.
Published at: 2026-10-22T17:22:15+08:00.
ZH: https://yipex.tech/zh/resources/guides/service-trade-stablecoin-contract-invoice-acceptance/
EN: https://yipex.tech/resources/guides/service-trade-stablecoin-contract-invoice-acceptance/
Task state FINAL; approved package hashes unchanged from prepublication.
Installed native App 0.6.10 shows “已上线，等待分发” and homepage “官网：可以分发”.
Signed with the same trusted local certificate; Desktop TCC remains auth=2, csreq length=84, no new prompt on restart.

An initial CLI attempt exposed the Bash default 120-second timeout and was correctly marked failed, rather than pretending deployment succeeded. Publication-only Bash timeout is now 25 minutes, inside the 30-minute outer cancellation/cleanup limit; foreground execution is required because headless -p disallows background Bash. Failed evidence was retained before the successful repeat.

## Verification and limits

- /Users/c0437/.local/bin/python3.12 -m unittest tests.test_publish tests.test_workbuddy_unified -q: 40 tests, OK.
- Full unittest discovery on installed source: 608 tests, failures=[], errors=[tests.test_uat_hardening.P0RegenerationSafetyTests.test_fresh_generation_still_works_then_second_call_refused], KeyError: registered. Same error ID as the 591-test baseline, no added failures.
- git diff --check, UI JavaScript syntax check, bash -n build_mac_app.command: passed.
- Independent review: REVIEW_OPTIONAL; no separate reviewer was invoked. This is not an independent code review report.
- No additional paid article was generated solely for testing; queue continuation is covered by isolated integration tests, and CLI/deploy/online/native UI were exercised with the existing approved article.
- Workbench must remain running during a task; no new daemon was introduced.
- Website deployment truthfully records source_dirty=true.

## Local evidence and rollback

Evidence root: /var/folders/ht/x34zzjy96797xqpvyqvgw7cw0000gn/T/yipex-cli-publish-20261022-9x3lvw3u.
Contains prechange files, final-verification.json, installed-source-suite.log/json and failed first-CLI evidence. Real job publish/ contains cli-execution.json, CLI logs, deploy.log and unique deployment exit receipt.

Rollback factory files individually from that baseline, preserving earlier permission/FAQ fixes. Restore project.json from the same evidence folder to undo this policy. Previous native App is retained under .factory/backups/mac-app/20261022-172436-v0.6.10.ptaHQE/. Production rollback uses the existing website deployment rollback procedure; no rollback was executed.

Workspace CURRENT_TASK.md and PROJECT_CONTEXT.md have been updated locally.
