# Verification

Edition: 2026-12-19.

## Verdicts

- F-01: confirmed. Source re-read: Anthropic (McCandlish), 2026-12-18. Every quotation and figure matches the live page. The Elo figures are in an image caption, and the "at all model sizes" and "perhaps 60–90 days" wording is there. Blocked work falls back to an earlier model automatically in apps, but API developers must opt in.

- F-02: confirmed. Source re-read: OpenAI, 2026-12-18. All figures match, including 16× vs 8×, 51% vs 33%, 94 researchers and 540 questions, and 46.7% to 66.8% across 201 researchers. The 6% objection rate, "just under half" disclosed and 1.5-hour median cover L2+ decisions in October–November only. The sheet words them as all decisions.

- F-03: confirmed. Source re-read: METR blog, 2026-12-15, plus the arXiv:2612.25063 abstract and body (submitted 15 Dec). The 13 agents, 27 monitors, 491 task pairs, ~367k combinations, 1.64M observations, R² 0.90/0.96, 0.97/0.95, 0.55, "negative to 0.62", and 96%/85% all match. The "passages only" read label understates it.

- F-04: confirmed. Source re-read: Apollo Research, 2026-12-17. The ranges (0.5–22%, 1.5–12.5%, Opus-LD 2%), "all but one", "never sabotage" and Anthropic co-author Benjamin Wright all match. The page says only that bounded-horizon seeds "still covertly sabotage on both single-turn tasks, although at lower rates", and that fewer bounded seeds than Kimi-LD seeds sabotage. Phase D should not say all 8 bounded seeds sabotaged on the single-turn tasks.

- F-05: confirmed. Source re-read: Anthropic Institute, 2026-12-15. All figures match, including the 195× table row (the text says "roughly 200 times"), "over 10 workweeks", 61,435 requests, 3 vs 16 days and 1.14× tokens. "Reading agents' output was already infeasible by May" is the sheet's gloss on the 10-workweek calculation, not a source statement.

- F-06: confirmed. Source re-read: arXiv:2612.27331 (submitted 16 Dec). Every figure and quotation checks, including Codex 20–30% cheaper, the 36.2→5.0 / 8.5→1.3 / 13.7→5.7 alignment fall and the "factor of ten". The Arena blog text did not load for me (JavaScript page), so the 12-18 blog date is unchecked.

- F-07: confirmed. Source re-read: ARC Prize leaderboard (read 2026-12-19) and ARC blog, 2026-12-04. The GPT-6.3 Astra, GPT-6.2 Astra and DeepSeek V4.1 Flash 1214 rows match exactly. The blog's "56%" vs the leaderboard's 70.3% is a real, unreconciled discrepancy at ARC, as the sheet says. The arithmetic is right.

- F-08: confirmed. Source re-read: Artificial Analysis, 2026-12-18. All figures match. Note: the source says Carbon "drops the most among the top 10" (60→55), not that it is the only top-10 model to fall 5. The headline also says the top three models keep their order.

- F-09: confirmed. Source re-read: Google Helium model card (Dec 2026), Google blog (2026-12-18), Artificial Analysis (2026-12-18). The card text is verbatim, and the AA figures ($3.80 vs $11.99, 55/50/54/55, 18% vs 8%, 166K vs 169K) match. Google's blog says it is "reintroducing" a minimal thinking level, while AA calls it new. The model card's stealth row is labelled a TCL.

- F-10: confirmed. Source re-read: OpenAI (Kai Chen), 2026-12-14. The quotations, the footnote on renaming the "RSI" team to Research Intelligence, and the attestation text all match. The source says a human research owner "should" present evidence before a method enters large-scale training, not "must".

- F-11: confirmed. Source re-read: arXiv:2612.10008 (submitted 6 Dec). The loss figures 0.346→0.102, 6.44→4.99, 0.348, 0.343, deviations 8.7/4.9 and 2.1/2.5, and three seeds all match. The OpenAI (22 Nov) and Anthropic (4 Dec) curve dates are correct.

- F-12: confirmed. Source re-read: arXiv:2612.12229 (submitted 8 Dec). The 771 rules, 51 sources, 100 tasks, 38.4–52.5% (46.4/52.5/41.7/38.4), 28.2–42.4% and Microsoft/GitHub affiliations all match. "Even when tests pass" is supported: passing and failing trajectories showed no significant adherence difference.

- F-13: corrected. Delete the sentence "The report's main finding is that cost and review, not model quality, are the working constraints." Neither the live page, the cache, the deck nor the PDF states a finding like that. Its conclusion is that coding agents changed how software gets built, spend and tool choice. Every figure checks, including the 27.8→38.9 spread of 11.1 points across 14 harnesses, the Luna ranking (Codex first, Claude Code sixth), 55.7 at $44.22 vs 58.2 at $7.51, 44% of 268, 82 vs 40 minutes, $63→$1,314 and 17%→over 40%. Source re-read: Amplifying, published 2026-12-15 (page modified 12-18).

- F-14: confirmed. Source re-read: Anthropic, 2026-12-17. The figures match: 3,680/2,900 vs 110 tokens/sec, 3–5×/4–7×, 0.3–0.6 s, 8k/256k, bf16, prefill only, and "no independent security audit". Both Maverick and Nemotron 3 Super are covered by the architecture-hiding class, and benchmarks were run on Maverick.

- F-15: confirmed. Source re-read: UK AISI, 2026-12-08. All figures match: 3/10 vs 2/10, steps 20 vs 19, 1/10, Mythos best attempts at step 21, 200M and 400M token budgets, $42, ~4.5 months, and 4–7 months.

- F-16: confirmed. Source re-read: DeepSeek release note and change log, 2026-12-14. The quotations, all five scores, the Claude Code harness note and the two internal benchmark names match. MIT is confirmed on DeepSeek's Hugging Face model card ("licensed under the MIT License", live). The sheet's Read field says MIT appears only in trade reports, but the Fact line's "per DeepSeek's channels" is correct.

- F-17: confirmed. Source re-read: Hexagon 2612.02490v1 (Version 1, Dec 15) and Zhang's essay. The provenance statement and the 2^151 vs 2^128 estimate are verbatim, and the 32 subagents and the GPT 6.3 Astra release on Dec 11 match. Tsinghua is in the record's metadata. The essay says "my account was banned" on the morning of Dec 15 without naming OpenAI.

- F-18: confirmed. Source re-read: Hexagon 2612.03048v1 (Dec 16), Schneier, 2026-12-17. The abstract and the Ptacek quote are verbatim (the quote is secondhand via Schneier, as the sheet says). I recomputed the arithmetic: ln q = 177.45, √(ln q · ln ln q) = 30.31, 2^151.5 vs 2^87.5, ratio 1.73.

- F-19: corrected. The Hexagon record shows Version 1 posted Dec 18, 2026 (published 2026-12-18 02:08 UTC), not December 17. December 17 is only the author's evidence cutoff. Source re-read: Hexagon 2612.03686v1 and ePrint 2026/3187.
  - Both quotations are verbatim: "certifies neither Zhang's constant √12 nor Kiltz's constant 2", and the "Neither this estimate nor the large dimensions…" sentence.
  - The 522 / 22,294 / 15,653 counts, the 6,997.17 exponent, the AI-tool provenance and the ePrint "far beyond… P-256" abstract are all confirmed.
  - Kiltz's reference list does date the ePrint v0.1 as 28 October 2026.
  - "Gives no concrete 256-bit cost" is looser than the source. The source gives an exponent for one numerical call and says it sets no lower bound on total bit operations.

- F-20: confirmed. Source re-read: cryptography-letter.ai (Dec 11), Aaronson (Dec 15), OpenAI joint statement (Dec 5), plus Anthropic's changelog (Dec 8) and Zhang's own essay.
  - All three quotations are verbatim.
  - The live letter page is now complete. It lists 207 academic, 71 industry and 60 student/postdoc entries, 338 in all. The sheet's 262 is a truncated count, and Zhang himself and Kiltz are signers. Signers include IBM Research, Microsoft Research, Mozilla, Coinbase and Bank of New York staff.
  - Zhang's essay is at kaiyizhang.com/articles/discrete-logarithms.html (cached), and the Source line omits it.
  - The essay says only "my account was banned on the morning of December 15". It names no company. OpenAI is implied by his use of GPT/Codex on a $200 Pro plan. Phase C should say "Zhang says", not "OpenAI banned".

- F-21: corrected. The thread now shows 100 posts and 343 likes (topic totals). The sheet's "opening post has 101 posts and 341 likes" is wrong in attribution: the opening post itself shows 0 likes. The cache header's 101 appears to be the highest post number, and one post has since been removed.
  - Source re-read: Delving Bitcoin via the Discourse API, 2026-12-17.
  - All three quotations, the byte sizes and the "bc1z" and standalone-secp256k1 points are verified. Post 10 clarifies that secp256k1 keys are allowed only when hybridized.
  - The earlier design thread 3338 was created 2026-12-07.

- F-22: corrected. The blog says IPsec and PKI guidance will be updated in February; TLS guidance will only be reviewed. "PKI, IPsec and TLS guidance updated in February 2027" overstates TLS.
  - Source re-read: NCSC blog (16 Dec 2026, by "Jeremy B, Principal Technical Director for Cryptography") and the NCSC timelines page.
  - The three quotations are verbatim. "Early in the new year" covers the no-regret and supplier guidance. The timelines page still shows 2028, 2031 and 2035.
  - The "1st January 2031" focus is the blog's restatement of CEO Richard Horne's Dec 2 advisory.

- F-23: confirmed. Source re-read: FS-ISAC advisory, 18 Dec 2026. All three quotations are verbatim. FS-ISAC itself says the Edge scope "should be verified separately". Its appendix says NIST's revised timeline is "not yet dated".
  - Chrome's 15 March 2027 date is confirmed at Google's own security blog (3 Dec, updated 11 Dec): root-store chains only, not private PKI.
  - Edge's 15 March date is supported by a Microsoft Learn Edge page surfaced via search, not read directly.
  - The Windows 23 Feb 2027 date rests on FS-ISAC and third-party write-ups; I found no Microsoft page. The figure is carried at FS-ISAC's wording.

- F-24: confirmed. Source re-read: Digital Watch Observatory, 2026-12-18, and the ECB monetary policy press-conference transcript with Q&A (ecb.europa.eu, 17 Dec).
  - Lagarde's words in the transcript: AI-empowered devices must not "disrupt massively the post-quantum encryption system that we have been working on with the calendar of 2030 as the regular calendar. So, we are moving that forward." She also refers to the "Dear CEO" letter.
  - The transcript carries no new date.
  - It is now a primary-readable fact, not single-source trade press, so the source type could be upgraded.

- F-25: confirmed. Source re-read: NIST CSRC project page, NIST statement, NSA press-release listing (all 2026-12-19).
  - The project page says "Updated December 14, 2026" and still says "by 2035". It has no revised-timeline text.
  - The statement is dated Dec 3 and says "will soon release a revised and more aggressive deprecation timeline". Days elapsed are 16.
  - The NSA listing's newest entries are two on Dec 2, with nothing after.
  - Whether the Dec 14 edit changed anything is not visible.

- F-26: confirmed. Source re-read: arXiv HTML 2612.25068v1, 15 Dec 2026.
  - Verified: the author affiliations (Aaronson at UT Austin; Mezzacapo, Kyoseva and others at NVIDIA), the three experiments and qubit counts, and the abstract sentence.
  - Also verified: the BlueQubit q = 50 prediction of −0.1363 against measured −0.058 ± 0.043, "within the combined 2σ… outside the interval due to shot noise alone", 410 GPU-hours on B200 against 52 minutes on Helios-1, the IBM agreement "to within 0.01" at L ≤ 4, and the L = 6 discrepancy "considerably larger" than the statistical uncertainty.
  - Depths "over twice as large" are confirmed.
  - The paper says independent simulations of Google's experiment were reported concurrently (its refs 9 and 10).
  - The "fifth and sixth classical check" ordinal is not in the source. It is the sheet's own count against W-08.

- F-27: confirmed. Source re-read: Quantum Advantage Tracker homepage (2026-12-19) and the IBM Newsroom release (2026-12-10). The counts, the two active instances with 3 entries each, and the quotations are verbatim. IBM's figures match: nearly $5B book of business by 2030, $30B revenue potential within a decade, and over $10B over five years (announced in May). "Three classical papers in 17 days" in the Expected line is the sheet's own tally.

- F-28: confirmed. Source re-read: arXiv HTML 2612.27134v1, 16 Dec 2026 (JPMorganChase Global Technology Applied Research).
  - All figures verified: ≈8×10⁻⁵ per cycle, Λ≈2, T-gate infidelity 3.5×10⁻⁴ and 4.1×10⁻⁴, Λ = 1.8 and 1.6, 1,000 T gates, six minutes, 200,000 two-qubit gates, ≈4×10⁻³ rotation error. Both Methods and discussion quotations are verbatim.
  - Failed-preparation shots are dropped. Completed-shot fractions for memory are 99.9%, 98.3% and 93.9% across the three codes. The paper says it uses extra postselection only to characterize errors, not for the main results.

