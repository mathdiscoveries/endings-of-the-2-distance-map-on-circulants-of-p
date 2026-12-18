/-
Copyright (c) 2026 Tyler B. Hughes. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Tyler B. Hughes
-/
module

public import PrimeEndings
import Mathlib.Tactic.NormNum.Prime

/-!
# Sanity Tests and Hypothesis-Satisfiability Witnesses (`PrimeEndings.Sanity`)

Concrete affirmative and negative unit tests for every specification definition
in `Challenge.lean` (`metamourGraph`, `OddCirculant.Sym`, `PrimeEndings.Valid`,
`other`, `weight`, `Pair`, `graph`, `ReachesEmpty`, `ReachesCycle`, and
`Doubles`), plus canonical hypothesis-satisfiability witnesses for every
binder-bearing compared theorem (`ends_mutual`, `trichotomy`, `labelled_count`)
and a concrete calibration check for `exception` at `p = 11`.
-/

@[expose] public section

namespace PrimeEndings.Sanity

open Finset SimpleGraph Function OddCirculant PrimeEndings
open OddMetamourPeriodsOfCirculantGraphsCycles

local instance instFactPrime13 : Fact (Nat.Prime 13) :=
  ⟨by norm_num⟩

private theorem quad13_valid : Valid ({1, -1, 2, -2} : Finset (ZMod 13)) := by
  unfold Valid OddCirculant.Sym
  decide

/-- Affirmative `metamourGraph` check: in `C_5`, vertices `0` and `2` are adjacent in `M(C_5)`. -/
theorem sanity_metamourGraph_pos :
    (metamourGraph (circulantGraph (({1, -1} : Finset (ZMod 5)) : Set (ZMod 5)))).Adj 0 2 := by
  have hc := pair_conn (show (1 : ZMod 5) ≠ 0 by decide)
  rw [metamourGraph_circulantGraph_eq hc.1 hc.2,
    twoStepSet_pair (by omega) ⟨2, rfl⟩ isUnit_one]
  have hc2 := pair_conn (show (2 * (1 : ZMod 5)) ≠ 0 by decide)
  rw [circulantGraph_adj_iff hc2.1 hc2.2]
  decide

/-- Negative `metamourGraph` check: in `C_5`, adjacent vertices `0` and `1` are not adjacent in `M(C_5)`. -/
theorem sanity_metamourGraph_neg :
    ¬ (metamourGraph (circulantGraph (({1, -1} : Finset (ZMod 5)) : Set (ZMod 5)))).Adj 0 1 := by
  have hc := pair_conn (show (1 : ZMod 5) ≠ 0 by decide)
  rw [metamourGraph_circulantGraph_eq hc.1 hc.2,
    twoStepSet_pair (by omega) ⟨2, rfl⟩ isUnit_one]
  have hc2 := pair_conn (show (2 * (1 : ZMod 5)) ≠ 0 by decide)
  rw [circulantGraph_adj_iff hc2.1 hc2.2]
  decide

/-- Negative `metamourGraph` check: `metamourGraph` has no self-loops. -/
theorem sanity_metamourGraph_irrefl :
    ¬ (metamourGraph (circulantGraph (({1, -1} : Finset (ZMod 5)) : Set (ZMod 5)))).Adj 0 0 :=
  SimpleGraph.irrefl _

/-- Affirmative `OddCirculant.Sym` check: `{1, -1} ⊆ ZMod 13` is negation-symmetric. -/
theorem sanity_sym_pos : OddCirculant.Sym ({1, -1} : Finset (ZMod 13)) :=
  (pair_conn (show (1 : ZMod 13) ≠ 0 by decide)).2

/-- Negative `OddCirculant.Sym` check: `{1} ⊆ ZMod 13` is not negation-symmetric. -/
theorem sanity_sym_neg : ¬ OddCirculant.Sym ({1} : Finset (ZMod 13)) := by
  intro h
  have h1 : (-1 : ZMod 13) ∈ ({1} : Finset (ZMod 13)) := h 1 (Finset.mem_singleton_self 1)
  revert h1
  decide

