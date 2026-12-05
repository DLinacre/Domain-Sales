# AGENTS.md — Permanent Development Workflow Rules

**Owner:** DLinacre  
**Repository:** https://github.com/DLinacre/Domain-Sales

## Default Workflow: Push, Test, Merge to `main`, and Deploy
For every completed development task:
1. Inspect the latest GitHub `main` branch.
2. Make the requested changes on the active working branch.
3. Run all relevant automated tests (`python3 tests/test_domain_sales.py`) and fix any failures before proceeding.
4. Push all completed changes to GitHub.
5. Open a Pull Request if required.
6. Automatically merge into `main` (preferring squash merge) when tests pass and GitHub reports the PR is mergeable — do **not** leave completed work waiting in an unmerged Pull Request.
7. Verify the merged changes exist on `main`.
8. Allow Vercel to deploy automatically from `main`, verify the production deployment, and report the actual working URL (or clearly state if Vercel is not yet connected/deployed).

## Mandatory Safeguards
- **Never** overwrite newer changes on `main`, force-push, or discard existing work.
- **Never** claim a merge or deployment succeeded without verifying it.
- **Never** introduce mock data, placeholders, or unsupported claims.
- **Never** spend money or purchase paid services (£0 budget).
- **Never** change domain registrations, DNS, nameservers, auto-renew settings, or transfer locks without explicit permission.
- **Never** publish domain listings or contact buyers without explicit permission.
- **Never** store or expose secrets, passwords, bank numbers, or private personal information.