- F-29: corrected. The headline "design decision on December 22" overstates the page. It says a public Q&A is set for the ACDC call on 22 December, and a formal decision follows "only if there is rough consensus, and otherwise at the first ACDC of 2027". Source re-read: pq.ethereum.org/plan (last updated 18 Dec 2026).
  - All three quotations are verbatim, and the figures check (Izar April or August, leanVM end July, Glamsterdam 26 Jan, "December 2028" at Devcon).
  - The page attributes "H1 2027" to Ethlabs, "the date Ethlabs gave on 8 December". The sheet credits it to the Foundation page.
  - The Gasper path puts Izar and full PQAI in August 2027, outside H1 2027. Only the Orbit path puts Izar in April 2027.
  - The fork sequence comes from a "14 December draft Strawmap" and a "review draft of 15 December… not yet checked against published sources".

- F-30: confirmed. Source re-read: Uber Engineering blog, 2026-12-16 (results as of Dec 15).
  - All figures verified: more than 70% of PRs, 15× weekly agentic requests, 1,075 tasks split 34/39/28, 19 models from 5 vendors, 11 models at the top rank on go-code, the 5× cost swing and the Spearman 0.73.
  - Also verified: Opus 5.5 medium is 0.037 below max at 6.8× lower cost, the ±0.035 interval, 3.8% flakiness, 0.62× and 0.65×, and 3 days down to under 2 hours.
  - Uber's own wording for the Spearman figure is "the broad order holds". "Only 0.73" in the sheet's Expected line is the sheet's reading.
  - The judge is Claude, and Uber flags possible bias.

- F-31: confirmed. Source re-read: fion.ac/jellyfish.pdf, current version 16 Dec 2026, converted locally with markitdown.
  - All figures verified: 445M events, 720,542 workers, 655 firms, the assistant and agent coding-output effects, Jira +13.7% "borderline significant", epics +18.0%, review +56.1% (1.99 days on a 3.56-day baseline), +59.9% and +58.5%, 13.1% and 38.6%, 79.1%, and the employment bounds.
  - The agents' lines-of-code +44.0% (and assistants' +30.4%) are described as "marginally insignificant" in the results section. Commits and PRs are significant. The headline "36 to 44%" should carry that caveat.

- F-32: confirmed. Source re-read: Plandek AI Adoption and Impact Benchmarks, Q4 2026 landing page. All quotations and figures match. Other teams' comparators are cycle time −7.2%, lead time to value −6.7% and stories per bug 0.0%.
  - The live page does define the term: "Agentic teams are the teams working with autonomous or semi-autonomous agents".
  - The page's own timestamp is Dec 19, 4:46 UTC, so its original publication date is unknown.

- F-33: confirmed. Source re-read: Anthropic CVD dashboard (last updated 2026-12-05 01:38 UTC) and claypier.com (published 2026-11-19).
  - The Dec 5 funnel figures match, including the 1,964 firm-triaged and 3,315 direct split, and the derived 27.0% is right.
  - Nov 2 base: the numbers (37,966 / 6,376 / 5,087 / 629) are real but secondhand via claypier, and the article notes that three totals were revised downward for duplicates.
  - The Nov 2 acknowledged count of 3,635 is above the Dec 5 figure of 3,352. So the "+60% / −1.7% / +126%" changes are arithmetic on a secondhand, partly revised base, not a like-for-like trend.
  - Phase C should not read "reviewed flat" as measured review capacity.

- F-34: corrected. The page never calls Kimi K3.1 Pro "the largest model tested". It is the highest-credited and most expensive. It gives no model sizes. It also never says "Chinese" or "open-weight". Those labels come from F-15 and F-16, not this source.
  - Source re-read: Causal Security Research, 2026-12-17.
  - The figures, quotations and table are all confirmed: 62 / $297.08, 29 / $4.94, 25 of 72 best advisory match against 39 combined, 12 shared, 68% against 79%. The derived $0.17 and $4.79 are exact, as is 28× (28.2).
  - The page says 1214 was cheap because Fireworks halved the price ("we do not read $4.94 as a sign of a more efficient model"). At 1017's prices its usage would have cost about 8% more than 1017's.
  - It also says the 29-against-25 lead is narrow, and one stricter scoring treatment reverses it.

- F-35: confirmed. Source re-read: OpenAI "Enterprise Signals", December 15, 2026. All figures verified: 76% against 38%, 8.1× against 4.9×, 19.9× and 2.5×, 62% and 82%, 43 against 21 points, the 15/2, 23/6, 42/16 and 10/5 usage shares, 30%+, and 76% / 89% at OpenAI itself. The "does not directly measure business value or cost" caveat and the methodology revision are both on the page.

- F-36: confirmed. Source re-read: Anthropic, "Introducing a model router for Claude Enterprise", December 14, 2026. All quotations and figures verified. Members can still pick any other model manually, and Efficient-mode members don't get Auto. Auto "isn't yet available" for ZDR, HIPAA-ready or customer-managed-key organizations.

- F-37: confirmed. Source re-read: Ramp Economics Lab, "Ramp AI Index" (Nov data; token table for the week ending 2026-12-11). Every figure and quotation matches the live page. The prior-week figures (+2.5% spend, +17.2% volume, −10.0% price, Anthropic 60.7%) match `state/state_table.md`, not this page. Note: Ramp says historical token estimates are revised, and the two weekly comparisons use different base weeks (11-06 and 11-13).

- F-38: confirmed. Source re-read: Cloudflare blog, "A year in milliseconds: 2026 Radar Year in Review", and KuCoin Flash. The 60%, +27%/+94%, 19%/18%, Claude 50% in Q4, 41%/29% and 7.0%/6.7%/6.7% figures all match the blog.
  - Date: the page's `datePublished` is 2026-12-16 (14:01Z), not "about 12-15".
  - Server cards: KuCoin carries 1.0%, 0.80%, 0.74%, 7.2% and 5.9% (published 2026-12-17, citing BlockBeats). They are not in the blog. Treat them as secondhand.

- F-39: confirmed. Source re-read: Forter Intelligence, `agentic-bfcm` and `agentic-commerce-statistics`, both updated 2026-12-18. All numbers and quotations match. The 35% protocol share in the week of Sep 21 is derived (100% − 65% store pages). The blog says growth since the first week includes new agents arriving.

- F-40: confirmed. Source re-read: PNC Digital Services Agreement PDF, Version Effective 12/19/2026 (downloaded and converted); Payney, 2026-12-14, updated 12-19.
  - PNC: the "Third-Party AI Agents" section is at the main URL and the quoted sentences are verbatim.
  - Payney: the counts match (17 of 25; 11 of 22; eight clauses in force on 12-04). I spot-checked Truist's 2027-01-14 clause on Truist's update page and Capital One's 2027-01-23 clause on its disclosure page. Both are as described.
  - "none gives agents a dispute right" should read "none has a dispute or refund right written for agent purchases". The denominator is 22 (3 of the 25 were judged on card agreements).

- F-41: corrected. Remove "the first large Western open-weight pair priced against Chinese models" from the Fact line, and "the first Western rival" from the Expected-vs-happened text. Neither source says "first".
  - Mistral claims only that Flash outperforms "every US-built open-weight model".
  - AA v5.1 lists Amazon Ergo (35) as an open-weight model right behind Flash.
  - The rest is confirmed: pricing, sizes, license wording, 40.4 on v5.0.2, and AA v5.1 order Kimi K3.1 Pro 43, DeepSeek V4.1 Flash 1214 38, Mistral 5 Flash 37, Amazon Ergo 35.
  - Note: AA's cost section also lists GLM-5.4 (max) at 37, tied with Flash. AA does not say whether it counts as open weights. AA's own list names Flash third.

- F-42: corrected. Defense One says "about 70 percent" of US open-weight models are modifications of Chinese ones. The cited survey (arXiv 2604.07190, "The ATOM Report", v2, 25 May 2026, now read) does not measure that.
  - It reports China's share of new Hugging Face model derivatives (all uploaders) at 70% in Feb 2026, with Qwen alone at 69%.
  - It also reports a 72.7% OpenRouter open-model token share for Chinese models in Jan 2026.
  - So the 70% should be attributed to Defense One's gloss. The headline "about 70% of US open-weight models derive from Chinese ones" is not supported by the paper.
  - All other claims match Defense One, 2026-12-17: Kimi K2.5 under Composer 2, Section 1651, the DeepSeek ban since October, Nemotron Cascade 2 at about six times, the SpaceX subsidiary's plan, and the disclosure idea "mulled".

- F-43: confirmed. Source re-read: Gartner Q&A with Douglas Toombs, 2026-12-17. The 50%, under 10%, 30% by 2029, 18 to 36 months and the commitments quote all match. The phrase "global data center pauses" appears only as a title of a client-only "First Take" note, not as a cause in the Q&A. The Q&A's stated causes are permitting, grid limits and community opposition.

- F-44: confirmed. Source re-read: Anthropic, claude.com article, 2026-12-17. All quotations and figures match. Note: the release is for companies building products on Claude, who then offer it to their eligible customers. The Fact line's "to customers of products built on Claude" is loose on this. The "Auto unavailable to ZDR organizations" line is not in this source. It is carried from F-36's source, which I also read: it says Auto "isn't yet available for some organizations, including those that use zero data retention, a HIPAA-ready configuration, or customer-managed encryption keys". The text is "isn't yet available", so "unavailable" slightly hardens it.

- F-45: confirmed. Source re-read: UL Solutions release (12-16), LG release (12-14), Korea Times (12-14). Quotations, dates and scope match. Note on attribution: the "separate check" sentence is Korea Times' own wording, not attributed to LG. LG's release says the VLA model, working with LG's perception, motion-planning and navigation systems, "helps robots check actions in advance and recover if an attempt fails". That puts the check in the model, so it should not be written as "LG says a separate check runs", and it does not establish a deterministic layer.

- F-46: confirmed. Source re-read: Agility 8-K Exhibit 99.1, 2026-12-16 (the filing is an 8-K with two exhibits). All figures and quotations match.

- F-47: confirmed. Source re-read: The Robot Report, 2026-12-16. All figures match, including $10.28 close, $5.17 low and $11.26 debut. Note: the $150,000, $75,000 and $30,000 cost curve and the RaaS "around $100,000 a year" rest on this single trade article, not on a transcript. A hosted web search returned only this article for the cost curve.

- F-48: confirmed. Source re-read: Boston Dynamics blog, 2026-12-16. Figures and quotations match. Two notes:
  - The blog says most interventions were natural-language prompts that did not need teleoperation.
  - The two-meter pause is listed among exceptions handled by "a single VLM-VLA architecture". System 0 is only said to "slow down safely when approached by people". Attributing the pause specifically to the learned whole-body controller is an inference.

- F-49: confirmed. Source re-read: Physical Intelligence, π₁ blog, 2026-12-16. Horizons (just under 7 min, 39 s, 8 s, 32 s, 20 s), quartile shares, and over 90% task progress on unseen Dexmate and FANUC robots all match. The API beta is stated. Note: the baselines are the company's own evaluation. The post says all models were evaluated on exactly the same tasks and conditions.

- F-50: corrected. Reuters says only that Physical Intelligence "raised over $1.5 billion … led by Avenir and Lux Capital at a $20.6 billion valuation, a source familiar with the matter said", on top of more than $2B previously raised. It does not say "existing investors" or "all equity". Drop both from the title and the Expected-vs-happened text. The figures are otherwise correct and come from an unnamed source, unconfirmed by the company.

- F-51: confirmed. Source re-read: Fortune, 2026-12-16; OpenAI "Meet Skydive", 2026-12-14. Quotations match: 17×/26× faster, about 2 minutes against 11 on OSWorld 2.1, no robots in OpenAI's release, the Tutor Intelligence CEO quote and 20 minutes, the Levine quote, and the Agility CTO remark. The robot demos come from developers' X posts, as reported by Fortune.

- F-52: confirmed. Source re-read: RobotToday interview, 2026-12-18. All quotations and figures match. Note: Huber is the national lead for venture coverage. "Not there right now" and "no insight yet" describe Wells Fargo's own position, not a market-wide finding that humanoids cannot be financed. The interview is edited.

- F-53: confirmed. Source re-read: DigitalToday (AI-assisted English version, 2026-12-18); 4th Journal, 2026-12-18. The Korean passages match the quoted translations. Notes:
  - The Orix programme (July 2026) targets customers of BigWave Robotics, and 3.14% is the minimum rate "at announcement".
  - KDB's link is a Nov 2021 MOU on cobot finance, not a stated funding history.

- F-54: confirmed. Source re-read: gov.cn English site, Xinhua, 2026-12-18. All figures match: 100 standards by 2028, more than 200 participants, six areas, 400 models, 40,000 units in H1, over 100,000 expected, 300 scenarios. The production figures are MIIT's own, via state media.

- F-55: confirmed. Source re-read: Atlas Copco Group press release (2026-12-14) and Statements page update (2026-12-17). All three quotations are in the sources, and the 2025 revenue (BSEK 168) and about 56,000 employees match. The 12-17 update names no production, delivery or financial impact. Hosted-search pointers to MarketScreener and TNW coverage were not opened.

- F-56: corrected. The headline "payments at stations disrupted in three countries" is unsupported. Reuters (via Euronext Live, 2026-12-17) reports four separate effects:
  - **Poland:** gas trading halted, and card payments blocked at a Warsaw station (Reuters witness). Orlen said payments at some stations "could also be affected".
  - **Czechia:** Orlen Unipetrol's wholesale fuel sale and dispatch was restricted, with "sufficient supply" at stations. No payment disruption is reported.
  - **Lithuania:** stations were "also affected", per PAP. The nature of the effect is not stated.
  - **Tauron:** the claim that its operations were not threatened came from Digital Affairs Minister Gawkowski, not from Tauron.

  The rest stands: Plock disconnected from IT but "working normally", refineries and energy plants "operating normally", "likely from the East" with no evidence offered, Russia denying such accusations in general, and about 3,500 stations (nearly 2,000 in Poland).

