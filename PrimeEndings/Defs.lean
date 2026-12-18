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
# Specification Definitions (`PrimeEndings.Defs`)

Defines the ten specification symbols (`metamourGraph`, `OddCirculant.Sym`,
`PrimeEndings.Valid`, `other`, `weight`, `Pair`, `graph`, `ReachesEmpty`,
`ReachesCycle`, and `Doubles`) verbatim as in `Challenge.lean`.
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

end PrimeEndings
end
