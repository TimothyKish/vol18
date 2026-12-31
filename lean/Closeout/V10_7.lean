theorem claim_v10_7
    (documented : Prop)
    (against_pre_reg_doi : Prop)
    (h_post : documented ∧ against_pre_reg_doi) :
    documented ∧ against_pre_reg_doi :=
  h_post