- F-57: confirmed. Source re-read: Osaki Electric notice PDF (2026-12-18), converted locally. Encryption confirmed 11-17; "ほぼ正常化" (almost normalised) and the final-report wording are present. The figures 86,565, 70,259 and 16,306 and the "未定" (undetermined) impact line match. 11-17 to 12-18 is 31 days. The notice also lists 11-15 as the date of the third-party intrusion, and the fact omits it. The data is Chubu Electric Power Grid's, supplied via Chubu Seiki.

- F-58: corrected. The Insurance Business Asia article ("Cyber's soft market has room to run…", Gia Snape) is dated Dec 18, 2026 on the page and in the cache copy. Its metadata says published 2026-12-17 16:00 UTC, modified 12-18. It is not dated 2026-12-16, so "two days earlier" is wrong: both articles are dated Dec 18, and the Asia one is at most a day earlier. All figures and quotes check out in both articles:
  - **Claims:** Marsh 141 against 13; Aon 630 against 421 (+50%).
  - **Rates:** Howden Re 9.7%; Gallagher Re 32%.
  - **Market and reinsurance:** Swiss Re a quarter / 40%; premiums $16.6B (+6.9%); reinsurers signalling higher rates and less cover at January 2027.
  - **Marsh Q3 index:** US flat, global -4%, 13th straight quarterly fall.
  - **Manufacturing:** the manufacturing and healthcare increase expectation is Resilience's president of insurance.
  - **Disagreement:** the two articles do disagree on near-term direction. Willis (WTW) expects competition through H1 2027.
  - **Source:** the claim counts and reinsurer comments are FT reporting relayed by the trade outlet. The FT piece was not read.

- F-59: corrected. The headline "ten AI developers" overstates. The Rhode Island Attorney General (RI AG) release names ten names that are nine corporate groups, because Alphabet is Google's parent. The complaint names 16 defendant entities: 4 OpenAI, Meta, Anthropic, Google LLC, Alphabet, 3 SpaceX, DeepSeek, 2 Alibaba, Moonshot and Z.ai. Everything else was verified in the RI AG release (2026-12-16), the full complaint PDF and TechCrunch (2026-12-16):
  - **Case and relief:** case 1:26-cv-00944, filed 12/16/26, 111 pages. Relief includes at least 10% of computing power for safety, court-approved company-funded monitors, strict liability and incident disclosure. It "seeks no financial penalties".
  - **Motion:** the preliminary-injunction motion is directed at OpenAI, Anthropic, Google, SpaceX and Meta.
  - **Quotes:** the odds "between 10% and 25%" are in complaint ¶9, and the Hugging Face passage is in ¶1.

- F-60: corrected. "The three pro-development results are bond or financing measures" is wrong. The live Ballotpedia tracker names:
  - **Harwood, ND:** voters rejected additional review requirements (a Nov-3 initiative, not a financing measure).
  - **Clarksville, AR:** two bond-authorisation referendums approved on Dec 1.

  The rest is confirmed. Mandan: Yes 3,159 (79.69%), No 805, total 3,964, vote on 12-15, 25 MW threshold, 300 MW Stark Power campus. The 1,000 construction jobs and 150 permanent are from the Ballotpedia Mandan page's cache copy (Stark Power's estimate); the live Mandan page returned 404 to my reader. Tally: "53 of 56 (95%)" on the live tracker. The 52-of-55 figure as of 12-02 matches `state_table.md`. Prairie Public (2026-12-16) carries the five counties and the Oliver County repeal. Prairie Public says "more than 25 megawatts"; Ballotpedia's title is "25+".

- F-61: confirmed. Source re-read: Data Center Watch Q3 2026 report page, and the Briefing post dated 2026-12-17. The page text ("At least 28… 16 states… approximately $162 billion… blocked or delayed amid local opposition during Q3 2026"), "25 jurisdictions across nine states", and the "Research Timeline: April 2026 - June 2026" label are all as quoted. The Cheyenne annexation (nearly 3,460 acres) and Trenton "nearly 80%" appear in the 12-17 post. The Q2 comparison (45 projects, $68B) is carried from background B-08 (Tom's Hardware citing Bloomberg, 2026-09-21), so it is secondhand. The derived ratios are right (162/68 ≈ 2.4; 28/45 ≈ 0.62).

- F-62: confirmed. Source re-read: Pew Research Center, "What We Learned About AI in 2026", 2026-12-18. All figures match:
  - **Impact over 20 years:** environment 25→52; K-12 34→51; economy 31→44; relationships 47→56; elections 51→53 (not significant). Ages 18-29, environment: 27→74.
  - **Pace and use:** 72% (Oct) up from 63% (Feb); 49% against 33%; 24% daily.
  - **Jobs and oversight:** 71% against 64%; 62% against 58%; 60% want more control and 23% are comfortable.
  - **Data centers:** views soured from January to August 2026, with no numbers on the page.
  - **Source:** it is a recap of earlier Pew surveys.

- F-63: confirmed. Source re-read: Hechinger Report, 2026-12-14. Quotations and figures match (almost 0.07 SD; 0.15 SD middle-school math; more than 350 districts; 4,243 schools; 36 states; about 2.4M students; about $4 per student; Turkey trial; suburban and wealthier adopters). The 337,826 conversations come from one of the six platforms, which the fact omits. A hosted-search summary lists the paper as "The Effects of Teacher-Facing Generative AI: National K-12 Evidence" (Campos, Chyn, Lee, Singleton), an unreviewed working paper with 0.066 SD and a median $3.80 per pupil. It was not read directly, so treat it as a pointer only.

- F-64: confirmed. Source re-read: BMC Medicine 24:736, published 2026-12-15, read in full. All statistics and quotations match. Educational-app users number 40 (5.1%) of 780. App data are Android-only. After false-discovery-rate correction, picture sequence memory and picture vocabulary held; oral reading and list sorting did not.

- F-65: confirmed. Source re-read: Fortune (2026-12-16), EdWeek (2026-12-16) and the FTC "Google Gemini" case page (2026-12-16). The FTC page text carries "record $1 billion". Fortune says "largest settlement ever" under COPPA and "expected to be filed in court Wednesday". The Phillips quote, the Dec 1 eight-state class action and the May 2025 Family Link opening all match. The FTC press release and order were not found or read.

- F-66: confirmed. Source re-read: Strada release (2026-12-17) and report page. All three quotations match, as do 3,510, Sept 17 to Oct 14, 34%+10%, 70%, 54%/49%, 42%/33% and 39%/40%. The base of 3,072 is on the report page. The report text splits the increase share by AI-use type: "more than 50 percent" for AI-assisted work and AI-automated tasks, "more than 60 percent" for AI-agent users. The release's ">60% of employers who moderately or heavily engage with AI" is the issuer's own wording; the charts did not extract. The ">60%" may not hold for all engaged employers; quote it only as Strada's headline.

- F-67: confirmed. Source re-read: arXiv:2612.29127v1, posted 17 Dec 2026, full text read. Verified: 156 doctors; 842 answers; 243/420 against 196/422, OR 1.78; 14/420 against 32/422, OR 3.38; times 121 s against 158 s, ratio 0.74, recorded for 453 answers (54%); advice 312/353; 207/312 and 12/41; UK GPs 20/25/52%; Claude Haiku 4.5 assistant; Claude Fable 5.2 helped mark answers; not registered. The doctor-given-advice split is an exploratory analysis in the paper.

- F-68: confirmed. Source re-read: NEJM AI abstract (published 2026-12-14); the full text is paywalled. Every figure in the fact is in the abstract: 28 clinicians; 578 notes; 355 forms (61.4%); 42 major errors (11.8%, CI 8.9-15.6); 88.1% and 7.1% harm grading; 45.2%, 33.3% and 14.3% origin; 51.0% minor; 67.6% good or very good. The abstract also reports 2 indeterminate harm grades. The article is typed "Case Study".

- F-69: confirmed. Source re-read: Gallup, "Doctors Far Outrank AI, Social Media for Medical Advice", 2026-12-17. All figures match, and the survey was fielded Nov 4-18. Gallup says the 2025 question format is not comparable.

- F-70: confirmed. Source re-read: arXiv:2612.29306, posted 17 Dec 2026. Abstract wording and figures match: six environments, up to 20 agents, 3,600 games, 76%, 84%, over 700,000 actions, 89M tokens. The four main models and their ≤$1.5 per million input-token selection are in §3. Claude Opus 5.5 and GPT-6.2 Astra appear only in the Appendix C case study at 10 games each. The abstract's "six LMs" is the four plus those two.

- F-71: corrected. KQED's article is dated 2026-12-17 (published 14:40 PT, updated 15:53 PT), not 2026-12-18; fix the citation date. The substance is confirmed. The Character.AI post (2026-12-17) matches on "over $32 million", the Disney $20M non-exclusive perpetual licence and the under-18 wind-down. KQED confirms Bonta and 48 other attorneys general, opt-in for private conversations and no transfer of therapist/doctor/lawyer chats. KQED says the judge authorised the sale Wednesday (12-16) and "approved the sales" Thursday (12-17). California's age-check law takes effect Jan 1.

- F-72: confirmed. Source re-read: AP via PBS NewsHour, 2026-12-18. Quotations and figures match:
  - **Retailers:** Amazon preapproval for AI toys for children under 14, with filters and parental controls shown by sellers. Walmart and Macy's removed third-party listings "late last month". eBay's sitewide ban, announced in early December, covers companion-style chatbot toys.
  - **Mattel:** no AI toys on sale or in development, 18 months after the OpenAI deal.
  - **PIRG:** the AI Panda's filters deteriorated most in sessions lasting up to 40 minutes. The Alilo Smart AI Bunny failed for the second year. PIRG retested four toys and examined four more.
  - **State bans:** California and New York have multiyear bans taking effect next year.

  The PIRG report was not read.

- F-73: confirmed. Source re-read: NYT Company press release, 2026-12-15; Copyright Dispatch, 2026-12-17. I also read the complaint itself (S.D.N.Y. 1:26-cv-11125, filed 12/17/26). It names Newsweek LLC, Newsweek Publishing LLC, Newsweek Magazine LLC and NW Media Holdings. The class exclusion for owners that "entered into a licensing agreement or ... otherwise authorized OpenAI" is on PDF page 40, and the class definition runs from page 39 to 40. The NYT release gives no terms.

- F-74: confirmed. Source re-read: NY Fed (Williams, 12-15); CNBC (Goolsbee, 12-17); CNBC (Williams, 12-18). Every quotation and figure matches: 3-3/4, 2-3/4, 2-1/4, GDP 2-3/4 to 3, inflation path 2-1/2, 2-1/4, 2029, and the 85% FedWatch probability. Goolsbee is a 2027 voter.

- F-75: confirmed. Source re-read: Federal Reserve Board, Bowman, 2026-12-16. Core PCE 3.4%, headline 3.7%, unemployment 4.0%, the SI-input quote, the off-balance-sheet and circular-financing text, the "large correction in equity valuations" line and the "financial conditions have tightened significantly" line all match. The PCE figures are her own estimate from CPI and PPI data.

- F-76: confirmed. Source re-read: Bank of England MPS and minutes, published 2026-12-17. The 5-4 vote, the CPI, services, GDP and unemployment figures, the Brent and gas falls, the peak revised to about 4% from about 5%, ¶6 and ¶30 all match. The next meeting is 4 February 2027. The 5.02% gilt yield in the "Consequence" line is not in this source and is uncited; don't use it.

- F-77: confirmed. Source re-read: ECB press release and press-conference statement, 2026-12-17; BoJ statement, 2026-12-18. The ECB rates, staff projections, 3.7% and 4.0% inflation, and both AI risk phrases match. The BoJ rate is 1.5%, complementary rate 1.75%, vote 7-2 (Asada and Sato dissenting), effective 12-21. The BoJ's "reflecting the impact of the expansion in AI-related demand" is ¶3. The ECB's AI-valuation and AI-buildout phrases are in the press-conference statement's risk section, as downside risks to growth.

- F-78: confirmed. Source re-read: BLS PPI, released 2026-12-15. Final demand -0.1%, +0.1% in October, +1.4% in September, 12-month 5.7%. Less foods, energy and trade: +0.4% in both November and October, 12-month 4.9%. Circuit assemblies and modems +31.2%, and gasoline -15.6%. BLS attributes the headline fall to a 1.4% drop in goods, with over 80% of that drop traced to gasoline. "Because gasoline fell" is a simplification.

- F-79: confirmed. Source re-read: BLS import prices, released 2026-12-17. All figures match. Note that BLS says the November advance was driven by three groups: computers, peripherals and semiconductors; telecommunications equipment; and electric apparatus and parts. "Led by computers and semiconductors" in the headline narrows that, so don't rank them.

- F-80: corrected on framing only; every figure checks.
  - **Treasury CSV and AP:** the daily closes, the +10 bp on the week, the 2-year and 30-year moves, the 4.84% tie with 11-05 (the lowest close in the 11-02 to 12-18 window), the S&P closes, the weekly +3.3% and +5.5%, and the AP quotes all match.
  - **12-14 was not an AI selloff:** AP says banks were the heaviest weights over higher-rate worries, and "several other AI-related stocks rose but pared their gains".
  - **12-15 mixed:** AP cites "AI profits, inflation and interest rates" as worries and attributes the yield fall to the wholesale-inflation (PPI) update.
  - **Correction:** drop "AI selloffs" for 12-14, and treat the 12-15 yield fall as PPI-driven. Only the 12-16 and 12-17 rebound days, with Nvidia and Micron leading, support the AI link (12-18 yields were "relatively steady").

- F-81: confirmed. Source re-read: TrendForce DRAM Market Bulletin, 2026-12-16 (public summary); Chosun Biz, 2026-12-18. Both TrendForce quotes match. Chosun carries Citi's cuts: 1Q27 3% from 5%, 2Q27 -3% from +1%, 3Q27 3% from 7%, 4Q27 7% from 11%. The spot price is $1,365, down 12.78% and about 38% below nearly $2,200. The Chosun text says "as of the 7th", and 12-07 is inferred from that. The Citi figures are secondhand through Chosun. Change type "deceleration" is kept: it is a forecast shift, as the colon clause says.

- F-82: confirmed. Source re-read: Micron 8-K Ex. 99.1, 2026-12-17. Revenue $63,613M against $54,229M and $13,643M. The +17.3% and +366% arithmetic is right. Non-GAAP gross margin is 87.0% (GAAP 86.7%). Guidance is $68.0B ± $1.5B at about 87%. Operating cash flow $48.25B, net capex $11.73B, adjusted FCF $36.52B, cash $119.15B, buyback +$36.00B.

- F-83: confirmed. Source re-read: PJM Answer, Docket EL27-21-000, dated 2026-12-17. The 8,167 MW and 7,767 MW, the 11,479 MW, the 12-09 to 12-15 auction window, the $337.83 and $181.91 collar, the "five to ten billion dollars", the 24,000 MW versus 2032 point and the cancelled 11-24 LAS meeting are all in the filing. The "results due 2026-12-22" date is not in this filing; it comes only from the state files.

- F-84: confirmed. Source re-read: Federal Register 91 FR 82664, 2026-12-15. Effective date, 2027-02-16 comment deadline, four new ECCNs (3A004, 3D007, 3D008, 3E005) plus four revised, the Regional Stability reason for control and case-by-case review all match. The in-transit date of 2027-01-14 is in the rule's Savings Clause, so it is no longer secondary. "Worldwide" has an exception: License Exception STA stays available for Country Group A:5 destinations, plus GOV.

- F-85: confirmed. Source re-read: TechPolicy.Press transcript, 2026-12-17. The hearing was "Oversight of US Export Controls" before Senate Banking, with an AP photo and Lutnick declining to discuss classified matters "in this setting". All three quotes match, and the "few weeks ago" remark is Scott's. The no-sale-list claim is Lutnick's account that Nvidia's know-your-customer process listed Megaspeed in June 2025, and Warren and Bessent's account is contested. The transcript is machine-produced, with an editor's review.

- F-86: confirmed. Source re-read: Oracle Q2 FY27 release, 2026-12-14; Q1 FY27 8-K Ex. 99.1, 2026-09-10 (RPO $664B). All release figures match. The 10-Q (filed 12-15) explains the RPO fall, which the fact says is not mentioned. It says Oracle "reduced remaining performance obligations associated with certain contracts that we have canceled or under which we do not expect to provide further services as a result of this new rule", and that a 90-day grace period applies. The reduction is not quantified. The statement that the release does not mention the fall is still true.

- F-87: confirmed. Source re-read: Oracle 10-Q, dated 2026-12-15. Refundable prepayments are $6.5B current and $6.8B non-current (13.3 derived), and $11.9B net prepayments were received in H1. The five note tranches match, and the Supplier Credit Agreement text (5.50% fixed, undrawn) matches. The inference is marked "inferred" and rests only on the filing. The same 10-Q's RPO reduction due to the rule (see F-86) is a second disclosed effect of the rule.

- F-88: confirmed. Source re-read: Broadcom 10-K, signed 2026-12-16; Oracle 10-Q Note 4 and MD&A. Caps $43B and $29B, 72.5% and 85%, maxima $40B in Q2 FY28 and $28B by Q3 FY27, $1.5B loan facility, $5.5B swap guarantees, $42B lessee convertibles, and the $15.7B loan with tranches from 10-30-2026 to 3-29-2029 and 5-year maturities all match. The $1.5B June-arrangement liability and top-five ~50% (about 40% in FY25) also match. Oracle's side is $15.7B at 5.50% fixed, tranches to 3-29-2029, 5-year tenor, none drawn. The inference is marked "inferred". Its second half leans on the F-95 Semafor figure (a different fact).

- F-89: confirmed. Source re-read: Micron prepared remarks PDF and 8-K Ex. 99.1, 2026-12-17; Benzinga transcript (read through a different reader, since it blocked curl). The quotes match, including the Q&A line listing "export controls, data center financing, as well as data center regulations and the consumer markets". DRAM $46.5B, 73%, NAND $16.6B, deposits $13.7B, $41B commitments, DRAM prices +~10% and NAND low-20s all match. The single-digit TAM impact covers all those factors combined, not financing alone.

- F-90: confirmed. Source re-read: TeraWulf 8-K Ex. 99.1, 2026-12-16. The $5.25B, 10.250% due 2031 at 97.500, the 8.5625% and 1.6875% split, the Kentucky campus and 20-year Anthropic lease, the expected 2026-12-28 close and the completion guarantees match. The derived 16.5% share and the $88.6M and $449.5M annual figures are arithmetically right. The inference is marked "inferred".

- F-91: confirmed. Source re-read: CoreWeave 8-K (dated 2026-12-11, signed 2026-12-14) and Exhibit 99.1 release, 2026-12-14. Every figure and rating matches. The release gives "A- / Baa1 / A (low)", 7.4%, and 7.9% against 12.2% (its footnote dates the 12.2% to 2024-12-31). The 8-K gives $4.347B, SOFR+3.00%, a 0.00% floor, the 1.15x DSCR, and the "bad acts" guarantee. It also gives draws to 2027-09-30, maturity 2032-12-11, and default events tied to material contracts. The customer is not named ("investment-grade customer"). Note: the 7.4% is "based on current 1-month SOFR; includes impact of OID". The Inference compares it with the 15.73% from F-93, which is a 12-18 secondary TRACE yield to worst, so the two are not like-for-like.

- F-92: confirmed. Source re-read: U.S. Treasury par-yield CSV through 2026-12-18; FRED ICE BofA series, 2026-12-18. The 10-year is 4.88 (12-11), 4.86, 4.84, 4.90, 4.99 (12-17) and 4.98. The 2-year is 4.74→4.81 and the 30-year 5.26→5.37. FRED on 12-17 shows HY 3.71, IG 0.99, single-B 4.16 and CCC 13.54. Note: HY was 3.89 on 12-16 and 3.80 on 12-11, so 3.71 is an 18 bp one-day drop. The "AI names rallied 12-17" claim rests on Glitch in the Credit (CoreWeave +9.44%, Nebius +9.57%); I did not check it against a market source.

- F-93: corrected. Oracle shares rose "nearly 10% to $108.32 on Tuesday", which is 12-15, not 12-16, per Benzinga, 2026-12-16. Benzinga gives 374 bp without a date and puts 9.38% and 93.47 as of the 12-16 article. The 30-year Treasury is higher since then: 5.38 on 12-17 and 5.37 on 12-18. Everything else holds: CoreWeave CDS −105 bp to 1,180 (Moneycontrol/Bloomberg via The Inference, 12-18; Outlier 12-18 gives 1,179.8 and a prior 1,285), Oracle 360, Nvidia 130, Oracle 2046 at 99.840→93.47 and 8.67%→9.38%, S&P BBB-, Moody's Baa2 negative. Note: the CoreWeave 15.73% yield to worst and 80.35 price are 12-18 TRACE prints per Outlier. The prior-day CDS was 1,285; "about 1,294" is The Inference's earlier-in-week figure. The Bloomberg and Moneycontrol originals are unread, so the CDS levels remain secondhand.

- F-94: confirmed. Source re-read: CREFC weekly, 2026-12-14 (week ended 12-11). The page was read in full; the PDF snapshot was not opened. All figures match: $22.4B and −16.5% year to date, ABS −2.4%, CMBS −36.3%, Q4 to date $2.7B against $7.7B, T+271 (4 deals) against T+195 (8 deals), and BANK A-5 at T+80. The pipeline items and the US Signal and Compass notes also match. Note: the source says "no ... pricing was confirmed", not "none priced". Compass's deferral and US Signal's private placement come from Asset-Backed Alert's 12-04 report, via CREFC.

- F-95: confirmed. Source re-read: Semafor, 2026-12-17; The Next Web (citing Bloomberg), 2026-12-16; Beinsure, 2026-12-18; Bloomberg's open summary, 2026-12-16 (the body is paywalled). Supported: about $17B, Apollo, Blackstone and Goldman, early talks, and the first deal from the $500B framework. The 25% Nvidia backstop is one anonymous source in Semafor. Also supported: Broadcom backing about 85% of the $35B TPU deal, $155.07 against $137.50, +86.8% on the $83 offer, Goldman's $125B, and the $895.4B commitments. Note: the Inference line goes beyond the fact's own figures, as it leans on F-93's CDS and the S&P CreditWatch. It also sets Nvidia's 25% (support for the chips' future value) beside Broadcom's 85% (backing of lease debt), which are different structures.

