# Frozen plan: keyword battery from the Collins Papers on the unread letter ciphers (Elphin, Waterford W1, Mitchelstown)

Lead agent (Claude Opus 5.5), 14 Dec 2026. New test design, registered before running: the earlier frozen tests on these messages (elphin1921/PLAN.md, PLAN_v2.md; waterford1921/PLAN.md; south2_1921/PLAN.md) missed. Since then a page-by-page scan of 13 more brigade files turned up keywords G.H.Q. or brigades named in 1921 (inputs.txt). This plan tests only those words, single and (for Elphin, after Archer's two-keyword system) as ordered pairs, in both G.H.Q. set-ups. It is not a refishing of the dictionary: the key list is fixed by period documents.
Controls: 20 shuffles of each message's body letters through the same battery (seeds 6000-6019).
Pass mark (per message, all): best above its best control by >= 0.25 per scored quadgram; decode English over >= 80% of known letters (lead) and >= 70% (independent reader). Otherwise a miss.