/-- Affirmative `Valid` check: `{1, -1} ⊆ ZMod 13` is a valid connection set. -/
theorem sanity_valid_pos : Valid ({1, -1} : Finset (ZMod 13)) :=
  pair_conn (show (1 : ZMod 13) ≠ 0 by decide)

/-- Negative `Valid` check: `{0} ⊆ ZMod 13` fails `0 ∉ S`. -/
theorem sanity_valid_neg_zero : ¬ Valid ({0} : Finset (ZMod 13)) := by
  intro h
  exact h.1 (Finset.mem_singleton_self 0)

/-- Negative `Valid` check: `{1} ⊆ ZMod 13` fails symmetry. -/
theorem sanity_valid_neg_asym : ¬ Valid ({1} : Finset (ZMod 13)) := by
  intro h
  exact sanity_sym_neg h.2

/-- Affirmative `other` check: `2 ∈ other {1, -1}` in `ZMod 13`. -/
theorem sanity_other_pos : (2 : ZMod 13) ∈ other ({1, -1} : Finset (ZMod 13)) :=
  mem_other.mpr ⟨by decide, by decide⟩

/-- Negative `other` check: `0 ∉ other {1, -1}` in `ZMod 13`. -/
theorem sanity_other_neg_zero : (0 : ZMod 13) ∉ other ({1, -1} : Finset (ZMod 13)) := by
  intro h
  exact (mem_other.mp h).1 rfl

/-- Negative `other` check: `1 ∉ other {1, -1}` in `ZMod 13`. -/
theorem sanity_other_neg_mem : (1 : ZMod 13) ∉ other ({1, -1} : Finset (ZMod 13)) := by
  intro h
  exact (mem_other.mp h).2 (Finset.mem_insert_self 1 _)

/-- Affirmative `weight` check: `{1, -1, 2, -2} ⊆ ZMod 13` has weight `4`. -/
theorem sanity_weight_pos : weight ({1, -1, 2, -2} : Finset (ZMod 13)) = 4 := by
  have hcard : #({1, -1, 2, -2} : Finset (ZMod 13)) = 4 := by decide
  have htot := card_total quad13_valid
  unfold weight
  omega

/-- Affirmative `weight` check: the empty connection set on `ZMod 13` has weight `0`. -/
theorem sanity_weight_empty : weight (∅ : Finset (ZMod 13)) = 0 := by
  unfold weight
  simp

/-- Negative `weight` check: `{1, -1, 2, -2} ⊆ ZMod 13` does not have weight `0`. -/
theorem sanity_weight_neg : weight ({1, -1, 2, -2} : Finset (ZMod 13)) ≠ 0 := by
  rw [sanity_weight_pos]
  decide

/-- Affirmative `Pair` check: `{1, -1} ⊆ ZMod 13` is a generating opposite pair. -/
theorem sanity_pair_pos : Pair ({1, -1} : Finset (ZMod 13)) :=
  ⟨1, by decide, rfl⟩

/-- Negative `Pair` check: `∅ ⊆ ZMod 13` is not a pair. -/
theorem sanity_pair_neg : ¬ Pair (∅ : Finset (ZMod 13)) := by
  rintro ⟨a, -, h⟩
  exact Finset.insert_ne_empty a {-a} h.symm

/-- Affirmative `graph` check: `0` and `1` are adjacent in `graph {1, -1}` on `ZMod 13`. -/
theorem sanity_graph_pos :
    (graph ({1, -1} : Finset (ZMod 13))).Adj 0 1 := by
  have hv := sanity_valid_pos
  rw [graph, circulantGraph_adj_iff hv.1 hv.2]
  decide

/-- Negative `graph` check: `0` and `2` are not adjacent in `graph {1, -1}` on `ZMod 13`. -/
theorem sanity_graph_neg :
    ¬ (graph ({1, -1} : Finset (ZMod 13))).Adj 0 2 := by
  have hv := sanity_valid_pos
  rw [graph, circulantGraph_adj_iff hv.1 hv.2]
  decide

/-- Affirmative `ReachesEmpty` check: `∅ ⊆ ZMod 13` reaches the empty graph at step `0`. -/
theorem sanity_reachesEmpty_pos : ReachesEmpty (∅ : Finset (ZMod 13)) :=
  ⟨0, empty_graph⟩