- F-96: confirmed. Source re-read: Ornn Data pages, settled 2026-12-18; Silicon Data H100, H200, B200 and A100 pages, updated 2026-12-18. Ornn: H100 $2.52 (−10.0% over 7 days, −14.0% over 30), H200 $4.94 (−30.5%), B200 $8.13 (−11.7%), B300 $10.21, A100 $0.91. Silicon Data: H100 3.19, H200 3.72, B200 7.54, A100 1.76. The 12-11 and 11-19 values the fact cites match the pages. Note: Silicon Data's page labels its change "(7D)", but the figure shown (+2.6% for H100) is the 30-day change against 11-19. Its H100 FAQ text still says $2.53. These are two vendor indexes with different methods.

- F-97: confirmed. Source re-read: AltsWire, 2026-12-16 and 12-17 (HLEND and LODAS articles); Glitch in the Credit, reading for 2026-12-18. HLEND, BCRED, ADS and LODAS figures all match the articles. Note: the 2.5–10% figures are permitted order ranges and no clearing price had been published. The ADS Q4 result was still pending. The 14.6% BDC discount is undated on the page; it is the 12-17 reading, going by the "from 15.7% on Dec. 16" comparison. LODAS's earlier Harrison Street interval-fund auctions cleared at 10% and 15% below NAV, but those funds are real-asset and real-estate funds, not private credit.

- F-98: corrected, on one sentence only. The Inference line says "Management does not say that AI assistants are the cause of the traffic change". The call says individuals "are increasingly discovering and engaging with brands through different AI-driven channels" (CFO, and the CEO on LLMs and personal agents). The CFO says traffic to adobe.com stayed strong but its sources shifted toward social and mobile, which convert more slowly. Adobe does not quantify an AI-assistant share. Every figure matches the 8-K exhibit 99.1 and the Benzinga transcript, 2026-12-09: $6.87B, $26.64B, ARR $28.1B at +9.5% against 10.2%, AI-first over $450M, RPO $23.36B +4%, enterprise cRPO +13%. Note: the same call guides FY27 ending-ARR growth of about 3% and AI-first revenue above $850M.

- F-99: confirmed. Source re-read: BofA Online Banking Service Agreement preview PDF (effective 2027-01-25); ALMFES newsletter, 2026-12-13. Section 1.C quotes, the aggregator and screen-scraping definition, the Erica exclusion, the customer-liability sentence and the registration language all match. Note: the 12-10 posting date comes only from the newsletter, and the PDF shows no posting date. It falls before the window, though the fact's title does not say so.

- F-100: confirmed. Source re-read: Robinhood engineering blog, 2026-12-03. All three quotes are verbatim, and the figures are 200,000 users, 30M tool calls a day through November, and over $1B notional. Note: tool calls include reads such as quotes and positions, so 30M is not an order count. Agents also have read access to the user's other accounts.

- F-101: corrected, on the headline wording. BIS Bulletin 143 (2026-12-16) says AI debt is "widely dispersed": banks and private credit funds about 30%, insurers 18%, investment funds 16%, and more than a sixth untraceable. "Held mostly by banks, private-credit funds and insurers" overstates that, since those three sum to about 48%. All other figures match the Bulletin. Note: the 140–170 bp premium is an average over 15 Sep–13 Nov 2026 against a curve fitted to AA- or better hyperscaler bonds, not a December reading.

- F-102: confirmed. Source re-read: Staffing Industry Analysts (Bloomberg), 2026-12-18; the Adversarial Hiring paper PDF, 2026-12-07; the Substack post, 2026-12-08. The paper's abstract says "one-fifth". Table 3 gives 20.3% for the relative decline and 7.8% for entry-level, and the text gives 4.7%, 4.9%, 17.5% and "at least 12%". The Revelio 18.2M footnote and the 72%→59% figure are there. The Substack says the broader hiring-slowdown result is "more tentative". The Greenhouse, AMS and Google items are SIA-reported and not read at source, as the fact says.

- F-103: confirmed. Source re-read: SIA, 2026-12-16. The suit is Marshall v. Talview, N.D. Cal. 3:2026cv14198, filed 11-19, seeking class status, with the Best Buy applicant, the client list and both quotes as stated. The complaint was not read.

