/-
Copyright (c) 2026 Tyler B. Hughes. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Tyler B. Hughes
-/
module

public import Mathlib.Algebra.Field.ZMod
public import Mathlib.Combinatorics.SimpleGraph.Basic
public import Mathlib.Combinatorics.SimpleGraph.Circulant
public import Mathlib.Combinatorics.SimpleGraph.Diam
public import Mathlib.Combinatorics.SimpleGraph.Metric
public import Mathlib.Data.Finset.Card
public import Mathlib.Data.Fintype.Card
public import Mathlib.Data.ZMod.Basic
public import Mathlib.Dynamics.PeriodicPts.Defs

/-!
# Palomar Challenge: Endings of the 2-Distance Map on Circulants of Prime Order

Standalone Lean 4 + Mathlib (`v4.35.0`) specification (definitions verbatim as
in `PrimeEndings/Defs.lean`, matched by `Solution.lean` via `comparator.json`).
By design of the Palomar Comparator interface, the compared theorems in
`Challenge.lean` intentionally hold `sorry` placeholders; `Solution.lean` and
the `PrimeEndings` library prove all four theorems unconditionally with zero
`sorry`, zero `native_decide`, and standard axioms only.
-/

@[expose] public section

namespace OddMetamourPeriodsOfCirculantGraphsCycles

/-- The metamour graph (2-distance graph) `M(G)` of a simple graph `G`: same
vertex set, and `x ~ y` exactly when the graph distance from `x` to `y` in `G`
is `2`. -/
def metamourGraph {V : Type*} (G : SimpleGraph V) : SimpleGraph V :=
  SimpleGraph.fromRel fun x y => G.edist x y = 2

end OddMetamourPeriodsOfCirculantGraphsCycles

namespace OddCirculant

/-- Symmetry of a finite subset of an additive commutative group under negation. -/
def Sym {G : Type*} [AddCommGroup G] (A : Finset G) : Prop :=
  ∀ x ∈ A, -x ∈ A

end OddCirculant

section
open Finset Function SimpleGraph OddCirculant
open OddMetamourPeriodsOfCirculantGraphsCycles

namespace PrimeEndings

variable {p : ℕ} [Fact p.Prime] {S : Finset (ZMod p)}

/-- A valid connection set on `ZMod p`: excludes `0` and is negation-symmetric. -/
def Valid (S : Finset (ZMod p)) : Prop :=
  0 ∉ S ∧ OddCirculant.Sym S

/-- Complement of `S` among the nonzero residues of `ZMod p`. -/
def other (S : Finset (ZMod p)) : Finset (ZMod p) :=
  univ \ insert 0 S

/-- `min #S #(other S)` (equals min of degree and missing-neighbour count when `Valid S`). -/
def weight (S : Finset (ZMod p)) : ℕ :=
  min #S #(other S)

/-- `S` is a single nonzero opposite pair `{a, -a}` (generating a `p`-cycle for odd prime `p`). -/
def Pair (S : Finset (ZMod p)) : Prop :=
  ∃ a : ZMod p, a ≠ 0 ∧ S = {a, -a}

/-- The labelled circulant graph `Cay(ZMod p, S)`. -/
def graph (S : Finset (ZMod p)) : SimpleGraph (ZMod p) :=
  circulantGraph (S : Set (ZMod p))

/-- The orbit of `graph S` under `metamourGraph` reaches the empty graph. -/
def ReachesEmpty (S : Finset (ZMod p)) : Prop :=
  ∃ j : ℕ, metamourGraph^[j] (graph S) = ⊥

/-- The orbit of `graph S` under `metamourGraph` reaches a generating opposite-pair cycle. -/
def ReachesCycle (S : Finset (ZMod p)) : Prop :=
  ∃ (j : ℕ) (a : ZMod p), a ≠ 0 ∧ metamourGraph^[j] (graph S) = graph {a,-a}

/-- From index `j ≤ 1` onward, the orbit follows the doubling steps `{2^k a, -(2^k a)}`. -/
def Doubles (S : Finset (ZMod p)) : Prop :=
  ∃ (j : ℕ) (a : ZMod p), j ≤ 1 ∧ a ≠ 0 ∧
    ∀ k : ℕ, metamourGraph^[k+j] (graph S) = graph {2^k*a,-(2^k*a)}

/-- For prime `p ≥ 13` and `2 < weight S`, the orbit reaches a complementary
diameter-2 oscillating pair within `3 * (p / 2 - weight S) + 2` steps. -/
theorem ends_mutual (hp : 13 ≤ p) (v : Valid S) (big : 2 < weight S) :
    ∃ j ≤ 3 * (p / 2 - weight S) + 2, ∃ G : SimpleGraph (ZMod p),
      metamourGraph^[j] (graph S) = G ∧ G ≠ Gᶜ ∧ G.ediam = 2 ∧ Gᶜ.ediam = 2 ∧
        metamourGraph G = Gᶜ ∧ metamourGraph Gᶜ = G := by
  sorry

/-- Complete dynamical trichotomy for prime-order circulants with `p ≥ 13`. -/
theorem trichotomy (hp : 13 ≤ p) (v : Valid S) :
    (ReachesEmpty S ↔ S = ∅ ∨ S = other ∅) ∧
    (ReachesCycle S ↔ Pair S ∨ Pair (other S)) ∧
    (ReachesCycle S → Doubles S) ∧
    (¬ReachesEmpty S → ¬ReachesCycle S →
      ∃ j ≤ 3 * (p / 2 - weight S) + 2, ∃ G : SimpleGraph (ZMod p),
        metamourGraph^[j] (graph S) = G ∧ G ≠ Gᶜ ∧ G.ediam = 2 ∧ (Gᶜ).ediam = 2 ∧
        metamourGraph G = Gᶜ ∧ metamourGraph Gᶜ = G) := by
  sorry

/-- Exactly `p - 1` labelled circulant starting graphs on `ZMod p` (`p ≥ 13` prime)
reach a generating opposite-pair cycle under `metamourGraph`. -/
theorem labelled_count (p : ℕ) [Fact p.Prime] (hp : 13 ≤ p) :
    ∃ B : Finset (SimpleGraph (ZMod p)), #B = p - 1 ∧
      ∀ G, G ∈ B ↔ ∃ S : Finset (ZMod p), Valid S ∧ ReachesCycle S ∧ graph S = G := by
  sorry

/-- At `p = 11`, the labelled circulant `Cay(ZMod 11, {1, -1, 2, -2})` has minimal
period `5` under `metamourGraph`. -/
theorem exception :
    minimalPeriod metamourGraph
        (circulantGraph (({1,-1,2,-2} : Finset (ZMod 11)) : Set (ZMod 11))) = 5 := by
  sorry

end PrimeEndings
end