/-- Negative `ReachesEmpty` check: `{1, -1} ⊆ ZMod 13` does not reach the empty graph. -/
theorem sanity_reachesEmpty_neg : ¬ ReachesEmpty ({1, -1} : Finset (ZMod 13)) := by
  intro h
  rcases (reaches_empty le_rfl sanity_valid_pos).mp h with he | hf
  · have h1 : (1 : ZMod 13) ∈ (∅ : Finset (ZMod 13)) := he ▸ Finset.mem_insert_self 1 _
    exact Finset.notMem_empty 1 h1
  · have hp2 := pair_size le_rfl sanity_pair_pos
    have htot := card_total (S := (∅ : Finset (ZMod 13))) empty_valid
    rw [hf] at hp2
    simp at htot
    omega

/-- Affirmative `ReachesCycle` check: `{1, -1} ⊆ ZMod 13` reaches a cycle at step `0`. -/
theorem sanity_reachesCycle_pos : ReachesCycle ({1, -1} : Finset (ZMod 13)) :=
  ⟨0, 1, by decide, rfl⟩

/-- Negative `ReachesCycle` check: `∅ ⊆ ZMod 13` does not reach a cycle. -/
theorem sanity_reachesCycle_neg : ¬ ReachesCycle (∅ : Finset (ZMod 13)) := by
  intro h
  rcases (reaches_cycle le_rfl empty_valid).mp h with hp | hc
  · exact sanity_pair_neg hp
  · have hp2 := pair_size le_rfl hc
    have htot := card_total (S := (∅ : Finset (ZMod 13))) empty_valid
    simp at htot
    omega

/-- Affirmative `Doubles` check: `{1, -1} ⊆ ZMod 13` follows the doubling orbit from step `0`. -/
theorem sanity_doubles_pos : Doubles ({1, -1} : Finset (ZMod 13)) :=
  doubles le_rfl sanity_valid_pos (Or.inl sanity_pair_pos)

/-- Negative `Doubles` check: `∅ ⊆ ZMod 13` does not enter a doubling cycle. -/
theorem sanity_doubles_neg : ¬ Doubles (∅ : Finset (ZMod 13)) := by
  rintro ⟨j, a, -, ha, h⟩
  exact sanity_reachesCycle_neg ⟨j, a, ha, by simpa using h 0⟩

/-- Canonical hypothesis-satisfiability witness for `PrimeEndings.ends_mutual`:
`p = 13` and `S = {1, -1, 2, -2}` satisfy `13 ≤ p`, `Valid S`, and `2 < weight S`. -/
theorem ends_mutual_nonvacuous :
    ∃ (p : ℕ) (_ : Fact p.Prime) (S : Finset (ZMod p))
      (_ : 13 ≤ p) (_ : Valid S) (_ : 2 < weight S), True := by
  refine ⟨13, instFactPrime13, {1, -1, 2, -2}, le_rfl, quad13_valid, ?_, trivial⟩
  have h := sanity_weight_pos
  omega

/-- Canonical hypothesis-satisfiability witness for `PrimeEndings.trichotomy`:
`p = 13` and `S = {1, -1}` satisfy `13 ≤ p` and `Valid S`. -/
theorem trichotomy_nonvacuous :
    ∃ (p : ℕ) (_ : Fact p.Prime) (S : Finset (ZMod p))
      (_ : 13 ≤ p) (_ : Valid S), True :=
  ⟨13, instFactPrime13, {1, -1}, le_rfl, sanity_valid_pos, trivial⟩

/-- Canonical hypothesis-satisfiability witness for `PrimeEndings.labelled_count`:
`p = 13` satisfies `Fact p.Prime` and `13 ≤ p`. -/
theorem labelled_count_nonvacuous :
    ∃ (p : ℕ) (_ : Fact p.Prime) (_ : 13 ≤ p), True :=
  ⟨13, instFactPrime13, le_rfl, trivial⟩

/-- Concrete calibration check for `PrimeEndings.exception` at `p = 11`. -/
theorem sanity_exception_pos :
    minimalPeriod metamourGraph
      (circulantGraph (({1,-1,2,-2} : Finset (ZMod 11)) : Set (ZMod 11))) = 5 :=
  PrimeEndings.exception

end PrimeEndings.Sanity
