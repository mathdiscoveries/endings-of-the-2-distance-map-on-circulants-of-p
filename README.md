# Endings of the 2-Distance Map on Circulants of Prime Order

Standalone Lean 4 + Mathlib (`v4.35.0`) formalization classifying all eventual dynamical endings of the iterated metamour (2-distance) graph operator on labelled circulant graphs of prime order `p ≥ 13`, together with an explicit upper bound on the transient length, the exact labelled count `p - 1` of cycle-basin starts, and the period-5 exception at `p = 11`.

> **Disclosure:** Generated and checked by AI systems. No human mathematician has yet refereed the proof.

## Summary of Formally Checked Results

`Challenge.lean` states the self-contained specification (with the four expected Palomar Comparator `sorry` placeholders). `Solution.lean` and the `PrimeEndings` library prove all four compared theorems unconditionally with zero `sorry`, zero `native_decide`, and standard Lean 4 axioms only (`propext`, `Classical.choice`, `Quot.sound`):

| Compared theorem | Module | Mathematical content |
|---|---|---|
| `PrimeEndings.ends_mutual` | `PrimeEndings/Proof.lean` | For prime `p ≥ 13`, valid symmetric connection set `S ⊆ ZMod p \ {0}`, and `weight S > 2`, the orbit reaches a complementary diameter-2 oscillating pair `(G, Gᶜ)` (`G ≠ Gᶜ`, `G.ediam = 2`, `Gᶜ.ediam = 2`, `M(G) = Gᶜ`, `M(Gᶜ) = G`) by step `j ≤ 3 * (p / 2 - weight S) + 2`. |
| `PrimeEndings.trichotomy` | `PrimeEndings/Proof.lean` | For prime `p ≥ 13` and valid `S`: the orbit hits `⊥` iff `S = ∅` or `S = other ∅`; it reaches a generating pair `{a, -a}` iff `Pair S` or `Pair (other S)`, in which case it enters the doubling orbit `{2^k a, -(2^k a)}` by index `≤ 1`; otherwise it reaches a complementary diameter-2 oscillating pair by index `≤ 3 * (p / 2 - weight S) + 2`. |
| `PrimeEndings.labelled_count` | `PrimeEndings/Proof.lean` | For prime `p ≥ 13`, exactly `p - 1` distinct labelled circulant starting graphs on `ZMod p` reach a generating opposite-pair cycle. |
| `PrimeEndings.exception` | `PrimeEndings/Proof.lean` | At `p = 11`, the labelled circulant `Cay(ZMod 11, {1, -1, 2, -2})` has minimal period `5` under `metamourGraph`. |

## Package Layout

- `Challenge.lean` — Palomar Comparator specification (`metamourGraph`, `OddCirculant.Sym`, `PrimeEndings.Valid`, `other`, `weight`, `Pair`, `graph`, `ReachesEmpty`, `ReachesCycle`, `Doubles`, and the four compared theorems).
- `Solution.lean` — Palomar Comparator solution re-exporting `PrimeEndings`.
- `PrimeEndings.lean` — Root library module importing `PrimeEndings.Defs` and `PrimeEndings.Proof`.
- `PrimeEndings/Defs.lean` — Specification definitions verbatim as in `Challenge.lean`.
- `PrimeEndings/Proof.lean` — Complete unconditional proof including self-contained proofs of the finite Kneser sumset inequality (`OddCirculant.kneser`), sumset-atom rigidity (`OddCirculant.Atoms.structure_of_self`), weight monotonicity, the three-step growth lemma, and the labelled count bijection (sharing the Kneser/2-atom/radius foundation with the sibling formalization `odd-metamour-periods-of-circulant-graphs-cycles` / `OddCirculant`, whose `p = 11` period-5 result is specialized in `PrimeEndings.exception` as the sharpness witness forcing `p ≥ 13`).
- `PrimeEndings/Sanity.lean` — Affirmative and negative definition checks for all ten specification symbols, canonical hypothesis-satisfiability witnesses for every binder-bearing compared theorem (`ends_mutual_nonvacuous`, `trichotomy_nonvacuous`, `labelled_count_nonvacuous`), and a concrete check for `exception`.
- `PrimeEndings/Verify.lean` — `#print axioms` audit covering the 252 explicitly listed public theorems of `PrimeEndings/Proof.lean` (excluding the 37 public definitions and structures in `PrimeEndings/Defs.lean` and `PrimeEndings/Proof.lean`, as well as `PrimeEndings/Sanity.lean`).
- `PrimeEndings/BARRIERS.md` — Formalization scope and boundaries.

## Prior Work and Related Work

