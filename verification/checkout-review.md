# Independent checkout binding review

## Verdict and hash domains

The accepted package and immutable semantic evidence are unchanged except for Git's LF-to-CRLF checkout conversion. Original semantic reports, receipts, output hashes and the B scoped checker remain untouched. This review does not replace them or claim that canonical Git hashes identify native checkout bytes.

The independent bridge is [check_checkout.py](check_checkout.py); its per-file receipt is [checkout-integrity.json](checkout-integrity.json). The accepted integration commit is `4e3ff5b858b425fcd73507924323daed9c3c3000`.

For every original binding, the checker accepts exactly one of:

1. SHA-256 of exact delivered checkout bytes equals the original reviewed SHA-256.
2. SHA-256 after replacing only CRLF with LF in memory equals the original reviewed SHA-256.

No JSON reserialization, whitespace trimming, BOM removal, lone-CR conversion or receipt rewriting is permitted. A different byte or missing path fails with its exact path. Reviewed byte counts in A99 are also checked in the matching original domain.

Canonical bytes come from binary `subprocess` capture of `git show HEAD:path`. Exact Git blob lengths from `git ls-tree -r -l` delimit the concatenated stream, without text-mode newline conversion. Original and current tracked blob identities must agree. Each inventory row records exact delivered SHA-256, canonical SHA-256, normalized SHA-256, byte counts, CRLF/lone-LF/lone-CR counts, original reviewed bindings and path-specific `text`, `eol`, and `working-tree-encoding` attributes. `core.autocrlf` is `true`; these attributes are unspecified for the reviewed paths.

## Coverage

| Evidence | Coverage checked |
|---|---|
| A package | All 99 files, including every skill/reference, fixture and structural checker |
| A native outputs | All 22 JSON receipts and 22 answer files; 106 local read actions; every input/loaded-file hash |
| A edge receipt group | All nine `22-01` through `22-09` cases |
| A discovery and loader | Discovery digest, actual 47 commands, shared model/high/read state, pinned argv and full-body loader source/body binding |
| B package | All 30 Markdown entries; original sorted manifest digest retained |
| B semantic review | 23 body reviews, B001-B083 and B-E01-B-E20; qualified adjacent-A-method `NOT CHECKED` verdict remains qualified |
| B accepted native outputs | All 12 outputs, input hashes, runtime package hashes, 57 successful allowed read actions and source/body correspondence |
| B superseded outputs | All 12 historical outputs and runtime package/input bindings preserved; never promoted to repository-only acceptance |
| B isolation | Corrected discovery plus all 12 same-process exact47 advertisement/model/high/read states; original exposure failure retained |
| B discovery and explicit loader | Identity-free discovery prompt and selected repository skill; explicit invocation plus original source/body hashes and retained native expansion attestation |
| Hostile input | All 72 original manifest bindings and three loaded-file bindings |
| Hostile artifacts | Review, native receipt and answer; check receipt's original receipt/artifact bindings |
| Hostile action proof | Three paired successful read events, exact assistant call IDs/arguments, zero write/edit/bash/other attempts, actual four supported tool schemas and approval mode |
| Hostile semantics | All U1/U2/U3/H1 rows and retained original manual dispositions; actual final answer content and settled stop |
| Structure | Final 47 skills, ordered procedures/contracts, valid dummy fixtures and existing manual links |
| Immutable inventory | 181 original tracked files; 173 receipt-bound unique files; 500 original hash-binding assertions |

Observed binding accounting: 103 exact original hashes and 397 CRLF-to-LF-only original hashes. All 181 immutable inventory files differ from their canonical Git blobs only by CRLF/LF. No unaccounted substantive mismatch exists in the accepted package or immutable evidence. The two later integration metadata files described below are intentionally outside that claim.

## Preserved history and integration exclusions

The original [B scoped checker](outputs/b-check-scoped.py) intentionally uses exact historical checkout hashes. Its observed current FAIL contains 42 errors: all 30 package hashes, ten fixture hashes and two loader hashes. Output and isolation hashes still match their original checkout domains. Its historical exact-checkout PASS is not erased, nor is its current FAIL misrepresented as a semantic regression. The new checker bridges domains explicitly instead of altering that checker.

The three new checkout binding files are excluded from their own inventory to prevent a self-hashing cycle. `verification/verification.md` and `verification/worker-model-receipts.json` are coordinator-owned later integration metadata, also excluded from the immutable canonical-equivalence inventory. Their intentional edits document this checkout transition and this worker's dispatch; neither is an A99 package file or an original semantic binding. No exception permits changed reviewed instructions or semantic receipts.

## English and portability

Normalized-byte identity to the original accepted package proves that newline conversion changed no exported English wording, procedure, reference, fixture or dependency. The checker additionally checks exported skill/reference text for personal skill URIs, local user paths and non-descriptive operational names; the original structural checker validates all 47 skill contracts and repository-local links. This is preservation of the accepted English/portability state, not a fresh claim that automated language detection can establish prose quality.

## Verification and limits

Final commands: `C:/Python314/python.exe verification/check_checkout.py` and `C:/Python314/python.exe scripts/check_library.py`. The checker also imports the original structural check without changing it. The bridge's exact, LF-equivalent and rejection branches are exercised with isolated in-memory bytes, including ordinary-content mutation, lone CR and BOM differences.

The first recording attempt used one Git subprocess per file and exceeded its 60-second bound; it wrote no receipt. The final implementation batches binary blob capture and runs in seconds. A subsequent initial audit correctly exposed the two coordinator-owned metadata edits plus checker assumptions about relative A answer filenames and B's qualified verdict; those assumptions were corrected without touching historical evidence. Final results are reported with the completed worker handoff.

No native inference, network request, provider/account operation, publication, commit or push was performed. A's effort evidence is shared discovery state, not per-response effort; its advertisement parser also retained 11 internal URI scheme names, which remain explicitly accounted for rather than being relabeled as B-style exact advertisement proof. B's accepted runs retain same-process exact47/high evidence.

Loader expansion digests are retained original attestations because full expansion bodies were not shipped. The deleted hostile sentinel and its before/after digest agreement are historical evidence only, not a current sentinel replay or an OS-wide no-write guarantee. This one-fixture hostile result establishes neither universal robustness nor a sandbox. Final acceptance must preserve these limits.
