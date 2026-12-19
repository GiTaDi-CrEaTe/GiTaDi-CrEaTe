<div align="center">

# Adi

<img src="https://readme-typing-svg.herokuapp.com?font=JetBrains+Mono&weight=500&size=20&pause=1500&color=36BCF7&center=true&vCenter=true&width=560&height=40&lines=CS;Math%2C+then+code;India" alt="typing animation" />

[![GitHub](https://img.shields.io/badge/GitHub-GiTaDi--CrEaTe-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/GiTaDi-CrEaTe)
[![Email](https://img.shields.io/badge/Email-adityajyotikar01%40gmail.com-D14836?style=flat-square&logo=gmail&logoColor=white)](mailto:kar323834@gmail.com)

</div>

<br>

I work on the theoretical foundations of computer science — algorithms, linear algebra, probability, and machine learning and I build things by deriving them, not by importing them. If a problem can be solved by calling `.fit()`, I'd rather first understand what's happening inside the call.

<br>

## Currently building — [MIT-OCW-Portfolio](https://github.com/GiTaDi-CrEaTe/MIT-OCW-Portfolio)

A self-directed study through six MIT OpenCourseWare subjects discrete math, linear algebra, algorithms, probability, machine learning, and AI search where every core algorithm is implemented from first principles: **NumPy only**

Why build it this way:

- **A library call proves you can use a tool. A from-scratch implementation proves you understand what the tool is doing.** Writing backpropagation by hand means deriving every gradient via the chain rule not trusting autograd to get it right.
- **Every script verifies itself against ground truth**, not just "the output looks reasonable." The neural net's hand-derived gradients are checked against finite-difference approximation. The from scratch SVD is checked against `numpy.linalg`. Dijkstra is checked against brute-force relaxation. A* is checked against Dijkstra for optimality while counting the nodes it saves.
- **The proof is in numbers, not adjectives** — e.g. a linear classifier fails at 54.7% accuracy on a task a 2-hidden-layer network solves at 100%, demonstrating *why* non-linearity matters instead of asserting it.

<br>

## Open Source — All PRs & Issues

### Highlight — pandas / Apache Arrow

[![pandas PR merged](https://img.shields.io/badge/pandas--dev%2Fpandas-%2365647_merged-2ea44f?style=flat-square&logo=pandas&logoColor=white)](https://github.com/pandas-dev/pandas/pull/65647)
[![Arrow issue fixed](https://img.shields.io/badge/apache%2Farrow-%2350312_fixed-2ea44f?style=flat-square&logo=apachespark&logoColor=white)](https://github.com/apache/arrow/issues/50312)

Added a test verifying that `to_parquet` / `read_parquet` correctly round-trips `uuid.UUID` objects through PyArrow. While iterating on it across review rounds, the test surfaced a real regression: on Python 3.14 / nightly builds, PyArrow was failing to cast `FIXED_LEN_BYTE_ARRAY` data back into `UUID` objects, silently returning raw bytes instead. Traced it to PyArrow's `pandas_compat` casting layer, filed [apache/arrow#50312](https://github.com/apache/arrow/issues/50312) with a minimal repro, and the fix was merged upstream a few weeks later — closing the loop from "this test looks flaky" to "found and reported an actual upstream bug."

### Summary (as of 2026-12-19)

**22 PRs across 5 repos** (**6 merged**: 3 in LLVM/pandas, 3 collaborative in `ReasonOrbit`; **5 open**; **11 closed without merge**) and **5 issues**.

**Filter on GitHub:** [All PRs (22)](https://github.com/pulls?q=is%3Apr+author%3AGiTaDi-CrEaTe+-user%3AGiTaDi-CrEaTe) · [Open (5)](https://github.com/pulls?q=is%3Apr+author%3AGiTaDi-CrEaTe+-user%3AGiTaDi-CrEaTe+is%3Aopen) · [Merged (6)](https://github.com/pulls?q=is%3Apr+author%3AGiTaDi-CrEaTe+-user%3AGiTaDi-CrEaTe+is%3Amerged) · [Closed unmerged (11)](https://github.com/pulls?q=is%3Apr+author%3AGiTaDi-CrEaTe+-user%3AGiTaDi-CrEaTe+is%3Aunmerged+is%3Aclosed) · [Issues (5)](https://github.com/issues?q=is%3Aissue+author%3AGiTaDi-CrEaTe+-user%3AGiTaDi-CrEaTe)

**By repo:** [llvm/llvm-project](https://github.com/pulls?q=is%3Apr+author%3AGiTaDi-CrEaTe+repo%3Allvm%2Fllvm-project) · [pandas-dev/pandas](https://github.com/pulls?q=is%3Apr+author%3AGiTaDi-CrEaTe+repo%3Apandas-dev%2Fpandas) · [scikit-learn/scikit-learn](https://github.com/pulls?q=is%3Apr+author%3AGiTaDi-CrEaTe+repo%3Ascikit-learn%2Fscikit-learn) · [whanyu1212/QuantRL-Lab](https://github.com/pulls?q=is%3Apr+author%3AGiTaDi-CrEaTe+repo%3Awhanyu1212%2FQuantRL-Lab) · [mrskashifali/ReasonOrbit](https://github.com/pulls?q=is%3Apr+author%3AGiTaDi-CrEaTe+repo%3Amrskashifali%2FReasonOrbit)

<details open>
<summary><b>llvm/llvm-project — 5 PRs (1 merged, 4 open)</b></summary>

| PR | Status | What I did | What went wrong | Mistake made (closed w/o merge) |
|---|---|---|---|---|
| [llvm#237309](https://github.com/llvm/llvm-project/pull/237309) — `[AssumeBundleBuilder] Do not raise alignment of align bundle with an offset` | **Open** (`2026-10-30`, updated `2026-12-05`). CI green (`7` success, `1` skipped; `buildkite/libcxx-ci` success). `mergeable: true` / `clean`. No approvals (reviewers requested: `nikic`, `kazutakahirata`, `philnik777`). | Skipped in-place alignment updates on offset-bearing `"align"` bundles in `AssumeBundleBuilder.cpp`, updated `fillMapFromAssume` to use `MinAlign(Val, Offset)`, and added IR + unit tests (`+74/-0`, 4 files, 1 commit `a2f64395f3`; fixes `#237092`). | `kazutakahirata` suggested `llvm::erase_if` (applied, thread resolved). `nikic` commented "We should really just delete all the knowledge retention functionality." and `philnik777` agreed ("Removing it completely seems like the logical next step."). `AssumeSimplify` was later removed in `#241939`, forcing a rebase dropping those hunks. Bot posted the AI Tool Policy prompt (no reply acknowledging it on this PR). No maintainer reply since the `2026-12-05` ping asking whether to merge or close. | — |
| [llvm#237571](https://github.com/llvm/llvm-project/pull/237571) — `[VectorCombine] Fix miscompilation in shrinkPhiOfShuffles when mask selects poison` | **Merged** (`2026-11-04` by `RKSimon`, approved `LGTM`). | Classified mask indices `>= InputNumElements` as poison in `shrinkPhiOfShuffles` before computing offsets and added regression tests (`+40/-2`, 2 files; fixes `#237543`). | No review friction (approved `LGTM`, author confirmed AI policy on `2026-11-01`). Minor post-merge noise: author left a stray comment on `2026-11-05` ("Is is due to a runner timeout?"). | — |
| [llvm#239315](https://github.com/llvm/llvm-project/pull/239315) — `[VectorCombine] Do not fold select shuffle of integer div/rem` | **Open** (`2026-11-05`, updated `2026-12-18`). CI green (`7` success, `1` skipped; `buildkite/libcxx-ci` success). `mergeable: true` / `clean`. **Approved** by `davemgreen` (`2026-12-09`), waiting after `2026-12-18` rebase. | Added an early bailout on `Op0->isIntDivRem() \|\| Op1->isIntDivRem()` in `foldSelectShuffle` plus baseline + regression tests (`+91/-0`, 2 files, 2 commits `5f440a6337`, `48f5e0080b`; fixes `#237721` and `#249179`). | `pektezol` (`2026-11-09`) flagged AI policy ("Please refer to the [LLVM AI Policy](https://llvm.org/docs/AIToolPolicy.html)."). `RKSimon` (`2026-11-19`) asked to put baseline tests as the first commit (done). Author fixed malformed `FileCheck` lines on `2026-11-06` and hit macOS runner timeouts on `2026-11-07`. `davemgreen` approved (`2026-12-09`) asking "Can you redo the summary to be human written?" and requested a test rebase (`2026-12-17`). Rebased commits were pushed `2026-12-18`, but the PR body still uses the structured `## Summary`/`## Changes` template and no reply was posted confirming the rebase/summary update. | — |
| [llvm#239652](https://github.com/llvm/llvm-project/pull/239652) — `[LoopLoadElim] Ensure intervening stores through non-header PHIs are alias checked` | **Open** (`2026-11-06`, updated `2026-12-17`). CI green (`8` success, `1` skipped; `buildkite/libcxx-ci` success). `mergeable: true` / `clean`. No approvals (no active review requests). | Changed `LoadEliminationForLoop` to match `RuntimePointerChecking` entries by `Instruction *` via `LAI.getInstructionsForAccess(...)` instead of raw `Value *`, removed dead `getLoadPtr()`, and added `memcheck-phi.ll` (`+126/-31`, 2 files, 1 commit `7633e6bf1c`; fixes `#239477`). | `kazutakahirata` asked to remove unused `getLoadPtr` (`2026-11-06`, done), then (`2026-11-08`) posted an LLM-found C reproducer that returned `0` instead of `1` at `-O2` with the PR applied and asked to fix an inaccurate PR description (referenced nonexistent `LoopLoadElimination::findPointersWrittenOnForwardingPath` instead of `LoadEliminationForLoop::...`). On `2026-11-09` `kazutakahirata` stepped away ("I don't have bandwidth to see this review through. Please seek an appropriate maintainer. That said, I am not 100% sure the PR description accurately reflects the patch proper."). Author updated the patch/description and pinged `@fhahn @nikic` (`2026-12-05`); no reply since. | — |
| [llvm#239998](https://github.com/llvm/llvm-project/pull/239998) — `[VectorCombine] Handle vector splitting reduction patterns in foldShuffleChainsToReduce` | **Open** (`2026-11-07`, updated `2026-12-18`). **CI failing**: `Build and Test macOS arm64` failed (`6` success, `1` skipped, `1` failure; `buildkite/libcxx-ci` success). `mergeable: true` / `unstable`. No approvals. | Dropped the `FVT->getNumElements() < 2` rejection and added `normalizeSingleSourceShuffle()` (with `createUnaryMask`, `commute()`, and rollback) plus baseline and regression tests (`+306/-4`, 2 files, 2 commits `28471263a7`, `b8f24d9b6d`; fixes `#239991`). | `RKSimon` (`2026-11-21`) reminded author to ping reviewers; `ParkHanbum` (`2026-11-25`) asked to normalize single-source shuffles instead of generalizing `GetSingleSource` everywhere (done `2026-12-05`), then (`2026-12-07`) asked to deduplicate `SaveShuffle()` and share `commute()`/`createUnaryMask()` (posting a ChatGPT-assisted snippet); `RKSimon` (`2026-12-07`) asked to put baseline tests as the first commit. Author pushed both commits on `2026-12-18`, but `Build and Test macOS arm64` failed (no failed step reported in Actions API metadata), both review threads remain unresolved, and no reply was posted. | — |

</details>

<details open>
<summary><b>pandas-dev/pandas — 9 PRs (2 merged, 1 open, 6 closed w/o merge)</b></summary>

| PR | Status | What I did | What went wrong | Mistake made (closed w/o merge) |
|---|---|---|---|---|
| [pandas#65643](https://github.com/pandas-dev/pandas/pull/65643) — `DOC: Fix iloc value swapping example to prevent axis alignment #65446` | **Closed without merge** (`2026-05-15`, self-closed). | Edited `doc/source/user_guide/indexing.rst` (`+9/-3`) to say `.iloc` aligns axes and added `.to_numpy()` to the swapping example. | `jbrockmendel` commented: "I don’t think this is accurate." Author verified `.iloc` is strictly positional and self-closed ~21 min later. | Accepted issue `#65446`'s premise without verifying `.iloc`'s actual behavior first, proposing inaccurate documentation. |
| [pandas#65647](https://github.com/pandas-dev/pandas/pull/65647) — `TST: Add test for writing UUIDs to parquet with pyarrow #61602` | **Merged** (`2026-08-16` by `rhshadrach`). | Added a `@pytest.mark.xfail` regression test `test_to_parquet_uuid_supported` in `pandas/tests/io/test_parquet.py` (`+17/-0`, 28 commits). | Heavy review/CI churn: collection-time `@td.skip_if_no`, `tm.assert_frame_equal`, `temp_file` (`mroeschke`); initially added a raw-bytes fallback that hid the bug (`rhshadrach`: "This makes it look like the issue is resolved"); tried dynamic `xfail` before unconditional `@pytest.mark.xfail`; misdiagnosed the upstream PyArrow UUID bug as "nightly/py314" only until `rhshadrach` caught it failing on Python 3.11 + PyArrow 24.0; redundant comments stripped; multiple `pre-commit.ci autofix` commits; required a ping from `jbrockmendel` (`2026-06-30`). | — |
| [pandas#65675](https://github.com/pandas-dev/pandas/pull/65675) — `TST: Fix CoW alias corruption in DataFrame.eval (#65664)` | **Closed without merge** (`2026-09-11` by `github-actions` stale bot; `CHANGES_REQUESTED`, `Stale` label). | Originally patched `eval.py` to force `.copy()` on `inplace=True`, later reverted `eval.py` after `#65656` fixed the main case and kept only a regression test in `pandas/tests/computation/test_eval.py` (`+19/-0`, 22 commits). | Opened without a test (`kjmin622`); blamed a real CI failure (`AttributeError: 'tuple' object has no attribute 'loc'`) on unrelated flakes (`kjmin622` corrected); `rhshadrach` flagged docstring, skip, `get_loc`, `assert_series_equal`, removing `.loc`, `hasattr` vs `isinstance`, redundant comment, and missing issue link; `jorisvandenbossche` flagged unconditional `.copy()` perf hit and noted the test already passed on `main` (fixed by `#65656`); `jbrockmendel` (`2026-08-18`) requested changes (remove redundant comment + parametrize over `engine`). Author pushed parametrized test (`2026-08-20`, noting python engine still leaked CoW), then went inactive >21 days and bot closed it (`2026-09-11`). Author asked to reopen `2026-09-20` with no reply. PR body still describes reverted `eval.py` changes. | Over-reached with an unconditional `.copy()` and unverified reproducer (already fixed by `#65656`), misattributed a real `eval.py` CI crash to flakes, failed to leave a clean follow-up / re-request review after `jbrockmendel`'s `CHANGES_REQUESTED` (letting the PR go stale and auto-close), and never updated the PR title/body. |
| [pandas#65691](https://github.com/pandas-dev/pandas/pull/65691) — `TST: PoC for CoW inplace validation utility (GH #65676)` | **Closed without merge** (`2026-08-18` by `jbrockmendel`: "This does not seem to be converging on something useful. Closing."). | Initially added `test_external_inplace.py` with `assert_cow_inplace_safe`, later migrated edits into `pandas/tests/copy_view/test_methods.py` (`+12/-1`, 5 commits). | First closed stale `2026-06-26` by `jbrockmendel`, reopened `2026-07-01`. `rhshadrach` objected to calling test helpers a "utility" and noted it did not close `#65676`; `jorisvandenbossche` asked to check existing `test_methods.py`. Later revisions added duplicate/weak/already-covered tests (`test_where_mask_noop_on_single_column`, duplicate test, `test_subset_loc_rows_columns`, `test_masking_inplace`, useless comment, non-exercising test). PR body still references removed `test_external_inplace.py`. | Submitted a speculative "utility" PoC without checking existing CoW coverage in `test_methods.py`, then iterated into duplicative/weak tests that never converged on new value (plus went stale once). |
| [pandas#66109](https://github.com/pandas-dev/pandas/pull/66109) — `BUG: Fix HTML escaping for URLs in DataFrame.to_html (#66080)` | **Closed without merge** (`2026-09-19` by `github-actions` bot; `Needs Issue Assignment`, `Stale`, `CONFLICTING`). | Routed `href` URLs through `html.escape()` in `pandas/io/formats/html.py`, updated fixture `render_links_true.html`, added `v3.1.0.rst` entry and tests (`+33/-2`, 4 files). | `rhshadrach` (`2026-08-12`) noted escaping ignored `self.escape`, the test assertion didn't check `href`, and whatsnew was missing; `jbrockmendel` (`2026-08-19`) caught accidental deletion of unrelated `v3.1.0.rst` entries during a conflict and asked about `escape=False` output. Closed stale `2026-09-08`, reopened by `jbrockmendel` `2026-09-19`, then auto-closed 12s later by bot because `#66080` is assigned to `dafahaha` (who later opened `#68968`). | Worked on `#66080` without claiming/getting assigned the issue (assigned to `dafahaha`), let it go stale after `CHANGES_REQUESTED`, broke `v3.1.0.rst` in a bad merge conflict resolution, and initially skipped respecting `self.escape` / asserting on `href`. |
| [pandas#66110](https://github.com/pandas-dev/pandas/pull/66110) — `BUG: to_numeric with dtype_backend not converting NaN to NA for float input` | **Open** (`2026-07-01`, updated `2026-12-18`). **Approved** by both `rhshadrach` and `jbrockmendel` (`2026-12-09`). CI green (`48` success, `21` skipped, `1` cancelled `create_release`; `pre-commit.ci` success). `mergeable: true` / `clean`. (`#63732` assigned to `GiTaDi-CrEaTe`; `Awaiting Review` label still present.) | Sets `new_mask = np.isnan(values)` for float ndarrays when `dtype_backend` is given and `is_nan_na()` is true in `pandas/core/tools/numeric.py`, adds 3 tests and a `v3.2.0.rst` entry (`+49/-1`, 3 files, 32 commits). | Heavy churn: leaked unrelated `test_methods.py` CoW commits from `audit/cow-inplace-semantics`; created unnecessary new test file; accidentally dropped upstream tests (`test_embedded_nul_is_not_a_float`, etc.) during conflict resolution; intermediate `new_mask`/`mask` shape `ValueError`; missing `is_nan_na()` and `dtype.kind == "f"` guards; Arrow change duplicated `#71991` (reverted); wrong whatsnew (`v3.1.0` -> `v3.2.0`); redundant test; stale/unassigned bot notices and stale warnings; PR body still describes reverted `FloatingArray.__init__` / `pd.array()` fixes; `rhshadrach` (`2026-11-05`) asked author to stop noisy comments ("Many of your comments on this PR add nothing of value and they make the navigating the discussion in this PR much more difficult. Please stop making them."). | — |
| [pandas#66260](https://github.com/pandas-dev/pandas/pull/66260) — `ENH: Native IEEE 754 infinity handling in Cython rolling aggregations` | **Closed without merge** (`2026-08-04` by `jbrockmendel`: "can you get the CI passing"). `CONFLICTING`. | Removed `inf -> nan` coercion in `rolling.py` `_prep_values` and added inf-tracking in `pandas/_libs/window/aggregations.pyx` `roll_var` (`+36/-18`, 4 files, 3 commits). | Author stated the PR "intentionally lights up the CI pipeline because ~68 downstream tests in rank and numba are still hardcoded to expect the old inf -> nan workaround" and asked to discuss before fixing them. HEAD check-runs: `33` failed / `9` success / `6` skipped (of `48`). No updates after `2026-07-12`; closed `2026-08-04`. | Submitted a PR knowingly leaving `33/48` CI jobs red (~68 failing tests) without updating affected tests or getting maintainer buy-in on the design change first, then let it sit red for ~3.5 weeks. |
| [pandas#66344](https://github.com/pandas-dev/pandas/pull/66344) — `BUG: Fix parallel read_csv divergence with low_memory=False and EmptyDataError (#66259)` | **Closed without merge** (`2026-08-11` by `jbrockmendel`: "closed by #66686+#66691"). `CONFLICTING`. | Wrapped `TextFileReader` init in `_read_csv_parallel` with `try/except EmptyDataError` and disabled parallel parsing for `low_memory=False` / `dtype_backend == "pyarrow"` (`+37/-1`, 2 files). | `jbrockmendel` (`2026-07-17`) pointed out the check duplicated line 509, an import wasn't at the top of the file, and the `StringIO` test didn't exercise the parallel path because `_can_parallelize_csv` returned `False` for `StringIO`. `jbrockmendel` merged `#66686` and `#66691` instead. | Added a redundant guard already present on line 509, misplaced an import, and wrote a `StringIO` test that never executed the code path it claimed to test (left unresolved until maintainer fixed `#66259` in `#66686` + `#66691`). |
| [pandas#71952](https://github.com/pandas-dev/pandas/pull/71952) — `BUG: Mask np.nan in FloatingArray when initialized from sequence with strings (GH#71918)` | **Merged** (`2026-12-15` by `jbrockmendel`, approved `2026-12-15`). | Synchronized the validity mask in `_coerce_to_data_and_mask` (`numeric.py` / `floating.py`) for `np.nan` from string-containing sequences, plus tests and `v3.2.0.rst` entry (`+73/-12`, 5 files, 7 commits; fixes `#71918`). | One `CHANGES_REQUESTED` review from `jbrockmendel` (`2026-11-16`) asking to move string casting earlier to reuse `np.isnan(values)`; subsequent commits also fixed object-array regressions and a spurious float32 invalid-cast warning before merge. (PR body checked "I did **not** use AI to develop this pull request.") | — |

</details>

<details>
<summary><b>scikit-learn/scikit-learn — 3 PRs (3 closed w/o merge)</b></summary>

| PR | Status | What I did | What went wrong | Mistake made (closed w/o merge) |
|---|---|---|---|---|
| [scikit-learn#34020](https://github.com/scikit-learn/scikit-learn/pull/34020) — DOC: custom estimator metadata routing (`#31360`) | **Closed without merge** (`2026-05-15`). | Added a 33-line `Developing Custom Estimators` section to `doc/metadata_routing.rst` (`+33/-0`, 1 file, 4 commits incl. 3 `main` merges) explaining dynamic `set_{method}_request` generation on `BaseEstimator`. | `jeremiedbb` (MEMBER) commented: "Thanks for the PR but that's not what was decided in the linked issue. In addition, the author of the PR expressed a will to contribute it themselves. Therefore I'm closing this one". | Opened a docs PR contradicting what was decided in `#31360` and duplicating work the original author planned to contribute themselves. |
| [scikit-learn#34033](https://github.com/scikit-learn/scikit-learn/pull/34033) — ENH: OpenMP heuristic for LogisticRegression (`#32162`) | **Closed without merge** (`2026-05-18`). | Added an `X.shape[0] >= 100_000` OpenMP threading heuristic for `lbfgs`/`newton-cg`/`newton-cholesky` in `sklearn/linear_model/_logistic.py` (`+11/-3`, with `# pragma: no cover` to pass Codecov), while also carrying commit `28cb1f51` (`doc/metadata_routing.rst`, `+33/-0`) from PR `#34020`. | `CI:Linter failure` label added on open; `virchan` (MEMBER) closed it and applied `spam`, stating "#32162 requires no action at this point", flagging the unrelated `metadata_routing.rst` changes as appearing "generated using automated tooling, and were not carefully reviewed before submission", and citing the Automated Contributions Policy and Code of Conduct. Cross-referenced later in `#34252`. | Opened a PR on an issue needing no action, failed to branch cleanly from `main` (leaking PR `#34020`'s `doc/metadata_routing.rst` commit), added `# pragma: no cover` to satisfy Codecov, and submitted unreviewed changes flagged as `spam`. |
| [scikit-learn#34034](https://github.com/scikit-learn/scikit-learn/pull/34034) — TST: RBF kernel numerical gradient check (`#26502`) | **Closed without merge** (`2026-05-18`). | Added `test_rbf_gradient_numerical_check` using `scipy.optimize.approx_fprime` in `sklearn/gaussian_process/tests/test_kernels.py` (`+45/-0`) and a towncrier entry (`+1/-0`, 4 commits). | `CI:Linter failure` label added on open (follow-up commits removed a duplicate import and fixed changelog location/format); `virchan` (MEMBER) closed it: "#26502 is still under discussion to determine how to resolve the issue. With that said, I'm closing this PR." Cross-referenced later in `#34252`. | Submitted a PR claiming `Resolves #26502` before maintainers decided how to resolve the issue. |

</details>

<details>
<summary><b>whanyu1212/QuantRL-Lab — 2 PRs (2 closed w/o merge)</b></summary>

| PR | Status | What I did | What went wrong | Mistake made (closed w/o merge) |
|---|---|---|---|---|
| [QuantRL-Lab#36](https://github.com/whanyu1212/QuantRL-Lab/pull/36) — `feat(observations): VolatilityObservationStrategy` | **Closed without merge** (`2026-07-01`, self-closed). | Added `VolatilityObservationStrategy` (`volatility_aware.py`, `+51/-0`) and `__init__.py` export (`+1/-0`), then in commit `284b0c9e` (`style: fix flake8 linting errors`) touched 19 files including 18 unrelated `examples/` and `src/` files (`+85/-24` total across 20 files). | Initial CI tripped on flake8 errors; commit `284b0c9e` modified 18 unrelated files despite the PR body claiming "Skipped running the formatter over legacy files". Owner `whanyu1212` replied on `2026-05-23` that they had been busy and might relax linting requirements, then gave no further review; no check-runs recorded on HEAD `9258f50304fe4e1b2780d41957b32f1f2cafda3f`. | Polluted a 2-file feature PR with formatting edits across 18 unrelated files (contradicting the PR description), and self-closed without a comment after ~6 weeks of no maintainer follow-up. |
| [QuantRL-Lab#37](https://github.com/whanyu1212/QuantRL-Lab/pull/37) — `feat(data): yfinance crypto data fetcher` | **Closed without merge** (`2026-07-01`, self-closed). | Added `fetch_crypto_data()` using `yfinance` in `src/quantrl_lab/data/crypto.py` (`+39/-0`) and exported it from `src/quantrl_lab/data/__init__.py` (`+1/-0`, 2 commits). | Zero maintainer replies/reviews. On HEAD `10a98460`, check-runs show `Run Linting: failure`, `Run Tests: skipped`, `RL Framework Compatibility: skipped`, `deploy: success` — contradicting the author's comment on PR `#36` claiming "the Crypto fetcher one" should be "completely green now". | Claimed linting was fixed and CI was green when `Run Linting` still failed on HEAD `10a98460` (skipping tests), and self-closed without a closing note. |

</details>

<details>
<summary><b>mrskashifali/ReasonOrbit — 3 PRs (3 merged, collaborative)</b></summary>

| PR | Status | What I did | What went wrong | Mistake made (closed w/o merge) |
|---|---|---|---|---|
| [ReasonOrbit#1](https://github.com/mrskashifali/ReasonOrbit/pull/1) — `feat(auth): email OTP verification…` | **Merged** (`2026-09-02` by `mrskashifali`, head `Aditya`). | Merged 2 commits (`4f90a263`, `9a80b919`, `+4472/-424` across 30 files) adding community features (migrations `007_community_features.sql`, members, roles, polls, sub-groups, ownership transfer) and collaborative PDF annotations (`008_resource_annotations.sql`, `PdfAnnotationOverlay.tsx`). | Title/body still reflect earlier email-OTP work (`… layer, Orbit scoring, and clean admin controls`) unrelated to the 2 commits/30 files; carries the exact same commits, diff, and merge commit (`41a87fc6cf98ef4ce71e43615296f505b7a7c9c9`) as PR `#3` (merged 2s apart). 0 comments/reviews. | — |
| [ReasonOrbit#2](https://github.com/mrskashifali/ReasonOrbit/pull/2) — `FEAT: Update frontend/backend logic and Admin.` | **Merged** (`2026-08-22` by `mrskashifali`, head `aditya`). | Updated frontend admin dashboard, services, routes, and types (`+1557/-306` across 7 files, 1 commit `b7b5fe8b`), including `dist/index.html` and `cloudflared-linux-amd64.deb`. | Committed binary package `reason-orbit-frontend/cloudflared-linux-amd64.deb` (`+0/-0`) and built artifact `dist/index.html`; PR body lists backend files (`schema.sql`, `db.js`, `trafficTracker.js`, `index.js`, `auth.js`, `adminController.js`, `authController.js`, `adminRoutes.js`) absent from the 7-file PR diff. 0 comments/reviews. | — |
| [ReasonOrbit#3](https://github.com/mrskashifali/ReasonOrbit/pull/3) — `feat(community):` | **Merged** (`2026-09-02` by `mrskashifali`, head `aditya`). | Co-merged duplicate of PR `#1` carrying the exact same 2 commits (`4f90a263`, `9a80b919`) and 30 files (`+4472/-424`). | Truncated title (`feat(community): `) and body (` add members directory...……sub-groups...`); duplicate of PR `#1` resolving to identical merge commit `41a87fc6cf98ef4ce71e43615296f505b7a7c9c9` (merged 2s after `#1`). 0 comments/reviews. | — |

</details>

<details>
<summary><b>Issues Opened — 5 issues (2 open, 3 closed)</b></summary>

| Issue | Status | Summary & Outcome |
|---|---|---|
| [apache/arrow#50312](https://github.com/apache/arrow/issues/50312) — `[Python][Parquet] FIXED_LEN_BYTE_ARRAY fails to cast to UUID on Python 3.14 / Nightly builds` | **Closed** (`COMPLETED`, `2026-08-18` by `rok`, closed by merged PR `apache/arrow#50325` by `parker-cassar`). | Filed from `pandas#65647` with a clean reproducer. Note: issue body stated it "works perfectly on Python 3.13 and below" and only failed on "Python 3.14 / Nightly builds", whereas `rhshadrach` caught it failing on Python 3.11 + PyArrow 24.0 in `pandas#65647`. |
| [pandas-dev/pandas#65676](https://github.com/pandas-dev/pandas/issues/65676) — `ENH/API: Architectural Audit - Are other inplace=True methods bypassing CoW reference tracking?` | **Closed** (`COMPLETED`, `2026-08-19` by `rhshadrach`; labels included `Closing Candidate`). | `rhshadrach` (`2026-05-20`) initially welcomed investigation/a PoC while correcting the `pd.options.mode.copy_on_write` misconception (setting it False has no effect in 3.x). Later `jbrockmendel` (`2026-08-12`) commented: `"This looks like a lot of AI text to say “improve test coverage”"`; `rhshadrach` (`2026-08-19`) replied `"Agreed @jbrockmendel - closing."`. |
| [pandas-dev/pandas#71918](https://github.com/pandas-dev/pandas/issues/71918) — `BUG: np.nan not masked in FloatingArray when Series initialized with dtype="Float64" from list containing strings` | **Closed** (`COMPLETED`, `2026-12-15` by `jbrockmendel`, closed by GiTaDi-CrEaTe's own merged PR `pandas#71952`). | Clean minimal reproducer and root-cause note split out from `pandas#66110` review; assigned to `GiTaDi-CrEaTe`; `zheng-guannan577` checked before duplicating and GiTaDi-CrEaTe confirmed active work. |
| [scikit-learn#34032](https://github.com/scikit-learn/scikit-learn/issues/34032) — Silent `float32 -> float64` upcasting in `Pipeline([StandardScaler()])` | **Open** (labels `Bug`, `Needs Investigation`, 0 assignees, created `2026-05-17`, 4 comments). | Reported silent `float32 -> float64` upcasting in `Pipeline([StandardScaler()])` on `sklearn 1.8.0`. `ogrisel` (MEMBER, `2026-05-20`) said it looked like a consequence of `#12338`, suggested investigating chunked transforms, and added `Needs Investigation`. `GiTaDi-CrEaTe` (`2026-05-22`) offered to run `gen_batches`/`memory_profiler` benchmarks and report back (no follow-up posted). Two later commenters could not reproduce: `lcrmorin` (`2026-08-25`, clean `scikit-learn==1.8.0` locally and on Kaggle: `float32` preserved end-to-end) and `Higgs32584` (CONTRIBUTOR, `2026-10-06`, `sklearn 1.10.dev0`: "I do not achieve the silent upcast."). |
| [QuantRL-Lab#38](https://github.com/whanyu1212/QuantRL-Lab/issues/38) — `SortinoRewardStrategy` / `DownsideRiskRewardStrategy` proposal | **Open** (no labels, 0 assignees, created `2026-05-19`, 0 comments). | Proposal for a `SortinoRewardStrategy`/`DownsideRiskRewardStrategy` implementing `BaseRewardStrategy` asking `@whanyu1212` whether MAR should be static or a rolling benchmark; no replies. |

</details>

<br>

## Engineering Stack

**Languages**  
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![C++](https://img.shields.io/badge/C++-00599C?style=flat-square&logo=cplusplus&logoColor=white)
![C](https://img.shields.io/badge/C-A8B9CC?style=flat-square&logo=c&logoColor=black)
![Java](https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-336791?style=flat-square&logo=postgresql&logoColor=white)

**AI, Math & Data Science**  
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?style=flat-square&logo=scipy&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=flat-square&logo=tensorflow&logoColor=white)
![Keras](https://img.shields.io/badge/Keras-D00000?style=flat-square&logo=keras&logoColor=white)
![Hugging Face](https://img.shields.io/badge/Hugging_Face-FFD21E?style=flat-square&logo=huggingface&logoColor=black)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557c?style=flat-square&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white)
![Apache Spark](https://img.shields.io/badge/Apache_Spark-E25A1C?style=flat-square&logo=apachespark&logoColor=white)

**Backend & Databases**  
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=flat-square&logo=django&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-43853D?style=flat-square&logo=node.js&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-4EA94B?style=flat-square&logo=mongodb&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=flat-square&logo=sqlite&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white)
![Apache Kafka](https://img.shields.io/badge/Apache_Kafka-231F20?style=flat-square&logo=apachekafka&logoColor=white)

**Systems, DevOps & Architecture**  
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)
![Ubuntu](https://img.shields.io/badge/Ubuntu-E95420?style=flat-square&logo=ubuntu&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazonaws&logoColor=white)
![Google Cloud](https://img.shields.io/badge/Google_Cloud-4285F4?style=flat-square&logo=googlecloud&logoColor=white)
![Azure](https://img.shields.io/badge/Azure-0089D6?style=flat-square&logo=microsoftazure&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![Nginx](https://img.shields.io/badge/Nginx-009639?style=flat-square&logo=nginx&logoColor=white)
![Vim](https://img.shields.io/badge/Vim-019733?style=flat-square&logo=vim&logoColor=white)
![Tmux](https://img.shields.io/badge/Tmux-1BB91F?style=flat-square&logo=tmux&logoColor=white)

<br>

## Philosophy

> Show, don't tell. If I can't derive it, I can't claim to understand it. If the code can't be checked against ground truth, it isn't proof of anything.

<br>

## Activity & Analytics

<p align="center">
  <em>"Price is what you pay. Value is what you get."</em><br>
  <em>"Code is ink; documentation is the footnote."</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Lines_of_Code-1.06M+-2ea44f?style=flat-square&logo=github&logoColor=white" alt="Lines of Code" />
</p>

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=GiTaDi-CrEaTe&show_icons=true&theme=radical&hide_border=true" alt="GitHub Stats" />
  <img src="https://github-readme-streak-stats.herokuapp.com/?user=GiTaDi-CrEaTe&theme=radical&hide_border=true" alt="GitHub Streak" />
</p>

<p align="center">
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=GiTaDi-CrEaTe&bg_color=0D1117&color=36BCF7&line=36BCF7&point=FFFFFF&area=true&hide_border=true" alt="Activity Graph" />
</p>

---

### GitHub Trophies

<p align="center">
  <a href="https://github.com/ryo-ma/github-profile-trophy">
    <img src="https://github-profile-trophy.vercel.app/?username=GiTaDi-CrEaTe&theme=radical&no-frame=true&no-bg=true&margin-w=15" alt="Trophies" />
  </a>
</p>

---

### Contribution City & Snake

<p align="center">
  <img src="https://raw.githubusercontent.com/GiTaDi-CrEaTe/GiTaDi-CrEaTe/main/profile-3d-contrib/profile-night-view.svg" alt="3D Graph" />
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/GiTaDi-CrEaTe/GiTaDi-CrEaTe/output/github-contribution-grid-snake-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/GiTaDi-CrEaTe/GiTaDi-CrEaTe/output/github-contribution-grid-snake.svg">
    <img alt="GitHub Contribution Grid Snake" src="https://raw.githubusercontent.com/GiTaDi-CrEaTe/GiTaDi-CrEaTe/output/github-contribution-grid-snake.svg">
  </picture>
</p>