- **Sibling formalization (`odd-metamour-periods-of-circulant-graphs-cycles` / `OddCirculant`):** Companion formalization in the same archive sharing the self-contained Kneser sumset, finite-group 2-atom rigidity, centering, and radius-restriction foundation in `Proof.lean`; `PrimeEndings.exception` specializes its `p = 11` period-5 circulant result as the sharpness witness forcing `p ≥ 13` for the prime-order trichotomy (no external publication chronology is implied between these companion formalizations).
- **W. Q. Erickson, D. Herden, J. Meddaugh, M. R. Sepanski, M. Minyard, and K. Rosengartner (2024)**, *Limits and Periodicity of Metamour 2-Distance Graphs* (`arXiv:2409.02306`, read in full): introduces the signed doubling order `μ(n)` for odd cycles (Definition 5.1 and Theorem 5.2), characterizes complementary diameter-2 period-2 pairs, classifies connected period-3 graphs (Theorem 7.5), and conjectures finiteness at each odd metamour period (Conjecture 7.7), without treating prime-order circulant dynamical endings or transient bounds.
- **M. Kang (2026)**, *Finiteness at each odd metamour period*, Zenodo (`doi:10.5281/zenodo.24453773`, 2026-11-22; paper PDF read in full): shows (§2) that a diameter-2 graph in the image of `M` alternates with its complement (using this to exclude such phases from nontrivial odd returns) and bounds the order of connected graphs returning to the same labelled graph after an odd number `k` of metamour steps, giving finitely many isomorphism classes at each odd period; the prime-order circulant basin partition and the time to reach these phases are separate questions.
- **M. DeVos (2013)**, *A short proof of Kneser's addition theorem for abelian groups* (`arXiv:1303.3539`, read in full): short intersection-union proof adapted for the self-contained finite Kneser sumset inequality (`OddCirculant.kneser`) in `PrimeEndings/Proof.lean`.
- **M. Kneser (1953)**, *Abschätzung der asymptotischen Dichte von Summenmengen*, *Math. Z.* 58, 459–484 (`doi:10.1007/BF01174162`, zbMATH record consulted): original historical source of Kneser's addition theorem for abelian groups.
- **Y. O. Hamidoune (2008)**, *Some additive applications of the isoperimetric approach*, *Ann. Inst. Fourier (Grenoble)* 58 (6), 2007–2036 (`doi:10.5802/aif.2404`, zbMATH record consulted): source of the §8 isoperimetric 2-atom method followed in the self-contained finite-group 2-atom development (`OddCirculant.Atoms.structure_of_self`) inside `PrimeEndings/Proof.lean`, distinct from a classical Vosper's theorem route.
- **E. Gaar and D. Krenn (2023)**, *A characterization of graphs with regular distance-2 graphs*, *Discrete Appl. Math.* 324, 181–218 (`doi:10.1016/j.dam.2022.09.020`): background reference introducing the "metamour graph" terminology for the 2-distance graph and studying graphs with regular 2-distance graphs.
- **A. Azimi and M. Farrokhi Derakhshandeh Ghouchan (2017)**, *Self 2-distance graphs*, *Canad. Math. Bull.* 60 (1), 26–42 (`doi:10.4153/CMB-2016-071-6`): background reference on graphs isomorphic to their own 2-distance graph.
- **B. Zelinka (2000)**, *A note on periodicity of the 2-distance operator*, *Discuss. Math. Graph Theory* 20 (2), 267–269 (`doi:10.7151/dmgt.1125`): background reference initiating periodicity questions for the 2-distance graph operator and noting period-2 complementary diameter-2 graphs.

## Build and Verify

```bash
lake build PrimeEndings Challenge Solution PrimeEndings.Sanity PrimeEndings.Verify
```

In an environment where the Palomar `comparator` Lake tool for `leanprover/lean4:v4.35.0` is installed (`lakefile.toml` pins only Mathlib `v4.35.0`), replay the 4-theorem specification comparison against `comparator.json`:

```bash
lake comparator --inadvisably-no-sandbox --config comparator.json
```

Axiom verification (`PrimeEndings/Verify.lean`) and definition/hypothesis checks (`PrimeEndings/Sanity.lean`) confirm zero `sorry` outside `Challenge.lean`, zero `native_decide`, and standard Lean 4 axioms only across the 252 explicitly listed public theorems of `PrimeEndings/Proof.lean` (excluding the 37 public definitions and structures in `PrimeEndings/Defs.lean` and `PrimeEndings/Proof.lean`, as well as the 28 theorems plus 1 local instance — 29 kernel-audited entries — in `PrimeEndings/Sanity.lean`).

## License

Apache-2.0 (`LICENSE`).

## Prior Work and Antecedents

- Ramuel P. Ching, I. J. L. Garces, "Characterizing $2$-Distance Graphs and Solving the Equations $T_2(X)=kP_2$ or $K_m \cup K_n$" ([arXiv:1510.00924](https://arxiv.org/abs/1510.00924)).
- Yandong Bai, Pedro P. Cortés, Reza Naserasr, Daniel A. Quiroz, "Characterizing and recognizing exact-distance squares of graphs" ([arXiv:2211.02699](https://arxiv.org/abs/2211.02699)).
- S. H. Jafari, S. R. Musawi, "Connectivity of 2-distance graphs" ([arXiv:2306.15301](https://arxiv.org/abs/2306.15301)).
- S. H. Jafari, S. R. Musawi, "Diameter of 2-distance graphs" ([arXiv:2403.07646](https://arxiv.org/abs/2403.07646)).
- Oleksiy Al-saadi, Joseph Natal, "Diameter Constraints in 2-distance Graphs" ([arXiv:2501.01575](https://arxiv.org/abs/2501.01575)).
- Gregory Demo, David Lund, Oleksiy Al-saadi, "On the Periodicity of k-distance Graphs" ([arXiv:2606.25493](https://arxiv.org/abs/2606.25493)).

Note: Checksums printed in the paper or companion dossier identify the audited source files as of that document's build. `READER_CHECKSUMS.json` maps each shipped file whose bytes differ from those digests to the copy supplied here: `reader_sha256` is the digest of the shipped file in this repository, `source_sha256` is the pre-export source digest before reader-copy edits, and `dossier_sha256` records the pre-edit dossier digest for Lean files whose comments changed after the dossier was built while their Lean code stayed identical. Verification receipts and fidelity manifests (`receipt.json`, `fidelity.json`) are reissued on recertification and do not carry `dossier_sha256` entries in `READER_CHECKSUMS.json` (and appear there only when reader-copy sanitization modifies them), so their digests can differ from the printed ones.
