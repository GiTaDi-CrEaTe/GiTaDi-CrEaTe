# Adityajyoti Kar (Adi)

16 · Systems, compilers, and numerical computing · India  
Contact: [kar323834@gmail.com](mailto:kar323834@gmail.com)

I work mostly below the high-level API layer: debugging middle-end compiler passes, reading array/runtime internals, and implementing math and systems primitives from scratch to see where idealized models break on real hardware.

## Open Source

### LLVM (`llvm/llvm-project`)
Middle-end IR passes (`VectorCombine`, `LoopLoadElim`, `AssumeBundleBuilder`), focusing on poison/UB semantics and miscompilation bugs:
- **Merged:** [#237571](https://github.com/llvm/llvm-project/pull/237571): fix miscompilation in `VectorCombine::shrinkPhiOfShuffles` when mask selects poison
- **Open:** [#239315](https://github.com/llvm/llvm-project/pull/239315) (div/rem UB guard in `foldSelectShuffle`, approved), [#239998](https://github.com/llvm/llvm-project/pull/239998) (vector splitting reductions), [#239652](https://github.com/llvm/llvm-project/pull/239652) (`LoopLoadElim` alias checking across non-header PHIs), [#237309](https://github.com/llvm/llvm-project/pull/237309) (`AssumeBundleBuilder` offset alignment)

### pandas & Apache Arrow
- **Merged:** [pandas#71952](https://github.com/pandas-dev/pandas/pull/71952): mask `np.nan` in `FloatingArray` when initialized from sequences with strings (filed [pandas#71918](https://github.com/pandas-dev/pandas/issues/71918))
- **Merged:** [pandas#65647](https://github.com/pandas-dev/pandas/pull/65647): `to_parquet` / `read_parquet` `uuid.UUID` round-trip test through PyArrow, which uncovered [apache/arrow#50312](https://github.com/apache/arrow/issues/50312) (Python 3.14 `FIXED_LEN_BYTE_ARRAY` -> `UUID` cast regression, later fixed upstream)
- **Open:** [pandas#66110](https://github.com/pandas-dev/pandas/pull/66110): `to_numeric` `NaN`/`NA` mask sync with `dtype_backend` (approved, milestoned for 3.2)

## Selected Projects

- **[aero-kv](https://github.com/GiTaDi-CrEaTe/aero-kv):** Sharded in-memory KV engine in Go with CRC32-framed WAL durability, snapshot compaction, O(1) LRU eviction, and Redis RESP2/RESP3 protocol support.
- **[obsidian-proxy](https://github.com/GiTaDi-CrEaTe/obsidian-proxy):** Layer 7 reverse proxy and load balancer in Go with active health checks and weighted round-robin routing.
- **[MIT-OCW-Portfolio](https://github.com/GiTaDi-CrEaTe/MIT-OCW-Portfolio):** From-scratch Python/NumPy implementations across six MIT OCW subjects, stress-testing numerical stability, conditioning, finite-difference cancellation, and Bayesian misspecification against ground truth.
- **[Compressing-Convolutional-Neural-Networks-for-Offline-Educational-Deployment](https://github.com/GiTaDi-CrEaTe/Compressing-Convolutional-Neural-Networks-for-Offline-Educational-Deployment):** Controlled study of magnitude pruning (70% sparsity) and INT8 TFLite quantization on MNIST (224.9 KB FP32 -> 61.8 KB INT8 at 98.78% test accuracy).

## Tools

`C++` · `LLVM IR` · `Python` · `Go` · `NumPy` · `CMake` · `Linux` · `Git`
