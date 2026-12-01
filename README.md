# Partner supports and punctures of binary nearly perfect covering codes

This archive checks the finite examples, small-length exclusions, and algebraic controls for Yuta Kawakami's paper on extended nearly perfect binary radius-one covering codes (ENP1CCs). The proofs of the general theorems are in the manuscript.

## Replay

With Python 3.10 or later (standard library only), run the following command from the extracted directory.

```sh
python3 -B run.py
```

The launcher checks the SHA-256 manifest, runs each verifier in an isolated Python interpreter with assertions enabled, and compares the full transcript with `expected.log`. A successful run exits with status 0 and prints that transcript. No network, compiler, solver, or installation step is required.

## What is checked

| Verifier | Check |
| --- | --- |
| `small_lengths.py` | Enumerates all radius-one covers of the required size at punctured lengths 2 and 4. The 6 and 40 labelled covers respectively each have two Type A coordinates after extension. Also reads the four length-nine representatives. |
| `profiles.py` | Verifies the 32 even codewords in each length-nine root, the square-neighbour equation at every cube vertex, and all 36 punctures. Each 8-bit target is covered, and each selected word has exactly one partner. The four profiles distinguish ten marked punctures, as explained below. The Type I counts attainable by Type C at length eight are 2, 4 and 8. For all 36 punctures, the support of the cube-indicator derivative has size four times the number of Type II pairs, and its Walsh degree is at most three. |
| `check-switch.py` | Applies two-transposition switches in disjoint blocks of a 15-coordinate Hamming code. The even extension covers the odd side of the 17-cube; a 16-coordinate Type B puncture uses two prescribed partner supports. |
| `coset_ranks.py` | Computes binary ranks for sets of at most four directions in a fixed four-dimensional index subspace at parameters 4 and 5. Tests examples of all the same (rank, cardinality) pairs at the theorem's threshold parameter 9. There are 131,328 possible edges in 513 coordinates; the least codimension in the greedy avoidance argument is 26. |
| `ranks.py` | Constructs the two parity-check matrices over the binary representation of the finite field for parameters 4 through 12, verifies their common component symmetry, and checks combined rank twice the parameter. |
| `fiber17.py` | Reconstructs the manuscript's length-17 field construction. Checks the diamond-code neighbour equation on all 131,072 cube vertices, enumerates the partners of all 4,096 even words and obtains mixed punctures in every coordinate. |
| `allc17.py` | Builds a separate length-17 witness. For each of the 17 punctures, tests all 65,536 target points for coverage and all 4,096 codewords for partner uniqueness and distance. |

The two length-17 examples have the same multiset of Type I pair counts: 128 on fifteen coordinates, 256 on one, and 1,920 on one (2,048 pairs in total). Their word lists use different coordinates/constructions and their SHA-256 values are recorded separately. A distinction between isometry classes is not needed for the theorem.

The arbitrary-graph construction at all parameters at least 9, the extremal Type I count at every admissible length under consideration, and the all-Type-C construction for all parameters at least 4 are analytic theorems. The parameter checks here supply finite controls and test the worked examples. No length-513 covering code needs to be stored.

## Why the length-nine test is exhaustive

The input `checks/Q9-parity-seeds.json` contains four explicit even word lists. Only their words are used. For each extended code, count for every coordinate the unordered partner pairs that disagree there. The four sorted lists written in exponential notation (value followed by multiplicity) are

| Root | Counts | Distinct counts |
| --- | --- | ---: |
| 1 | zero seven times, 16 twice | 2 |
| 2 | 2 eight times, 16 once | 2 |
| 3 | zero six times, 8 twice, 16 once | 3 |
| 4 | zero four times, 4 four times, 16 once | 3 |

Each root has 16 pairs. A coordinate with count 16 gives a Type A puncture. Counts of a marked coordinate and the sorted full profile are preserved by isometries of a marked extended code. Conversely, any isometry of two punctured codes lifts to an isometry of their marked even extensions: extend the coordinate permutation to the two marked positions and set the deleted translation bit so that the translation has even parity. Thus distinct full profiles distinguish punctures from different roots, and distinct counts distinguish marks within a root. The ten distinguished punctures account for all equivalence classes by the published classification of length-eight binary radius-one covers of size 32. Every other even extension is therefore isometric to one of these four roots; an odd extension translates to an even one. The external input is the ten-class theorem. Reference representatives from a published database are not needed.

P. R. J. Östergård and W. D. Weakley, “Classification of binary covering codes,” *Journal of Combinatorial Designs* 8 (2000), 391–401. The number ten is also given in G. Kéri, “Classification Results for Non-Mixed and Mixed Optimal Covering Codes: a Survey,” Table I, p. 175. [Classification paper](https://onlinelibrary.wiley.com/doi/10.1002/1520-6610%282000%298%3A6%3C391%3A%3AAID-JCD1%3E3.0.CO%3B2-R) · [Survey table](https://old.sztaki.hu/~keri/codes/survey.pdf#page=5)

## Provenance

The author's earlier eight-cube supplement already describes these four extended covering types and their ten puncture types. The odd-cube paper establishes exhaustiveness using coordinate orbits. Here the multiplicities of partner directions distinguish the punctures and certify the length-nine exclusion. [Eight-cube supplement](https://github.com/kami9811/q8-local-identifying-codes-reproduction/tree/v1.0.0/q8/prior) · [Odd-cube paper and software](https://doi.org/10.5281/zenodo.24724600)

The author archived the precursors of these checks in two fixed research packages. Five scripts (`allc17.py`, `fiber17.py`, `ranks.py`, `small_lengths.py`, and `check-switch.py`) and the four short-code word lists were extracted byte for byte. The first four scripts and word lists come from `mixed/` in `odd-cube-followup-audit.zip` (SHA-256 `43653c32aa2e534a692ea6f33f7c895c3d10fcff1b39dd87063285cf2065a023`). The switch check comes from `general/` in `odd-cube-independent-audit.zip` (SHA-256 `b26b9e4c6e5e553bf8e73979076699c4f5896a855a790464aac116444dae49ae`). Both archives' hashes were checked before extraction. The other two verifiers and the manifest-checking launcher were written for this release. The length-nine data also appear in the author's odd-cube verification archive. [Fixed word lists](https://github.com/kami9811/odd-cube-local-identifying-codes-reproduction/blob/bbf6ab8653fa14f13d6391a272f621bb2e11a132/q9/Q9-parity-seeds.json)