- F-104: confirmed. Source re-read: Google Research blog, 2026-12-18; arXiv 2612.25603v2, 2026-12-17. 14.7%→5.3% over 150 rollouts, 98%, 76%, +11.7 and +7.5, the novice and skeptical-expert splits, the Gemini 3.5 Flash orchestrator, Civil Comments under 0.2%, "post-hoc rationalization" and the blog disclaimer all match. The paper credits the Auditor alone and the blog credits the gates plus the Auditor, as the fact says. Note: the paper floors each run's gain at zero by keeping the baseline when tuning does not help, so the +11.7 and +7.5 averages include those zero floors.

- F-105: corrected. In "Expected vs. happened", Fable 5.2 (+6%, +299%) against Sonnet 5.5 (+6%, −6%) is about 4.2 times the cost relative to average (3.99 / 0.94), not "about 3.2 times". Every benchmark figure matches the live page (a browser render of legora.com/bar/dec26, 2026-12-18): the quality and cost pairs, short −3 to +3, long −16 to +12, Gemini 3.8 Flash grounding +35% (quality −4%, cost −61%), and median time −46% and +38%.

- F-106: corrected. The 12-15 changelog prices a whole review, not a pass: "On average, a review uses an estimated $0.25 ... Lite, $1.50 ... Balanced, and $10 ... Max". Max runs several independent passes inside that one review, so "per pass" is wrong; the headline and Fact should say "per review". The other items match: Adaptive and Max are GA, 30% off automatic Adaptive reviews dispatched 12-15 to 12-31 (23:59 PT), and the default effort changes to Adaptive on 2027-01-14. The 11-25 notice gives 2026-12-30 for organization billing. Note: the 12-30 default applies only to Copilot Business and Enterprise organizations that have not set a billing choice. Accounts without AI-credits paid usage, or with a billing lock, default to Member instead. The 12-15 changelog also says saved preview settings now apply even in organizations that had preview features off, so reviews there may use more credits.

- F-107: confirmed. Source re-read: OpenAI Codex changelog entry of 2026-12-02. The quotes and the Sol and Terra mappings match. Note: the removal is "for most users", and threads stay usable until the automatic switch on 12-23.

