AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.

# 5 dec - NOTE J2 set2 v1.2 5Dec2026

**This is the single J2 set2 run that departure v1.2 allows.** Departure v1.2 (MANIFEST f34476c5..., #1023 issuecomment-7428574673) gave it the set2 instructions with the Windows path C:/home/claude/sj2_b/set2. It ran once, on 5 Dec 2026, and answered all 38 crops.

The run was audited by the prompt's own test before this freeze. It opened or named no path outside its folder, used no web tool and named no URL. It made 82 tool calls, one of them a shell call inside its own folder, which is disclosed. Verdict: PASS. The audit used audit_pass4.py, which covers the v1.1 test and also checks for web tools and URLs.

Only call z is scored from this set, once, by PREREG_SIGNCHECK v1.0 section 5.

The checks were done with AI tools and no person checked each record by hand.
