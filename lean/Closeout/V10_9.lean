theorem claim_v10_9
    {Domain : Type}
    (headline : Domain → Prop)
    (scramble dualScramble : Domain → Domain)
    (z : Domain)
    (seeded : Domain → Prop)
    (decisiveTest : Prop)
    (no_scramble : ∀ d, headline d → scramble d = d)
    (no_dual_scramble : ∀ d, headline d → dualScramble d = d)
    (z_unseeded : ¬ seeded z)
    (test_absent : ¬ decisiveTest) :
    (∀ d, headline d → scramble d = d ∧ dualScramble d = d) ∧ ¬ seeded z ∧ ¬ decisiveTest := by
  constructor
  · intro d hd
    exact ⟨no_scramble d hd, no_dual_scramble d hd⟩
  · constructor
    · exact z_unseeded
    · exact test_absent
