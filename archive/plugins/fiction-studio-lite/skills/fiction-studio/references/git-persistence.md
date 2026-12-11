# Permission-aware Git persistence
Instruction workflow using existing connector/Git tools, no runtime app or API. Capability varies; verify actual support before every canonical mutation. Tested on isolated synthetic branch; evidence in source package docs/fsl-f03-verification.md.

## Preflight and prepare
1. Confirm actual user-authorized repo, branch, project root, operation, mode, protected scope and current decision. Review-only can return report; persist only with separate authority. Apply [author authority](authority.md) exact phase/scope and protection checks; status is always read-only and never enters this write protocol. Pin branch head H; read actual commit/tree and files at H with exact blob IDs, not cached checkout. Reject out-of-root paths, symlink/submodule, unknown schema/permission, stale proposal, conflicting authority and overlapping writer. Advisory claim is not a lock.
2. Discover actual host tools. Observed connector sequence: fetch branch ref, commit and tree; fetch_file at H; create_tree with base_tree_sha; create_commit parent_sha=H; update_ref branch_name, sha, expected_sha=H, force=false; verify ref and files at resulting commit. Verify support for atomic multi-file and expected-head rejection. Fast-forward alone is not CAS. If write/atomic/CAS unknown or unsupported, return exact proposal/report or isolated staging branch only if authorized; never sequential contents edits on canonical text. No custom credentials/API.
3. Prepare exact old/new source maps, authorized delta and all affected plan/prose, versions, order/registry, continuity, candidate disposition and review/work invalidation in one final tree based on H. Prepare new blobs/tree first to obtain actual new blob IDs for state (unreferenced tree does not advance branch). Check paths, preserve immutable evidence and validate proposed state, no unrelated overwrite/deletion. Stage structural work if safe cutover unavailable.

## Commit, readback and recovery
4. Create final tree/commit parent H; reread branch. If moved, stop and reconcile. Advance non-force with expected H only when current. Never force. If expected-head enforcement not verified, do not advance.
5. Read ref and all affected actual files at new commit; compare expected paths, bytes/blobs, registry and metadata. If ref moved afterward, inspect ancestry and actual affected paths; uncertainty is unverified, not success. Record commit via later evidence/history, not in self-referential state. Applied_pending_verification is not literary verification. No-op no content increment.
6. Timeout/error: reread head and actual files before retry. If commit landed, verify, not repeat. If still H, diagnose error and recheck permission before bounded safe retry. If moved, inspect changed paths and dependencies; only if safe nonoverlap and authority still valid rebuild from new head and revalidate; never reuse stale tree. Conflict/unknown stops canonical write, preserve staged proposal and report exact blocker. Do not undo other writer's work.

| Condition | Disposition |
|---|---|
| Read-only, absent authority, unknown CAS | Proposal/report only, no canonical mutation |
| Atomic canonical unavailable but authorized isolated branch | Stage only, no promotion |
| Current verified source + authority + CAS | Commit and exact readback |
| Stale source or moved head | Re-read and reconcile or block |
| Error/unknown outcome | Re-read before retry; no blind overwrite |
| Authorized report-only write | Same safe commit; no content bump |

Never claim install, schedule access or independent agent from these instructions.