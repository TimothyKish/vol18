# Old-Programme Closeout Contract (`ledger_closeout/` ONLY)

1. **Strict Scope Firewall:** Read and write ONLY inside `ledger_closeout/`. NEVER read, modify, or reference `engine_vectorpull/`, `lakes_vectorpull/`, `configs_vectorpull/`, `engine_vectorcompass/`, `configs_reach02/`, or `runs/`.
2. **Type Triage (Automatic):**
   - `definition`, `derivation`, `method` -> eligible for Lean 4.
   - `coincidence`, `empirical`, `narrative`, `analogy`, `speculative` -> immediately emit `FIREWALLED`.
3. **Hard Per-Claim Budget (No Endless Loops):**
   - `max_distinct_strategies = 3`
   - `max_lean_compiler_attempts = 15`
   - `max_wall_clock_seconds = 600` (10 minutes per claim)
   - On hitting ANY ceiling, write `UNRESOLVED-WITHIN-BUDGET` and move on. NEVER re-enter a locked claim.
4. **Allowed Terminal Verdicts (Exactly Five):**
   - `PROVED` (kernel-checked in Lean 4 with zero `sorry`/`admit`/`axiom` given stated postulates)
   - `REFUTED` (explicit counterexample or contradiction verified by Lean 4 or CrossHair+Z3)
   - `UNPROVABLE-IN-SET` (not expressible/derivable in available lemmas/operators)
   - `UNRESOLVED-WITHIN-BUDGET` (budget exhausted; leaning-falsified, not retried)
   - `FIREWALLED` (coincidence / empirical / narrative / analogy)