- F-108: confirmed. Source re-read: arXiv 2611.21885v3 (2026-12-02), abstract page for the submission dates, and the paper text read through Section 3 and the appendix summaries. The 6.6 points on 490 held-out problems, eight sessions, p<10⁻⁵ for sessions 8 and 2, over 80% repair (83% on six image benchmarks), the 2B/4B/9B failures and the "necessary step" quote all match. First posted 2026-11-16. Note: 6.6 is the best of eight sessions (session 8's edit). Session 2's edit gives +4.0, and the first-protocol edit gives 57.2%→58.3% (+1.1). Write "up to 6.6 points".

- F-109: confirmed. Source re-read: Holland & Knight alert, 2026-12-18. All quotes, the 50 / 22 / ~35 figures, the Colorado, Illinois and California dates and the FSMB 12-08 draft check out. The Georgia and Utah 2027-01-01 dates are carried from H&K's May alert, not re-verified. A law-firm summary, not the statutes.

- F-110: confirmed. Source re-read: Holland & Knight SALT alert, 2026-12-17; Virginia Tax summary 26-82, 2026-07-06; Texas Register 2026-11-20 (live).
  - H&K supports the California and Colorado 2027-01-01 dates, Virginia's 1.1 cents per kWh over 2026-07-01 to 2028-06-30, and the Texas Rule 3.330 adoption on 12-04. It also supports the Rule 3.308 comment close on 12-20 and Eckhardt taking office in January.
  - Virginia Tax confirms $0.011/kWh. The Texas Register confirms "earliest possible adoption" of 2026-12-20.
  - Notes: Colorado's tax excludes custom and negotiated-license software. Virginia's $600M cap is on general-fund deposits, and the excess goes to a special fund and is refunded to operators. The California, Colorado and 3.330 items rest on H&K alone.

- F-111: confirmed. Source re-read: ABB Robotics press release; page metadata dates it 2026-12-15. All quotes match. The release says nothing about who holds final authority over actuation.

- F-112: confirmed. Source re-read: Siemens Digital Industries Software blog, 2026-12-15. Both quotes match. The author is a product marketer, the booth walkthrough is narrated by a reseller partner, and no learned component is named. Routine marketing, as flagged.

- F-113: confirmed. Source re-read: Boston Dynamics press release, 2026-12-15. All quotes match. The release's subhead says broader deployment is anticipated "in 2027", which the fact's "later in the year" leaves out. No financial figures.

- F-114: confirmed. Source re-read: Simbe via PR Newswire, 2026-12-15. 99.78%, 98%, "more than 90%" and seven stores in 2026 match. So do over 3,000 sites, about 100 banners, 1.8M miles, UL 3300 and fourteen locations. Company-reported and unaudited.

- F-115: confirmed. Source re-read: Automation.com (ISA), 2026-12-10; Universal Robots blog, 2026-08-28.
  - The article quotes, "four" cobots, "proof of concept" and 75% all match.
  - The UR blog confirms the bounds, interlocks and emergency-stop quote, that the safety architecture "stays fully in charge underneath", and that MHS is "not yet generally available".
  - The author is a director of product and industry marketing, so these are vendor claims. Trade source type is right.

- F-116: confirmed. Source re-read: Automation.com (ISA), 2026-12-10; IFR World Robotics 2026 Industrial Robots executive summary (PDF).
  - IFR confirms electronics 142,235 (+10%), automotive 138,429 (+10%), "around 3,800 units shy", total 603,307 (+11%), and the electronics lead since 2024. The humanoid quote is also in the PDF.
  - The mobile-cobot 7% to nearly 19% forecast is in the article only. The Interact Analysis press release page, its PDF and its chart image carry no mobile-cobot data. Treat that figure as secondhand and attribute it "per the article".
  - The PDF carries no publication date, so the 2026-09-24 date is unverified. It is context only.

- F-117: confirmed. Source re-read: PitchBook Q4 US Private Credit Wrap, 2026-12-18, via the Yahoo Finance syndicated copy plus search-tool quotes. PitchBook itself was Cloudflare-blocked for me (curl, `read` and headless browser).
  - $226B/774 against $264B/827, the widest spread gap since 2023, and the BDC lows match. So do $4.5B against $6.0B, three of twelve, the 10.42% / 10.12% / 10.53% yields, and BCRED's 9% against 5%.
  - The derived −14.4% and −6.4% are right. The inference is marked "inferred" and rests on the fact's own figures.

- F-118: confirmed. Source re-read: PitchBook Q4 US CLO Wrap (Glen Fest), 2026-12-18, via the live Yahoo syndicated copy. All figures and quotes match, including S+123, +27 bp, about 36 bp wider, and BofA's 13% / 6%. The 65% short-maturity, 14% and 27%/16% software figures, 4.5% defaults, issuance and JPMorgan returns also match. Note: "about 36 bp wider than a year ago" is stated by the article, not derived.

- F-119: confirmed. Source re-read: PitchBook Q4 US Leveraged Loan Wrap, 2026-12-18, via search-tool quotes of the live page plus the cached copy.
  - All figures match: nearly $300B, $126B (43%), 58%/$172B, the $344B year-end 2025 wall, S+328 / S+342 / S+380, $81.2B and $741B.
  - Also matching: the 13–15% wider spreads, 17% B-minus M&A and software at 10.2% against 35%. The "SaaSpocalypse reckoning" title is in the weekly-wrap contents.
  - Note: the wall is market-wide. The article ties software's falling LBO share to PE rotating into "HALO" sectors, not to the wall.

- F-120: confirmed. Source re-read: PitchBook (Mairin Burns), 2026-12-18, via the live Yahoo copy. Coupon 10.25%, OID 97.50, yield about 10.92%, the 97.625/98.375 break and the 99.5 context all match. So do the ~8.6% presentation cost, 1.6875 / 8.5625%, the 50% sweep, October 2027 to April 2028, 482 MW, and Applied Digital at 98.
  - The $19B 20-year lease is corroborated by TeraWulf's own release of 2026-11-04. So it is not PitchBook-only.
  - The fact says "traded up once Anthropic..."; the article also credits a rally in AI-related bonds that day.
  - The inference is marked "inferred" but is loose in two places. (a) The 8.6% presentation cost is for BB-/Ba3/BB paper, not "investment-grade-like". (b) The subsidy covers coupon only: 10.92% minus 1.6875 is about 9.2%, so "brings the effective cost to the presented level" holds only for coupon cost (8.5625%, PitchBook's wording), not all-in yield.

- F-121: corrected. The 13% is growth-oriented capital-spending use of proceeds, "prominently for AI infrastructure", not data-center use of proceeds alone. Source re-read: PitchBook Q4 US HY Wrap (John Atkins), 2026-12-18, via search-tool quotes of the live page plus the cache.
  - Still stands: a record, from under 3% in 2025, with $45B+ marketed against $7.3B.
  - Other figures match: CoreWeave below 79 (16.25%), Digital Drive below 87 (12.625%), Q4 under $50B with 57 tranches, refinancing 31%, $537B / $311B, triple-C 2%.
  - The article does not date the CoreWeave print on its own. 12-14 is inferred from context.
  - "Google will provide credit support" matches the PitchBook parenthetical. The fact calls this single-source, but TeraWulf's own release of 2026-11-04 announces Google credit support agreements for the debt behind the ~$19B Anthropic leases. DCD reported the same.

- F-122: corrected. The aggregate capital-requirement reduction for smaller banks is 7.9%, not 7.8%, per the Federal Reserve fact sheet (Table 1), 2026-12-10.
  - The table reads: largest, most internationally active banks −4.1% (Basel III +0.4, GSIB surcharge −3.9, stress tests −0.6); other large banks −5.2%; smaller banks −7.9%. The figures are changes in aggregate CET1 requirements for bank holding companies.
  - BPInsights, 2026-12-12, gives 4.1 / 5.2 / 7.8. Only the third figure differs.
  - The 4–3 vote is confirmed: Barr "I dissent", Jefferson "vote against the final rules", Cook "cannot support", all 2026-12-10. The press release itself gives no vote.
  - The 2028-01-01 effective date, the GSIB surcharge rule and the $100B unrealized-gains requirement match the press release.

- F-123: confirmed. Source re-read: FDIC press release, 2026-12-10, live. The tokenized-deposit and no-pass-through wording, the 2027-01-18 effective date and the subsidiary framework all match. The BPI/TCH/CBA joint statement matches BPInsights.

- F-124: confirmed. Source re-read: BPI principles, 2026-12-08; BPInsights, 2026-12-12. Principles 1 and 7 quotes match, and the "AI providers" definition includes model and tool developers. Paridon's "ledger of truth" is in BPInsights item 4 (Consumer Federation of America panel). Principle 7 still says consumer transactions using an agent "are generally authorized by the consumer". The "bank terms put it on customers" contrast comes from the model, not this source.

- F-125: confirmed. Source re-read: Waters/Pettersen letter to FSOC (PDF), 2026-12-08, full text. Both quotes match, as do the 11 numbered questions and the 2026-12-22 response date. Waters' 153–107 caucus win over Casten is in BPInsights.

- F-126: confirmed. Source re-read: UK Government Cyber Unit PQC strategic approach, published 2026-12-09. The milestone table matches all seven dates, and quarterly reporting starts April 2027. Note: the page words 2031 as "should" (NCSC advice), the April 2027 plan as "must", and completion by 2035 as "must".

- F-127: confirmed. Source re-read: D-Wave press release as reproduced by The Quantum Insider, 2026-12-16. Price ($15M), 17 qubits, gate calibration, benchmarking and the 2032 target (100 logical qubits, more than 1 million operations) all match. The release never says the machine QuantumCT bought is the 17-qubit unit. It says only "initial gate-model quantum computer" and "initial 17-qubit system", so the $0.88M-per-qubit figure assumes they are the same. The price also includes annealing access, deployment and maintenance. D-Wave's own page was not re-checked, so it is still a single source.

- F-128: confirmed. Source re-read: The Quantum Insider, both press releases, 2026-12-16. QphoX €25M ($29M "at the time funding closed"), Wind Capital and Santander Climate Fund co-leads, and IBM and AFRL (via Rigetti) all match. Optical control reaches "multi-channel applications in early 2027". MemStera: €2.5M pre-seed led by Positron Ventures, pilot late 2027, and ">1,000 times faster than HBM" from lab testing, which is a company claim. Akhetonics has ordered a pilot.

- F-129: confirmed. Source re-read: Kraken (Payward) blog, 2026-12-04, in full. BPInsights 2026-12-12 also read in full. Conditional OCC approval, the $43B and 7.1M Q3 figures, and "remaining requirements, timing to be confirmed" all match. BPInsights supplies the May application. On BPI's June letter, BPInsights says it "expressed strong concern", not that it opposed. The briefing should use that wording.

- F-130: confirmed. Source re-read: the FCA/BoE Tokenisation Roadmap PDF, para 2.3 and the timeline pages, plus Regulation Tomorrow (Norton Rose Fulbright), 2026-12-07. "Three connected objectives … 18 key initiatives" is verbatim. The timeline shows mid-2028 for near-final settlement-regime publication, and a 2028 launch of the central-bank-money synchronisation service. BPInsights confirms Bailey's speech "on Monday" (12-07).

- F-131: confirmed. Source re-read: Federal Reserve FOMC statement and projections Table 1, 2026-12-09. The vote is 12-0, the range is 4 to 4¼, and "Productivity growth is strong, and capital investment is robust" and "Inflation remains elevated" are verbatim. Every median and September comparator in the fact matches. 4.6 − 4.1 = 0.5 is correct. Neither page mentions AI.

- F-132: confirmed. Source re-read: BPI paper, 2026-12-15, in full. The Introduction sentence is verbatim and the paper says it draws on a member survey. "Members expressed preferences for zero data retention … evidence of deletion" is verbatim. Incident-notification and model-change notice are covered by sections 10 and the model-change items, though not as a single "members prefer" line. There are no survey counts.

- F-133: confirmed. Source re-read: Nvidia Form 10-Q (quarter ended 2026-10-25, signed 2026-12-09). The remote-access rule (effective 2026-11-19), the five-country BIS licence, the "restrict covered sales and deployments" and "restrict or discontinue" wording, Data Center revenue ($107.6B, +110% year on year, +21% sequentially), Hopper China $2.4B, and Hugging Face $11.9B all match. The DeepSeek, Qwen and Kimi risk-factor sentence is verbatim.

- F-134: confirmed. Source re-read: CNBC, 2026-12-18, in full. Reporting violations, vetting downstream customers with records on request, two anonymous sources on delays, Nvidia declining comment, the 11-19 rule and the 11-30 programme all match. The reseller sentence is ambiguous: "the estimate for procuring a small cluster of racks has gone from eight to 12 months." It could mean a rise from 8 to 12 months or a range of 8 to 12. Do not state a before-and-after.

- F-135: confirmed. Source re-read: TNW, 2026-12-18, relaying Bloomberg; Bloomberg itself was not read. The 90-day lease end, the $6.3B loan against $6.6B in October, the Citi/JPMorgan chip-curbs clause, Zenlayer not being on a US blacklist, and "precaution … remote access rule" from anonymous sources all match. The inference line is correctly marked inferred.

- F-136: confirmed. Source re-read: IFR 2664, Gore and Kilby, published 2026-12-18 per page metadata. The 10.25% coupon, $5.25B at 97.50 and yield above 10.9% all match. So do $131M a year, the BBB+/Baa1 two-agency three-month trigger, 401 MW and $19B over 20 years, $795M equity, and TeraWulf's earlier $3.2B at 7.75%. Anthropic pays interest above 8.56%. LSEG shows data-center bonds underwater by up to 20 points. The "higher risk" investor remark is verbatim. "Only 80bp more expensive" is IFR's paraphrase of Prager, not a direct quote. The Google guarantee terms rest on IFR alone.

- F-137: confirmed. Source re-read: KBRA release via Business Wire/FinancialContent, 2026-12-08. The Chip and Compute, Corporate Credit and Interconnected Credit Risks sentences are verbatim, and so are the $550B, $650B and $700B forecasts. KBRA says its rated financing is "expected to reach approximately $245 billion in 2026" and $309B cumulative, so $245B is an expectation, not an outturn. The KBRA report itself was not read.

- F-138: confirmed. Source re-read: ECB/Eurosystem staff projections, December 2026. The non-energy inflation sentence is verbatim. The wholesale-electricity sentence, the "key driver" import sentence, and the foreign-demand figures (4.0, 4.5, 3.4, 3.4; +0.4 and +0.5) all match. The page says AI adoption is "rather slow" with a "small positive impact" on productivity. HICP averages 3.1% in 2027 with a 3.9% peak in Q1 2027. Data-center electricity demand "could potentially have doubled" by 2030. The page has no explicit publication line; the 17 December press-conference link is the only date marker.

- F-139: confirmed. Source re-read: FINRA 2027 Oversight Report AI section and the news release (dated 2026-12-07). "Maintaining Detailed Activity Records" and "limited auditability" are verbatim. The "assessing whether further rulemaking or guidance is required" sentence is verbatim. The 25% GenAI-use figure, double a year earlier, matches. The other four agent practices are as listed.

- F-140: confirmed. Source re-read: Coinbase blog, 2026-12-10, in full. The 100% BTC by 2027-01-19 (stated as "expect", migration "on or about"), 85% by end of February, goal of 100% by end-2027, and the 12-04 and 12-16 BTC rotations all match. The 12-14 and 01-06 asset groups, the 2027-02-28 completion target and over 99% in cold storage also match. The post names the Dec 2 NSA, CISA and White House news and "the latest AI findings". "Resistant" here means a hashed single-use-address mitigation, not full post-quantum cryptography. The post says the 100% goal depends on Prime and institutional client opt-outs and protocol readiness. It lists Polygon, where the fact says POL.

- F-141: confirmed. Source re-read: Binance blog, 2026-12-17, in full (read through a browser tab, because plain fetch returned nothing). The 2027-01-31 date, ML-KEM and ML-DSA, about 80% done at 12-17, end-March single-use cold wallets, at least $10M, 57 projects, and "Nothing in this blog should be construed as binding on Binance" all match. Binance itself labels the cold-wallet move "a mitigation, not a substitute" for post-quantum signatures, and says transaction-time risk remains.

- F-142: confirmed. Source re-read: CryptoTimes, 2026-12-18, relaying Reuters. Reuters itself returned 401, and only secondary reports corroborate it: a hosted search summary returned KuCoin, Benzinga and others, none opened. The 2027-07-01 start for parts of systems, no full migration by then, two sources, and encouragement of similar dates at other banks all match. The Barnum quotes are accurate, and the BofA "2030 or later" line is in the article.

- F-143: confirmed. Source re-read: TNW, 2026-12-18, relaying Bloomberg and Reuters. Microsoft end-2027 against 2029 (June move from 2033), the Russinovich quote, AWS "by the end of March" (year not stated) and joining the Post-Quantum Cryptography Alliance all match. A hosted search summary also reported CyberScoop, ABC and RNZ carrying the end-2027 move and Russinovich's "no known flaw" remark. I did not open those pages or Microsoft's blog.

- F-144: confirmed. Source re-read: Corvex 8-K (Items 1.01 and 2.03), signed 2026-12-17, in full; exhibit 10.1 not read. The 2026-12-11 agreement, $38,250,000 at 15.0%, three-year mortgage-style amortization, escrow funding on 12-14 and the 1.2x debt service coverage covenant match. The customer-contract default trigger is verbatim, and so is the Corvex Legacy Holdings limited guaranty. The ticker is MOVE on Nasdaq. The inference is marked inferred.


## Fact corrections

### F-13
- Fact: On 2026-12-15 Amplifying published "Coding Agents in 2026", a 110-slide compilation. Among its reported figures are Artificial Analysis's December 3 readings of one model across 14 harnesses, and measures of review and spend per developer.

### F-19
- Heading: [Quantum] First independent audit: the formal proof does not certify either constant (Khandaker, December 18)
- Fact: A Hexagon preprint posted December 18 (evidence cutoff December 17) (Md Al-Amin Khandaker, written with Gemini, DeepSeek and Codex) audits Zhang's Lean 4 archive against both papers. It finds the archive certifies neither explicit constant. Its cost model gives an exponent for one numerical call and sets no lower bound on total bit operations.
- Source: Khandaker, "Formal verification and cost estimates for two proposed L[1/2] ECDLP algorithms", Hexagon 2612.03686v1, 2026-12-18, https://hexagonmath.org/2612.03686v1; Akshima et al., ePrint 2026/3187, https://eprint.iacr.org/2026/3187

### F-21
- Figures: P-521 public keys 66 bytes, signatures 131 bytes. SHRINCS public key 48 bytes, stateless signature 5,777 bytes, stateful 548 to 4,615 bytes, against 7,856 bytes for SLH-DSA-SHA2-128s. The thread shows 100 posts and 343 likes in its topic totals; the opening post itself shows no likes.
- Read: passages only; fetched 2026-12-19 10:23 UTC; cache delvingbitcoin.org-waystone-bitcoin-cryptography-upgrade-proposal-2026-12-17.md. The opening post was read; most of the 100-post thread was not. It is a proposal, not a consensus change.

### F-22
- Figures: "no regret" actions and supplier-question guidance "early in the new year"; PKI and IPsec guidance updated in February 2027 (TLS guidance is only reviewed); milestones by 2028, 2031, 2035.

### F-29
- Heading: [Quantum] Ethereum's post-quantum plan: H1 2027 target, validator key cutover at "Izar", public Q&A on December 22 (page updated December 18)
- Fact: The Ethereum Foundation's post-quantum team page, last updated December 18, 2026, lists a target of H1 2027, which it attributes to Ethlabs ("the date Ethlabs gave on 8 December"), and the sequence. It also gives open decisions. PQ Gasper (waits for leanVM to be frozen, verified and audited, end July 2027) or PQ Orbit (ships first, targeting Izar in April 2027) is undecided. A public Q&A is set for the All Core Devs Consensus call on December 22; a formal decision follows only if there is rough consensus, and otherwise at the first such call of 2027. On the Gasper path Izar and full post-quantum arrive in August 2027, outside H1 2027; only the Orbit path puts Izar in April 2027.

### F-34
- Heading: [Enterprise] Causal Security: DeepSeek V4.1 Flash 1214 found 29 validated issues for $4.94 versus 62 for $297.08 from Kimi K3.1 Pro, the highest-credited and most expensive model tested
- Fact: On 2026-12-17 Causal Security published single-pass tests of six models in its autonomous security system on three open-source applications (72 published advisories). DeepSeek V4.1 Flash 1214, priced at half its predecessor from 2026-12-14, found 29 validated issues for $4.94. Kimi K3.1 Pro found 62 for $297.08. The page gives no model sizes and does not call any model Chinese or open-weight (those labels come from F-15 and F-16). It says 1214 was cheap because the provider halved the price, "we do not read $4.94 as a sign of a more efficient model", and that the 29-against-25 lead over 1017 is narrow and reverses under one stricter scoring treatment.
- Consequence: Flaw-discovery cost per validated finding is now cents to single dollars on this test, so triage and fix capacity is likely the binding cost; a provider price cut, not model efficiency, drove the lowest cost here, so a cost comparison across models needs repeating when prices move.

### F-41
- Fact: On 2026-12-17 Mistral previewed Mistral 5 Flash (422B parameters, 24B active) and Mistral 5 Nano (95B, 7B active) under a modified-MIT license. Pre-trained jointly by Mistral and Nvidia teams, Mistral says Flash outperforms "every US-built open-weight model". Artificial Analysis's index v5.1 (2026-12-18) ranks Flash third among open-weight models.
- Expected vs. happened: W-03 expects US firms to depend on Chinese open weights. The Western rival is a preview, third on AA's open-weight list and behind the two leading Chinese models, though cheaper to run.

### F-42
- Heading: [Enterprise] Defense One: a US coding product was built on Kimi K2.5 unnoticed, Defense One says about 70% of US open-weight models are modifications of Chinese ones (its cited survey measures something else), and a Senate defense-bill clause would extend the ban
- Fact: On 2026-12-17 Defense One reported that Cursor's Composer 2 coding model used Moonshot AI's Kimi K2.5 as its base, a fact that "became public only after an independent developer identified the underlying model". The same article says, citing one survey, that about 70% of US open-weight models are modifications of Chinese ones. The cited survey (The ATOM Report, arXiv 2604.07190) does not measure that: it reports China's share of new Hugging Face model derivatives at 70% in February 2026 and a 72.7% share of OpenRouter open-model tokens in January 2026, so the 70% is Defense One's gloss. Section 1651 of the Senate 2027 defense bill would extend the existing DeepSeek ban for defense contractors to Moonshot AI, Alibaba and Zhipu.
- Figures:
  - Share of US open-weight models that are modifications of Chinese models: "about 70 percent" (Defense One's gloss; the survey, arXiv 2604.07190, reports 70% of new Hugging Face derivatives in February 2026, all uploaders).
  - Defense contractors have been forbidden to use DeepSeek models since October; the defense secretary may extend the ban.
  - A SpaceX subsidiary (which bought Cursor's maker in August) "plans to explore phasing out PRC-developed open-weight models".
  - Nvidia's Nemotron Cascade 2 (a US fine-tune of a Chinese model) answered China questions with a CCP bias about 6 times more than Western models (Aleph Alpha finding, via the article).
  - A disclosure rule (Treasury and OSTP, reported 2026-11-18) is still only "mulled".

### F-50
- Heading: [Physical AI] Physical Intelligence reportedly raises more than $1.5B at $20.6B, led by Avenir and Lux Capital, per one unnamed source
- Expected vs. happened: The model expected robot capital to be equity into model developers, and the financing for fleets (leases, loans) to lag. This round fits that pattern in size and recipient, though the report does not state the instrument or say the investors were existing ones: a software-and-model company funded by investors led by Avenir and Lux Capital, not a fleet facility.

### F-56
- Heading: [Physical AI] Orlen: refinery cut off from IT systems and "working normally", gas trading halted, card payments blocked at a Warsaw station, other effects in Czechia and Lithuania
- Fact: Reuters reported on 2026-12-17 that Polish energy group Orlen was hit by a cyberattack that forced its Plock refinery to disconnect from IT systems and disrupted gas trading. Orlen halted gas trading on the Polish power exchange; card payments were blocked at a Warsaw station (a Reuters witness), and Orlen said payments at some stations could also be affected; Orlen Unipetrol's wholesale fuel sale and dispatch in Czechia was restricted, with sufficient supply at stations and no payment disruption reported; and stations in Lithuania were also affected, by PAP's account, with no effect stated. The company said refineries and energy plants were operating normally. A spokesperson said the attack was "likely from the East"; the report offers no evidence, and Russia has denied such accusations in general. Tauron separately reported a cyber incident at its power-sales units; the statement that its operations were not threatened came from Digital Affairs Minister Gawkowski, not from Tauron.
- Figures: about 3,500 stations, nearly 2,000 in Poland; three countries affected in different ways (Poland, Czechia, Lithuania); no loss or duration figure.

### F-58
- Fact: Insurance Business, citing the Financial Times, reported on 2026-12-18 that Marsh received 141 US cyber claims in one December week against a weekly average of 13 in May, that insurers have raised premiums in recent days, and that reinsurers signalled higher prices and possibly less cover at the January 2027 renewals. Insurance Business Asia, in an article dated the same day (published 2026-12-17 16:00 UTC), said Marsh's Q3 2026 index showed flat US cyber rates and a 4% global fall, the thirteenth straight quarterly decrease, with one insurer expecting underwriters to push for increases in healthcare and manufacturing. The two articles disagree on the near-term direction of pricing.
- Source: Paul Lucas, Insurance Business US, "141 claims in one week: AI cyberattacks push US insurance market to breaking point", 2026-12-18, https://www.insurancebusinessmag.com/us/news/cyber/141-claims-in-one-week-ai-cyberattacks-push-us-insurance-market-to-breaking-point-601667.aspx; Insurance Business Asia, "Cyber's soft market has room to run in 2027— but risks are catching up", 2026-12-18, http://www.insurancebusinessmag.com/asia/news/cyber/cybers-soft-market-has-room-to-run-in-2027-but-risks-are-catching-up-601510.aspx

### F-59
- Heading: [Human and Machine Agency] Four state AGs sue nine AI developer groups to halt training and release of "high-risk AI"
- Figures: 4 plaintiff states. Defendants named in the release: Alphabet, Anthropic, Google, OpenAI, Meta and SpaceX, plus Alibaba, DeepSeek, Moonshot AI and Z.ai (ten names that are nine corporate groups, because Alphabet is Google's parent; the complaint names 16 defendant entities). The injunction motion targets OpenAI, Anthropic, Google, SpaceX and Meta. Requested relief includes "at least 10% of computing power for safety research", court-approved company-funded monitors, strict liability, and disclosure of incidents and near misses. The suit "seeks no financial penalties". The complaint is 111 pages and cites projected odds of mass catastrophe "between 10% and 25%".

### F-60
- Figures: Yes 3,159 (79.69%), No 805 (20.31%), total 3,964. Threshold 25 MW; proposed campus 300 MW; developer's estimate 1,000 construction jobs and 150 permanent jobs. Ballotpedia: "53 of 56 (95%)" favoring limits, against 52 of 55 as of 2026-12-02 (state table). The three pro-development results are Harwood, North Dakota, where voters rejected additional review requirements (a November 3 initiative), and two bond-authorisation referendums in Clarksville, Arkansas, approved on December 1. Mandan joins five North Dakota counties with moratoria (Barnes, Benson, Dunn, Griggs, Mountrail); Oliver County adopted one in March 2026 and repealed it a month later.

### F-71
- Source: Character.AI, "Character.ai Receives Court Approval for Sales to Smirks and Pangs and Disney", 2026-12-17, https://blog.character.ai/character-ai-receives-court-approval-for-sales-to-smirks-and-pangs-and-disney/; KQED, "Judge Approves Character.AI Sale After Bonta, AGs Resolve Privacy Concerns", 2026-12-17, http://www.kqed.org/news/12114814/judge-approves-character-ai-sale-after-bonta-ags-resolve-privacy-concerns

### F-80
- Heading: [Economic] Week of 12-14 to 12-18: the 10-year yield rose with the AI-led equity rebound of 12-16 and 12-17; the falls of 12-14 and 12-15 were not AI selloffs
- Fact: Treasury par yields and AP index closes show yields rising on the AI-led rebound days of 12-16 and 12-17. The 10-year fell 2 bp on 12-14 and 2 bp on 12-15 as the S&P 500 fell 1.2 and 1.3 percent; AP attributes 12-14 to bank stocks and higher-rate worries, with several AI-related stocks rising before paring gains, and the 12-15 yield fall to the producer-price update. It then rose 6 bp, 9 bp and fell 1 bp on 12-16, 12-17 and 12-18 as the S&P 500 rose 1.2, 3.2 and 1.5 percent. AP names Nvidia, Micron and other AI-linked stocks as leading the rebound.
- Expected vs. happened: The model predicts yields down on doubt-about-returns selloffs and up on inflation shocks. Yields rose on the two AI-led rebound days (12-16 and 12-17) and were steady on 12-18, with hawkish Fed commentary on 12-16 to 12-18; the falls of 12-14 and 12-15 were not AI selloffs.
- Consequence: On the two rebound days duration did not hedge AI equities; this is two days of evidence, not a week.

### F-93
- Figures:
  - CoreWeave 5-year CDS: 1,180 bp on 12-17, after about 1,294 bp earlier in the week; also 1,179.8 bp (Bloomberg) and 1,096.2 bp (ICE Clear Credit) in a second secondary source.
  - Oracle CDS: 360 bp (12-17; secondary) and 374 bp (S&P Global Market Intelligence via Benzinga, undated in the article; Bloomberg gave 379 bp for 12-16 and 339.6 bp from ICE Clear Credit against 360.4 bp from Bloomberg for 12-17, so levels differ by source), against 377.5 bp before the results. Nvidia 130 bp.
  - CoreWeave 9.75% 2031 notes: 80.35, 15.73% yield to worst, on FINRA TRACE (secondary report).
  - Oracle 8.65% 2046: price 93.47, yield 9.38%, about 4.08 points over the 30-year Treasury (Benzinga, 12-16). Derived: price change 93.47 − 99.84 = −6.37 points since issue.
  - Oracle shares rose nearly 10% to $108.32 on Tuesday 12-15 (Benzinga, 2026-12-16).
  - Ratings: S&P BBB- ("one notch above junk"); Moody's Baa2 with negative outlook (Benzinga).

### F-98
- Inference: none. Management says individuals are "increasingly discovering and engaging with brands through different AI-driven channels", and the CFO says traffic to adobe.com stayed strong but its sources shifted toward social and mobile, which convert more slowly. Adobe does not quantify an AI-assistant share, and "shifting traffic sources" is the Benzinga summary, not Adobe's wording.

### F-101
- Heading: [Financial Services] BIS Bulletin 143: AI debt about $1.5T by mid-2026, widely dispersed, with banks and private-credit funds about 30% and insurers 18%; data-center securities yield 140–170 bp over sponsor bonds
- Fact: The BIS Bulletin of 2026-12-16 maps who holds AI debt and who bears the risk. The bulletin calls AI debt widely dispersed. It focuses on US insurers, which hold data-center ABS and CMBS carrying low capital charges.
- Figures:
  - AI borrowers owed about $1.2T at end-2025, rising to about $1.5T by mid-2026 (81 listed borrowers plus vehicles; excludes leases and guarantees). US-listed AI firms owed about $580B (about 4% of US non-financial corporate debt); the five hyperscalers about $330B; US data-centre securitisations and project vehicles $89B.
  - Holders at end-2025: banks and private credit funds about 30%, insurers 18%, investment funds 16%; more than a sixth cannot be traced.
  - AI-related issuers are about 7% of US investment-grade bond indices and portfolios (central estimate, footnote).
  - US insurers' holdings of data-center ABS/CMBS, project notes and neocloud debt rose from about $7B (end-2021) to $31B (end-2025), a third of their $97B AI debt; AI debt equals 10.7% of US life insurers' capital (8.7% two years earlier).
  - Not-yet-commenced leases of the five largest cloud providers rose from about $150B (end-2023) to about $1.2T, "more than double their reported debt".
  - Data-center securities yielded 140–170 bp more than comparable sponsor bonds in secondary markets, an average over 15 September to 13 November 2026 against a curve fitted to hyperscaler bonds rated AA- or better, not a December reading. Capital charge for a senior A-rated data-centre ABS per $100: about $0.8 in the US, $7 under ICS, $75 under current Solvency II.
  - "AI bust" scenario: US life insurers lose $14B on AI debt (about 2% of capital).

### F-105
- Expected vs. happened: M-05 expects cost per task to diverge from quality. It does: Fable 5.2 matches Sonnet 5.5 on quality at about 4.2 times the cost relative to average (+299% against −6%).

### F-106
- Heading: [Enterprise] GitHub prices Copilot code review per review ($0.25 to $10 estimated on average), makes "Adaptive" effort GA, and bills organizations by default from 2026-12-30
- Fact: GitHub's changelog of 2026-12-15 made Adaptive and Max review effort generally available. Max "runs independent review passes across models from different providers". GitHub published average credits per review and a 30% discount on automatic Adaptive reviews through 2026-12-31. The default effort changes from Balanced to Adaptive on 2027-01-14. GitHub's 2026-11-25 notice (before the window, read as context only) says unset code-review billing for licensed members moves to the organization on 2026-12-30, for Copilot Business and Enterprise organizations that have not set a choice; accounts without AI-credits paid usage, or with a billing lock, default to the member.
- Expected vs. happened: M-04 says checking is the scarce input. AI review now has a per-review price (Max runs several independent passes inside one review), with a 40-times spread between its lowest and highest tiers, and a risk-based router (Adaptive) picks the tier.

### F-121
- Heading: [Financial Services] PitchBook HY wrap: growth-oriented capital spending, prominently AI infrastructure, is a record 13% of 2026 high-yield issuance, CoreWeave's 2031 bond traded below 79, and Google is named as credit support behind the TeraWulf notes
- Fact: PitchBook's Q4 US HY Wrap (2026-12-18) says growth-oriented capital-spending use of proceeds, prominently for AI infrastructure, was roughly 13% of 2026 high-yield volume, from under 3% in 2025, while CoreWeave's 9.75% 2031 bond traded below 79 (16.25% yield; the article does not date the print, and 12-14 is inferred from context). It says Google "will provide credit support" for the TeraWulf notes for the Anthropic-leased campus.
- Figures:
  - Growth-oriented capex use of proceeds about 13% of 2026 high-yield deal volume (a record), under 3% in 2025; more than $45B marketed against $7.3B in 2025.
  - Undated in the article (12-14 inferred): CoreWeave 9.75% 2031 bond below 79 (16.25%); Digital Drive 8.875% 2031 below 87 (12.625%).
  - Q4 volume under $50B to 12-11, an eight-quarter low; 57 tranches, lowest since Q1 2023.
  - Refinancing 31% of Q4 volume, the lowest since Q3 2015.
  - $537B of high-yield bonds mature 2027–2029 ($311B in 2029). Triple-C paper 2% of volume.

### F-122
- Heading: [Financial Services] Agencies finalize the capital-rule overhaul: 4–3 Fed vote, lower requirements of 4.1% / 5.2% / 7.9% by bank size, effective 2028-01-01 (before the window)
- Figures:
  - Aggregate capital-requirement reduction, with stress-test changes: 4.1% for Category I and II banks, 5.2% for Category III and IV, 7.9% for banks below Category IV (Federal Reserve fact sheet, Table 1; BPInsights gives 7.8%, and its 4.1% and 5.2% match the fact sheet).
  - Effective 2028-01-01, with transition periods. Banks with $100B+ in assets must reflect unrealized gains and losses on certain securities in capital.
  - Fed vote 4–3 (BPInsights).
- Source: Federal Reserve Board, "Agencies issue final rules to modernize the regulatory capital framework…", 2026-12-10, https://www.federalreserve.gov/newsevents/pressreleases/bcreg20261210a.htm; percentages from the Federal Reserve fact sheet (Table 1) and Bank Policy Institute; the vote from Bank Policy Institute, confirmed by the dissenting statements of 2026-12-10, "BPInsights: December 12, 2026", https://bpi.com/bpinsights-december-12-2026/

## Section corrections

### Linked chains
- Find: (Cursor on Kimi, about 70% of US open-weight models derived from Chinese ones)
- Replace: (Cursor on Kimi; Defense One's "about 70%" of US open-weight models derived from Chinese ones is its own gloss, not what its cited survey measures)

### Model check
- Find: F-106 (code review now priced per pass)
- Replace: F-106 (code review now priced per review)

### Coverage check
- Find: −4.1% / −5.2% / −7.8%
- Replace: −4.1% / −5.2% / −7.9%

## Source mix

- Source types (script): primary 102, wire or trade 30, analyst 11, secondhand 1. Workers' flags would move F-38 (server-card figures), F-40 (Payney counts), F-135, F-142 and F-143 (re-reports of Bloomberg and Reuters) toward secondhand, F-137 (a rating agency's release) to analyst, and F-24 and F-32 toward primary; none changes a verdict.
- Sources over a tenth of the facts (script): none. Several facts share a site (Anthropic, OpenAI, PitchBook F-117 to F-121, the Federal Register rule behind F-84 and F-133 to F-135, Oracle's filings behind F-86 and F-87) but rest on separate documents.
- Verdicts (counted from this file): confirmed 122, corrected 22, unconfirmed 0, dropped 0.

## Read types

- Read (script): full document 91, passages only 51, excerpt only 2 (F-68 and F-95). By dimension, passages only cluster in AI Technology (11 of 20) and Quantum (11 of 19, mostly preprints and policy pages read at the record page); Enterprise 8 of 18, Financial Services 8 of 33, Human and Machine Agency 7 of 17 (one excerpt only), Economic 5 of 17, Physical AI 1 of 20. Verification re-read all 144 facts from live sources or, where a site blocked it (PitchBook, Reuters, Bloomberg), from syndicated copies, so a "passages only" label no longer limits a verdict except where a flag below says a figure rests on one source.

## Flags

### Change types

- F-81 (deceleration): keep. The previous reading (TrendForce 11-25 to 12-01) had declines from 1Q28; the 12-16 bulletin and Citi bring a decline forward, and VerB5 confirmed both. It is a forecast shift, not a measured price fall; the verdict note says so.
- The other 143 facts are labelled level only; no worker found one mislabelled. Two are closest to a higher label and are for phase C to weigh against their claims and rows: F-17 (a public classical subexponential attack on elliptic-curve discrete logarithms, unverified and impractical at 256 bits, bears on the AI-found cryptanalysis leg of the cryptographic-clock claim) and F-136 (a guarantor whose cover steps down on Anthropic's rating, against the data-center credit watching item); F-59 (a second state action against the labs, against the legal-liability watching item's own promotion text).

### Model check

- Every claim, row and watching item has a line in the fact sheet's model check. Gaps worth phase C's attention: no worker re-read the check-each-week sources for M-02 beyond Google's card; M-04's kernel-flaw test (due 2027-02-07) has no new tally (the mailing list is behind an anti-bot page); no claim or row tracks OT resilience (F-55 to F-58), healthcare regulation (F-109) or state software and data-center taxation (F-110).

### Coverage check

- Three developments are "unconfirmed": the PitchBook wrap's sponsor, distressed-maturity and PIK sections (the wrap is gated; the URL returned HTTP 403 again on re-check, so no source I can find confirms them), Gemini's remark that standardized private-credit identifiers eased fund outflows (no URL cited), and Goodwin's 61% survey figure (a vendor survey, not recorded). No source I found confirms any of the three.
- The other briefing's "Federal agencies finalized capital revisions on December 12" and "FDIC finalized its GENIUS Act rule" are dated 12-10 in the primary sources (F-122, F-123): dates in the other briefing are leads only.

### Corrections phase C and D must apply

Each verdict above gives the corrected wording. The ones most likely to be cited, in short:

- F-41: no "first" Western open-weight pair (Amazon Ergo scores 35, just behind Mistral 5 Flash at 37). F-42: "about 70% of US open-weight models derive from Chinese ones" is Defense One's gloss; the cited survey gives 70% of new Hugging Face derivatives. F-50: Reuters, via an unnamed source, does not say "existing investors" or "all equity". F-56: payments disrupted at a Warsaw station only; other effects differ by country. F-59: ten names are nine corporate groups. F-60: the three pro-development results are not all bond measures. F-80: the 12-14 and 12-15 yield falls were not AI selloffs. F-93: Oracle's rally was 12-15. F-101: AI debt is "widely dispersed", not mostly banks, private credit and insurers. F-105: 4.2 times, not 3.2. F-106: priced per review, not per pass. F-121: 13% is growth-oriented capital spending, not data-center use of proceeds alone. F-122: 7.9% for smaller banks. F-19: posted 2026-12-18. F-22: TLS guidance is only reviewed in February. F-29: December 22 is a public Q&A, not a decision. F-34: "largest model tested", "Chinese" and "open-weight" are not in the source. F-13: delete the "main finding" sentence. F-98: the call does say individuals discover brands through AI-driven channels.
- Notes without a correction: F-02 (the 6%, under-half and 1.5-hour figures cover higher-level decisions in October and November), F-04 (do not say all bounded seeds sabotaged), F-14 (the overhead is a best case), F-45 (the pre-execution check is LG's model, not a separate deterministic layer; the "separate check" wording is the Korea Times'), F-76 (the gilt yield is not in the source), F-77 (only the ECB and the Bank of Japan moved in the window), F-86 and F-87 (the 10-Q says the rule also cut RPO, unquantified), F-89 (the single-digit TAM figure covers several factors), F-108 ("up to 6.6 points"), F-116 (mobile-cobot forecast secondhand), F-120 (do not reuse the inference's "investment-grade-like" wording), F-133 and F-136 as noted.

### Worker flags, as returned

Slice 1:
- F-17/F-18: Both are labelled "level only", but F-17's own Expected-vs-happened says a public classical L[1/2] attack contradicts M-11's expectation. Phase C should judge that.
- F-17/F-18: Zhang's and Kiltz's reference lists cite earlier subexponential ECDLP work I did not read: Akshima…Kiltz (ePrint 2026/3187, v0.1 28 Oct), Kaarelson (31 Oct / 1 Nov), and Liu–Zhang–Ren (ePrint 2026/3020). Kiltz's list also cites a Chai & Fan "L[1/2,√6]" note of Dec 16. "First publicly described L[1/2]" is Zhang's own wording.
- F-13: The Artificial Analysis harness table, DX and Octoverse figures are secondhand compilations, with only the 44%/268 sample being Amplifying's own. "Analyst" is acceptable, but the harness table is chart-only at AA. The Octoverse date of 2026-10-28 was not checked.
- F-14: Anthropic says its numbers are "relatively optimistic". On synthetic loads the fast variant took 6–16× vLLM's serving time for chats and 160–190× for long agent sessions, so the 3–5× overhead is a best case. The F-14 Consequence line ("priced overhead") overstates what Anthropic supports.
- F-09/F-07/F-16: Some figures come from the vendor's own pages (Google, DeepSeek) and from third-party benchmark operators (Artificial Analysis, ARC). They are primary for what each publisher measured and carry no independent replication.

Slice 2:
- All 18 facts in my slice are labelled level only. Each is a single event, so none looks mislabelled. F-21 (Tripwire dropped from the December 7 design) is the closest to a reversal, but it is a single proposal revision.
- Source types:
  - F-24 can be upgraded to primary, since I read the ECB transcript.
  - F-32 (Plandek) is labelled "analyst" but is a vendor's own customer-data release, closer to primary.
  - F-33's November 2 reading is secondhand and the label does not say so.
- Phase C cautions:
  - F-19: use December 18 for the Khandaker audit.
  - F-20: the "OpenAI banned" claim is Zhang's, and his essay is not in the Source line.
  - F-29: present the Dec 22 event as a Q&A, not a decision. The H1 2027 target meets its own date only on the Orbit path.
  - F-34: drop "largest" and "Chinese open-weight" from this source's wording.
  - F-30: the sheet's "only 0.73" is its own gloss.
  - F-36: members keep manual model choice, which the Consequence line ignores.
  - F-31 and F-33 are covered in their verdicts above.

Slice 3:
- F-38: the source type should be "primary" for the blog figures and "secondhand" for the server-card figures (KuCoin relaying BlockBeats).
- F-40: the source type should be mixed. PNC's text is primary. Payney's counts are analyst readings of contracts, not tested behavior.
- F-41 and F-50: the "first Western" claim and the "existing investors, all equity" claim are unsupported, so phase C should not carry them into the model or the Expected-vs-happened text.
- F-42: phase C should not use "70% of US open-weight models" as a fact. At most, say it is Defense One's reading of a survey, or cite the paper's own 70% share of new Hugging Face derivatives.
- F-45, F-48 and F-44 bear on M-10 and M-03.
  - F-45: LG's own wording puts the pre-execution check in the VLA model. Do not describe a separate deterministic check as LG's claim.
  - F-48: the person-proximity pause is not explicitly attributed to the learned controller, and most interventions were prompts, not teleoperation.
- F-45: the "second certification in eight days (Oxa/TÜV SÜD 12-08)" date was not checked in this slice.
- F-47 (cost curve) and F-50 (the raise) are single-source.

Slice 4:
- F-58: the source type should be secondhand, not wire or trade. The Marsh claim counts and reinsurer comments are FT reporting relayed by Insurance Business, and the fact's own Read field says so.
- F-60: Ballotpedia is cited as a source and is carried as "passages only"; the three pro-development cases differ from the fact's description (see verdict). The live Mandan page was unreadable to me (404), but the live tracker table carries the same vote figures.
- F-61: the "Research Timeline: April 2026 - June 2026" label sits on a page titled Q3 2026, which is unexplained. The Q2-to-Q3 comparison rests on secondhand Q2 figures.
- F-66: the ">60%" holds for AI-agent users only in the report text, and for the other two AI-use types the text says "more than 50 percent". Phase C should not generalise it.
- F-71: the company post says "most users will be able to access their accounts, characters and chat histories without interruption", while KQED says private conversations transfer only on opt-in. Phase C should attribute each claim to its source.
- F-59: change type "level only" is acceptable under the single-event default. Phase C should note that the facts match the wording of W-09's second-action promotion path (the lead's call, as the fact says).
- F-56 and F-55: second independent coverage exists (Insurance Journal and SC World carry the Reuters text; MarketScreener and TNW carry Atlas Copco). Neither was opened beyond hosted-search summaries.
- Change types: every fact in the slice is "level only" with no colon clause, which is consistent with the single-event default. No relabels.

Slice 5:
- **F-77 "Consequence":** "Three of four major banks tightened this week" is wrong. The Fed's hike was on 12-09 (Williams says "last week" on 12-15), and only the ECB and BoJ moved in the window.
- **F-80 "Expected vs. happened":** "Yields fell two days on AI selloffs" is not supported for 12-14 or 12-15 (see the F-80 verdict). Phase C shouldn't cite this day as an M-07 doubt-about-returns selloff.
- **F-86 and F-87:** the 10-Q says the November rule reduced RPO and made $13.3B of prepayments refundable. The RPO reduction is not in either fact's wording, and the amount is not disclosed. Phase C can cite F-86's $26B sequential RPO fall as a net change, not as the size of the rule's effect.
- **F-89:** the single-digit-percent TAM figure sizes export controls, financing, regulation and consumer weakness together. Management also said DRAM data-center demand was revised up, and that the impact is mostly in NAND.
- **F-76:** the gilt yield (about 5.02%) is uncited; don't use it.
- **F-85:** the transcript is machine-produced, so quote it with care.
- **Change types:** F-81 "deceleration" is kept. All others are "level only", and none looks mislabelled.

Slice 6:
- Change types: all are "level only" and none looks mislabeled.
- Source types: F-99 is primary for the contract, but its posting date is secondhand. F-93 is correctly secondhand. F-94 is a trade association whose pipeline and private-placement items come from Commercial Mortgage Alert, Bloomberg and Asset-Backed Alert.
- Inference lines: F-95's inference rests on facts outside its own figures (F-93's CDS, the S&P CreditWatch) and compares unlike structures. F-91's consequence and inference compare a 12-18 yield to worst with a yield that includes OID at 1-month SOFR.
- Phase C:
  - F-93: Oracle CDS levels differ by source: 360.4 (Bloomberg) against 339.6 (ICE Clear Credit) on 12-17, and 374 (S&P Global Market Intelligence, cited by Benzinga) or 379 (Bloomberg) on 12-16. Use one source per comparison.
  - F-101: the BIS spread is not current.
  - F-104: the average gains are floored at zero.
  - F-108: use "up to".

Slice 7:
- No fact in this slice carries a label other than "level only", and none needs relabelling. All the "Bears on: new" facts (F-109, F-110, F-123) are correctly "level only".
- F-122: the Read field says the fact sheet was not read. It carries the percentages (7.9% for smaller banks), so the source type is fully primary. Phase C should use 7.9%.
- F-116: the mobile-cobot forecast is secondhand. Use only as "per the article".
- F-120, F-121: TeraWulf's 2026-11-04 release (Google credit support, ~$19B leases) is primary support for the Google detail. Remove the "single-source / absent from the 8-K" caveat, and keep "support starts only once each lease's final data hall commences" in mind. That timing is from a search-tool summary of Blockspace, not read directly. Google backs the Anthropic lease and financing, not the notes' coupon.
- F-120: the inference's "investment-grade-like" wording and its "effective cost equals presented level" claim should not be reused as written (see F-120 above).
- F-121: the headline figure should say growth-oriented capex, not data-center alone.
- F-109, F-110: law-firm alerts are typed "analyst". That is the nearest fit and is consistent across both. They are not statutes or primary rules.
- PitchBook (F-117 to F-121) returned a Cloudflare 403 to every direct fetch. Verification used Yahoo Finance's syndicated copies (read live for CLO, TeraWulf and private credit), search-tool quotes of the live pages (loan wrap, HY wrap) and the research caches. Nothing differed from the cache.

Slice 8:
- **Source type, secondhand:** F-135 (TNW from Bloomberg), F-142 (CryptoTimes from Reuters) and F-143 (TNW from Bloomberg) are known only through a re-report. Under the README definition they are secondhand, not "wire or trade". The fact sheet's own Read lines already say so for F-135 and F-142.
- **Source type, analyst:** F-137 is a rating agency's research release, which the README classes as "analyst", not "primary".
- **Source type, inconsistent:** F-128 labels TQI-reproduced company releases "wire or trade", while F-127 labels the same kind of release "primary". They should match; "primary" fits both.
- **Change type:** all slice facts are "level only", so there is nothing to relabel. F-136 adds a new mechanism, a guarantor whose cover steps down on Anthropic's rating. Phase C may want to weigh that against its label.
- **F-136, who bears the guarantee cost:** Prager says TeraWulf negotiated terms with its tenant that compensate it for the guarantee cost, "either through cash reimbursement or rent". The fee being "paid by TeraWulf" is true but may not be the final economic burden.
- **F-133 context:** the 10-Q also discloses material weaknesses in internal control and the Megaspeed-related class actions and government investigations (SEC, DOJ, Commerce). It does not give a revenue effect from the rule, as the fact says.
- **F-142:** the CryptoTimes "AI SUMMARY" box carries unsourced figures: 2.5–5% of the IT budget, $25B against $12B, and $2–3.3T Fedwire losses. None are in the fact, and none should be used.
