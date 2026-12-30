import DiracMassDip

/-!
# Axiom Audit for Dirac Mass-Dip Paired Reentrant Resonance Turns

Verifies that all Challenge theorems compile cleanly with zero `sorry` and depend
solely on the standard Lean 4 axioms `[propext, Classical.choice, Quot.sound]`.
-/

#print axioms DiracMassDip.hardy_pair
#print axioms DiracMassDip.birth_dive_separation
#print axioms DiracMassDip.dive_strict_order
#print axioms DiracMassDip.dive_subsoluble_positivity
#print axioms DiracMassDip.threshold_orientation
#print axioms DiracMassDip.reentrant_double_crossing
