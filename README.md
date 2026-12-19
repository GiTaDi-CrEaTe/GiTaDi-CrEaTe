# Hi, I'm Adi.

I'm a student interested in computer science, especially algorithms, numerical computing, and software systems. I like understanding why an implementation works, where its assumptions fail, and how to test the difference.

[GitHub](https://github.com/GiTaDi-CrEaTe) · [Selected projects](#selected-work) · [Open-source contributions](#selected-contributions) · [Portfolio site source](./public/index.html) · [Deployment instructions](./DEPLOY.md)

---

## Interactive portfolio

A separate portfolio page includes searchable project cards, category filters, expandable technical notes, and a light/dark theme switch. The source is in [`public/index.html`](./public/index.html). To publish it, select **GitHub Actions** under **Settings → Pages** and follow the [deployment guide](./DEPLOY.md).

## Current focus

I spend most of my time on three things: studying the mathematical ideas behind algorithms, building small systems that make those ideas concrete, and contributing fixes to established codebases.

## Independent study: Foundations Lab

**[MIT-OCW-Portfolio — From Proof to Experiment](https://github.com/GiTaDi-CrEaTe/MIT-OCW-Portfolio)**

An independent study based on publicly available MIT OpenCourseWare material. It is not an MIT programme and I am not affiliated with MIT.

The repository covers six subjects: discrete mathematics, linear algebra, algorithms, probability, machine learning, and artificial intelligence. Rather than stopping at problem-set solutions, I implemented selected methods and tested where numerical precision, model assumptions, or algorithmic heuristics break down.

A few concrete details from the repository:

- Eight figures document the capstone experiments and validation work.
- The test suite contains 58 tests covering the implementations.
- The Computational Reliability Index (CRI) holdout experiment reports AUROC **0.949** and F1 **0.897** on Dataset B. These are repository-reported experimental results; the methodology, datasets, and limitations are documented alongside them.

Useful entry points: [capstone experiments](https://github.com/GiTaDi-CrEaTe/MIT-OCW-Portfolio/tree/main/capstone) · [research report](https://github.com/GiTaDi-CrEaTe/MIT-OCW-Portfolio/blob/main/RESEARCH_REPORT.md) · [failure notebook](https://github.com/GiTaDi-CrEaTe/MIT-OCW-Portfolio/blob/main/lab_notebook/failures_and_fixes.md) · [limitations](https://github.com/GiTaDi-CrEaTe/MIT-OCW-Portfolio/blob/main/LIMITATIONS.md)

<details>
<summary>Courses and the questions I explored</summary>

| Course | Main question |
|---|---|
| 6.042J — Mathematics for Computer Science | What guarantees come from proofs, invariants, and exact arithmetic? |
| 18.06 — Linear Algebra | When do numerical methods lose stability, even when residuals look small? |
| 6.006 — Introduction to Algorithms | How do data-structure invariants affect performance and correctness? |
| 6.041 — Probabilistic Systems Analysis | How does Bayesian updating behave when the model assumptions are wrong? |
| 6.036 — Introduction to Machine Learning | How do gradient calculations, initialization, and step size affect learning? |
| 6.034 — Artificial Intelligence | How much search can heuristics remove without sacrificing optimality? |

</details>

## Selected work

### [Aero-KV](https://github.com/GiTaDi-CrEaTe/aero-kv) — Go storage engine

A sharded, in-memory key-value database with per-shard locking, binary-safe write-ahead logging, snapshot compaction, LRU eviction, TTL expiration, and RESP2/RESP3 support. It can be embedded in a Go program or run as a TCP server. The repository includes benchmarks, race-check notes, and usage examples.

### [Interframe](https://github.com/GiTaDi-CrEaTe/interframe) — Unreal Engine continuity checks

A local-first diagnostic tool for Unreal Engine 5.8 Level Sequences. It reads sequence and actor metadata first, then uses selective render checks for issues such as missing references, unexpected state changes, transform discontinuities, occlusion, and appearance regressions.

### [CNN compression study](https://github.com/GiTaDi-CrEaTe/Compressing-Convolutional-Neural-Networks-for-Offline-Educational-Deployment) — MNIST

A controlled comparison of magnitude-based pruning and post-training INT8 quantization for CPU-only deployment. In the repository's reported MNIST test, the combined pruned + INT8 model reaches 98.78% accuracy at 61,800 bytes (3.64× smaller than the 224,892-byte FP32 baseline). The repository also explains why pruning alone did not reduce the dense model file size.

## Selected contributions

These are merged changes in upstream projects:

- **[pandas #71952](https://github.com/pandas-dev/pandas/pull/71952)** — corrected validity-mask handling for `np.nan` when a nullable `FloatingArray` is built from a sequence containing strings; added regression coverage.
- **[pandas #65647](https://github.com/pandas-dev/pandas/pull/65647)** — added a Parquet UUID regression test. The investigation also led to [Apache Arrow issue #50312](https://github.com/apache/arrow/issues/50312).
- **[LLVM #237571](https://github.com/llvm/llvm-project/pull/237571)** — fixed poison-mask handling in a `VectorCombine` shuffle transformation and added regression tests.

<details>
<summary>Browse the complete contribution history</summary>

- [All pull requests](https://github.com/pulls?q=is%3Apr+author%3AGiTaDi-CrEaTe+-user%3AGiTaDi-CrEaTe)
- [Open pull requests](https://github.com/pulls?q=is%3Apr+author%3AGiTaDi-CrEaTe+-user%3AGiTaDi-CrEaTe+is%3Aopen)
- [Merged pull requests](https://github.com/pulls?q=is%3Apr+author%3AGiTaDi-CrEaTe+-user%3AGiTaDi-CrEaTe+is%3Amerged)
- [Issues opened](https://github.com/issues?q=is%3Aissue+author%3AGiTaDi-CrEaTe+-user%3AGiTaDi-CrEaTe)

These searches are live GitHub queries, so this section does not need manually maintained PR counts.
</details>

## Tools I use

**Languages:** Python, Go, C, C++, SQL  
**Libraries and codebases:** NumPy, SciPy, pandas, PyArrow, pytest, LLVM  
**Workflow:** Linux, Git, automated tests, code review

## Engineering habits

- Reproduce a problem before changing code.
- Read the surrounding implementation and existing tests.
- Keep patches small enough to review carefully.
- Add a regression test for the behaviour being fixed.
- Document limitations instead of hiding them.

---

*I'm still learning. The repositories, experiments, and reviewed code changes are the best way to judge the work.*
