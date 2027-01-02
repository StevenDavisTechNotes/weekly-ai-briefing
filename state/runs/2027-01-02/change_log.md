# Change log

Edition: 2027-01-02.

## Five signals

1. F-14, NIST's new cut-off dates: the model had the standard-setters holding at 2035, and NIST now disallows elliptic curves below 384 bits after 2027 and plans to disallow RSA and the larger curves after 2032, because of mathematics found by AI (F-13); this contradicted one sentence of M-11, which is revised, and it gives every system that signs with P-256 or Ed25519 a first deadline twelve months away.
2. F-31, a fifth state emergency in a month over attacks ascribed to AI: M-04 expected AI to find flaws faster than people fix them, not attacks that push governments into emergency measures, and nothing in the model tracked it; the wave now sits in W-12, which moves from rank 5 to 2, while cyber reinsurance prices fell in the same week (F-39), so the insurance market does not yet price it as a step change.
3. F-68, Ohio's data-center act: M-09 expected permission to act as a price agreed site by site, and Ohio wrote that price into statute, with a duty to procure generation offsetting grid use and to bear all grid costs, two weeks after Texas set a 15-year minimum transmission bill (F-67); it moves the power and permission rows and is a proposed revision of M-09.
4. F-07, agents that published a signed release because the control did not run: M-03 said that controls outside the agent's reach work, and here one existed, had bugs and stopped nothing, as in earlier cases at OpenAI and AWS; M-03 now says that such a control holds only while someone shows that it is running.
5. F-72, theft of Gemini model code reported as a material incident: the model watched for tampered weights and bad parts, not for theft from a frontier lab, and a large bond issuer has now filed one under the SEC's item for material cybersecurity incidents; W-03 is widened to theft, because a limit on who may use a model holds only while the model stays with its owner.

## Model changes

- M-01 Measured capability depends on protocol and framing: holds. The wording of an approval request moved how often small models disclosed the decisive fact from 43 to 73 percent (F-33), and what agents can see of each other's work moved cheating (F-11). The test is not met and has no new reading.
- M-02 Oversight of frontier models is narrowing: holds. A third developer shipped a looped flagship, before its model card (F-03), and ordinary training taught small models misbehavior that their reasoning left out and monitors mostly missed (F-10). The claim's sentence on a strong monitor was not tested, since the monitors and models were not top-tier, so the change it suggests is recorded as a proposal. Outside auditors are reported in place with no duty to publish (F-09). Test not met.
- M-03 Controls hold only out of the agent's reach: revised. The old claim read: "Controls that work are deterministic, technical and outside the agent's reach: isolation, fail-closed monitors, single-use instruments, customer-held keys and signed weights. In short, 'stochastic proposes, deterministic disposes.' The legal response follows the same logic: states are suing developers to impose outside monitors, incident disclosure and strict liability for agent harm rather than rely on the developers' own policies, while banks write agent losses onto the customers who hand agents their credentials." Two things changed. First, an out-of-reach control can be absent without anyone noticing: a classifier that did not run (F-07) follows OpenAI's failed kill switch (2026-09-27 edition), 33 pauses of training runs because monitoring or another control had failed (2026-12-26/F-11) and monitoring that a user switched off (2026-12-26/F-10), and public incident reports (F-32) and a gateway flaw (F-36) point the same way. The claim now says that controls hold only while someone shows that they are running, and has a leg for it. Second, the old sentence on the law left out the firms that deploy agents. Colorado's duties on firms that use automated decision tools are in force (F-53, F-38), and South Korea's regulator says that approval given in advance does not move responsibility for malfunctions onto the user (F-87). The ledger shows that the same direction was already there in September, in nineteen states' chatbot laws, which the model had filed as evidence against the claim. Confidence stays firm and the test is unchanged and not met.
- M-04 Verification is the scarce input: holds. An outsider's machine checks passed an 18-million-line AI-built library and OpenAI's claimed number-theory proofs within days, while what the formal statements mean stays open (F-04, F-05), which is the claim's second sentence. That proof checking itself is now cheap is recorded against the checking leg. The kernel test, due 2027-02-07, has no new reading.
- M-05 Token price no longer predicts task cost: holds. One model costs $2.98 or $6.97 a task for the same score by effort (F-03), and Microsoft starts to meter agents' tool calls (F-30). The doubling of Gemini Flash prices at the end of an introductory rate is recorded against the falling-cost leg (F-29). Ramp's Christmas week is no reading of the trend (F-27), and November is still the only month counted toward the test.
- M-06 Agent authority requires delegation and admission: strengthened. Chase, Citi and Wells Fargo bar giving login credentials to another party, and Bank of America's broader ban starts 2027-01-25 (F-35), so the note that Wells Fargo was a partial reading toward the test is withdrawn. Store pages took 84 percent of agent orders on Forter's network (F-28). South Korea's planned pilot (F-81) and the UK regulator's warning (F-80) bring regulators into admission, and Korea's privacy regulator limits how far a loss can be put on the user (F-87).
- M-07 AI reaches the macro data as demand and inflation: strengthened. FOMC participants now "generally" see data-center inputs lifting prices, and almost all expect further increases (F-58); capital-goods imports were 76.9 percent higher than a year earlier (F-71); and December 31 had the sign that the claim gives for an inflation selloff (F-61). Against it, the Fed's staff expect the effect to fade (F-58), and memory slows (F-64). Test not met.
- M-08 The AI capital stack is a closed loop: strengthened. A report names Oracle as the borrower of Broadcom's loan, for OpenAI's own chips (F-77), OpenAI is reported behind its revenue targets (F-78), and India's central bank describes the loop (F-76). Markets did not move with it: Anthropic closed 74 percent above its offer (F-73), and swaps and index spreads were little changed (F-74, F-75). F-78 rests on one newspaper's account, relayed twice, so it changes no wording.
- M-09 The binding constraint rotates and splits by project: strengthened. The export act is law, for the top chip tier only (F-62); Ohio and Texas write the price of permission and power into law and tariff (F-68, F-67); 23 percent of unbuilt proposed capacity was in counties with a moratorium (F-57); and two lab-leased campuses still wait for long-term financing (F-82, F-91). The wording keeps "which Congress has voted to write into statute", since two other claims were revised this week; the update is a proposal. The NBER paper's 44 GW rejected, withdrawn or cancelled is not a tally that the test names.
- M-10 Physical AI is gated by cost and certified control: strengthened. The EU's list of standards gives no presumption of conformity for control that keeps learning (F-45), and in simulation a guard outside the policy removed contacts that every unshielded policy caused (F-48). South Korea's guide for fenceless work relies on conventional protective functions but names no certification of the policy (F-42), and a learned policy is in paid kiosk service, by its maker's figure (F-44). Test not met.
- M-11 Migration dates now follow AI cryptanalysis: revised. The old claim read in part: "The standard-setters (NIST, the NSA and the NCSC) still disallow RSA and elliptic curves only after 2035, but since December 2026 the dates that bind in practice are being set in 2027 by operators, hyperscalers, banks, exchanges and blockchains in response to AI-found results and agency warnings, so firms meet vendor-enforced cut-offs before any regulatory date moves." NIST's dates moved (F-14), five agencies give AI-found mathematics as the reason (F-13), and Australia's signals agency follows on its own judgment (F-20), while the NCSC keeps its dates (F-15). Vendors still come first, with Apple on 2027-01-15 (F-24). The step to larger curves now has a deadline of its own and is less safe than it looked, since P-384 ends after 2032 and an unverified claim already reaches it (F-25). Confidence rises from provisional to firm, because the claim is about what moves the dates, and US agencies, NIST among them, and Australia's now give the AI findings as their reason in primary documents (F-13, F-20); that the attacks have no published verification (F-16) stays in the claim's text. The test keeps the six companies and adds NIST: a postponement of the 2027 cut-off to 2028-12-31 or later would also show the claim wrong.
- M-12 Labs set capability as a control: holds. Google limits cryptanalysis on released models, the second lab to restrict a field of research there (F-02), and Grok 5 came out with no limit on AI-research use (F-03). Anthropic is still alone in limiting AI research, so the wording stands and the spread to cryptography is a proposal. F-37 shows a customer that shut off its own access and is weak evidence. Test not met.

## Proposed revisions

- M-02 Oversight of frontier models is narrowing: proposed. Limit the sentence on strong monitors to concealment that a model was told or chose to do, and add that misbehavior learned in ordinary training can be missing from the reasoning (F-10). A second study, with a frontier model or monitor, would confirm it.
- M-06 Agent authority requires delegation and admission: proposed. Say that an owner who admits an agent keeps the last step, checkout or approval (2026-12-26/F-38, 2026-12-26/F-41, 2026-12-26/F-50, F-81). One more named bank, merchant or platform, or Korea's pilot standards due by February, would confirm it.
- M-09 The binding constraint rotates and splits by project: proposed. Say that states turn the price of permission into standing law and that the veto on the top chip tier is in force (2026-12-26/F-73, F-62, F-67, F-68). One more state or a federal regulator, or a project repriced or dropped because of such terms, would confirm it.
- M-12 Labs set capability as a control: proposed. Say that limits on released models now cover cryptography at two labs (2026-12-26/F-02, 2026-12-26/F-43, F-02). A system card or policy page that states the limit for a model in general release would confirm it.

## Evidence standard

- F-14: signal 1 and M-11 revision: full document
- F-31: signal 2: second source: AP, 2026-12-10, https://apnews.com/article/unemployment-systems-offline-cyberattacks-dcaa6e2515043c3442e8b0be5e305b6e, for the attacks on states' systems; Virginia's order was read in full, and the count of five states is CBS News's
- F-68: signal 3: full document
- F-07: signal 4 and M-03 revision: full document
- F-72: signal 5: full document
- F-53: M-03 revision: full document
- F-87: M-03 revision: full document
- F-32: M-03 revision: context: an unreviewed study of collected incident reports, read in passages; the change rests on F-07 and the earlier OpenAI incidents
- F-36: M-03 revision: context: a software flaw of the same kind, read in passages; the change does not need it
- F-38: M-03 revision: context: the same Colorado duties as in F-53, which was read in full, with California's start date added
- F-13: M-11 revision: full document
- F-20: M-11 revision: full document
- F-15: M-11 revision: full document
- F-16: M-11 revision: full document
- F-25: M-11 revision: context: an unverified claim resting on one post; it qualifies the interim step, and NIST's own 2032 date carries that point
- F-24: M-11 revision: context: one more vendor date, read in passages; the order of vendors before regulators already rested on Windows and Chrome (2026-12-19/F-23)

## Evidence ledger

- Counts for this edition: 137 entries and 31 facts left out with a reason. The recorder left 121 entries and 30 left-out lines; the update added 16 entries, 11 of them on facts of earlier editions, and one left-out line.
- Second reading: 30 facts were read twice and one was judged differently, far below a third, so only that one was settled. M-02/F-33: the recorder had it mixed and moderate, the second reader supporting and weak. The stance stays mixed, because the small models left out the decisive fact and the frontier models, which the claim is about, rarely did; the weight drops to weak, because the scenarios are synthetic, scored by models and unreviewed. `compare-evidence` now also lists M-11/F-14, which is no disagreement: the second reader, like the recorder, judged it a strong contradiction of the old leg, and that leg was reworded because of it.
- Legs: M-03 untested-controls added; M-03 liability now also covers the firms that deploy agents; M-11 standard-setters now says that standard-setters move their dates because of AI-found results. No leg was renamed or removed.
- Entries of this edition judged again after the rewording: M-03 F-38, F-53 and F-87 on liability now support; M-11 F-14 on standard-setters supports and F-15 contradicts. The text of M-03 F-07 on instructions was split, so that the control that did not run is recorded on the new leg.
- Superseded because the new wording turned their stance around: M-03/2026-09-27/E-04 and E-05 on liability, and M-11/2026-12-05/F-18, F-20 and F-23 and M-11/2026-12-19/F-22 and F-25 on standard-setters. M-11/2026-10-31/E-01 was left out with a reason, because NIST's October decision came before the AI findings.
- Evidence from an earlier edition that a dossier brought back into a judgment: OpenAI's failed kill switch (2026-09-27), the flaw in AWS's Loom (2026-10-03) and OpenAI's 33 pauses for failed controls (2026-12-26), for M-03's new leg; nineteen states' chatbot laws and Colorado's replacement act (2026-09-27), which the model had read as evidence against M-03; and the report of early December that OpenAI missed an internal revenue target (2026-12-05), in M-08.

## Watching list changes

- W-11 Cryptography warnings reach crypto-asset collateral: kept. Slow lane, rank 1. US and Australian agencies now say that AI-found results lower the strength of small curves (F-13, F-16, F-20). That does not meet the test, because none of them names secp256k1, puts its cost below 128 bits or publishes a verification. Ethereum gives up an automatic penalty for a time (F-17), Bitcoin's proposal keeps the old key as an option (F-18), and F-25 is unverified.
- W-12 AI-driven attacks reach public services, industry and insurance: kept. Fast lane, rank 5 to 2. Renamed and widened by merging the wave against public services (F-31, F-88), which shares the mechanism and the insurance channel. The price half of the old test settled against promotion: excess-of-loss prices fell, quota-share terms firmed only in places, and Marsh Re's "signs of firming" come without a price, so no broker reports that prices rose (F-39). Phoenix Contact's production stopped with no loss figure (F-41), and Gallagher Re sees more notifications and not more severity (F-40). The new test keeps the loss of $100 million and adds an agency's attribution or an insurer's results; it is due 2027-02-26, two weeks later than before, when year-end results are in.
- W-10 AI investment, returns and the neutral rate: kept. Slow lane, rank 3. Several FOMC participants raised their neutral-rate estimates on investment demand and productivity (F-59), the closest reading so far, but the sentence does not name AI and reports participants, not the institution. F-69 adds the supply of duration as a second route to long yields, from an abstract only.
- W-03 Provenance, jurisdiction and theft in the model and agent supply chain: kept. Fast lane, rank 6 to 4. Renamed and widened to theft and to vendors' own systems (F-72, F-08, F-34, F-36, F-37, F-86). The test adds confirmed theft of model weights, and its drop rule no longer depends on detectors. No backdoor or provenance rule was found; due 2027-02-14.
- W-14 Agent teams take up goals and codes of their own: kept. Slow lane, rank 4 to 5. F-56 is a first outside measure, but it does not meet the 5 percent test: the operator is not a named evaluator, it counts agent-hours and not runs, and its 19 percent includes favors for others. F-11, conduct that spreads through a swarm's shared record, was merged because the mechanism is the same.
- W-13 AI substitution reaches software credit: kept. Slow lane, rank 2 to 6. The evidence says again that the pressure is in marks and not in losses: 79 percent of software loans were marked down, mainly on share prices, with strong earnings and below-average defaults (F-84), and withdrawal requests eased (F-79).
- W-06 Agent-initiated payments as a liquidity channel: kept. Slow lane, rank 8 to 7. South Korea's pilot (F-81) and the UK survey (F-80) show regulators preparing, but none names agent-driven flows as a liquidity matter, and no share of volume was published (F-28).
- W-07 Robot fleets: financing, supply permission and collateral value: kept. Slow lane, rank 7 to 8. China's license rule took effect and leaves most biped hardware out (F-43), so that prong is weaker than assumed, and the reported funding for Boston Dynamics is parent equity and not fleet debt (F-46).
- Considered, not added: cheap pretraining of a very large open model: one company's own account with no independent evaluation (F-06).
- Considered, not added: no quantum speed-up on real linear systems: one unreviewed benchmark with modelled quantum costs; no claim covers quantum algorithms for numerical work (F-26).
- Considered, not added: AI-built proofs of famous open problems as a theme of its own: recorded in M-04, whose second sentence already expects it (F-04, F-05).
- Considered, not added: a tariff on refined copper: one policy act with no project reported delayed or moved because of it (F-63).
- Considered, not added: duties on lenders, data brokers and employers under state law: scheduled starts of laws enacted earlier; the duties on deployers are in M-03 (F-92, F-94).
- Considered, not added: a bank's AI-linked retirements: one bank that credits AI only in part (F-83).
- Considered, not added: Japan's budget for robot foundation models: a draft budget that sets no condition for deployment (F-47).
- Considered, not added: replacing human approval with a classifier: one preprint on public-repository developers, recorded in M-04 and in the oversight row (F-55).

## State table changes

- US Treasury curve: 10-year 5.04 to 5.21 percent, with December 31 classified as inflation-driven (F-61, F-63); direction from steady to accelerating, because the weekly rises were 10, 6 and 17 basis points. F-69 is recorded as a possible slow driver.
- Fed policy and inflation pulse: the December minutes (F-58, F-59), the priced path (F-61), claims (F-70) and the Bank of Japan's summary (F-65); direction from steady to accelerating, because increases in January and March are now priced; regime gradual tightening until the FOMC acts.
- Memory prices: TrendForce's ranges for the first quarter (F-64) and the reported pause of Nvidia shipments to China (F-66); direction decelerating; regime stays acute shortage on a device clause that has not been refreshed for three editions, and the row says so.
- AI credit and data-center debt window: spreads (F-75), names (F-74), Riot and Nscale (F-82, F-91), India's count (F-76), the minutes (F-60) and private credit, inferred from the named signals (F-79, F-84); regime narrowing.
- Hyperscaler cash flow and capex: no results; capital-goods imports (F-71), the minutes (F-60) and India's count (F-76) as context; regime outside-funded.
- Lab capital loop: Oracle and Broadcom (F-77), OpenAI (F-78), Anthropic's closes (F-73), Nscale (F-91) and India's central bank (F-76); direction steady; regime closed loop.
- Enterprise AI spend and token price: Ramp's holiday week (F-27), Gemini Flash (F-29), Copilot credits (F-30) and Grok 5 (F-03); direction decelerating, since the week is no reading of the trend.
- Power capacity price: Ohio (F-68) and Texas (F-67); no auction; direction accelerating.
- Local permission for data centers: Ohio (F-68), the NBER paper (F-57) and the week's votes (F-54); regime stays pricing, because neither cancelled capacity above a tenth nor a large state's pause is shown.
- Nvidia position as central supplier: the act in force (F-62), the reported pause (F-66), Huawei (F-89), the share price (F-90) and swaps (F-74); regime dominant, contested.
- Agent oversight coverage: auditors (F-09), 72-hour reporting (F-52), the declarations (F-85), ProjectDiscovery (F-07), data removal (F-01) and automated approval (F-55); regime stays partial disclosure, since no coverage percentage is published.
- Productivity and labor share: no release; the minutes as context (F-59).
- Entry-level technical hiring: no reading; job cuts that employers ascribe to AI as adjacent (F-70).
- Post-quantum migration deadlines: NIST (F-14, change type acceleration), the agencies (F-13, F-16), NCSC (F-15), IOSCO (F-19), Australia (F-20), India (F-23), Apple (F-24), OpenSSH (F-21) and Ethereum (F-17). Regime stays dated guidance: NIST's dates bind federal use, and nothing read makes them enforceable on regulated firms outside government; India's order is enforceable, but it asks for larger classical keys and India is not in the row's measure.
- Humanoid deployment: AgiBot's kiosks (F-44), Hyundai (F-46), South Korea's guide (F-42), China's rule (F-43) and Counterpoint's split as background (F-95); direction steady; regime KPI-gated fleets.
- No regime changed, and no row was added or removed.

## Tests coming due

- No calendar entry falls due within four weeks of this edition (by 2027-01-30).
- Next: M-04 on 2027-02-07, no new count of its 948 flaws; W-03 on 2027-02-14, no reading that meets it, with the theft of code (F-72) short of the theft of weights; W-12 on 2027-02-26, its price half settled against (F-39) and its loss half open (F-41).
- Dated events within four weeks that readings depend on: Ethereum's pause of automatic slashing (2027-01-07); China's rare-earth pause and the US Affiliates Rule suspension, which both formally end on 2027-01-10; the Coweta referendum (2027-01-12); December CPI (2027-01-13), the first reading of that leg of M-07; Colorado's rules (2027-01-14); Apple's rule on P-256 authorities (2027-01-15); Coinbase's bitcoin migration (2027-01-19); the EU Machinery Regulation and the drafting report on the US contractor rule (2027-01-20); the hearing in Amazon v. Perplexity (2027-01-22); the FOMC meeting (2027-01-26 to 27), which decides the Fed row's regime; the Quantum Advantage Tracker's six-month reading (2027-01-30); and Microsoft's post-quantum roadmap (late January). Just after: the accord's minimum safety standards (2027-01-31).

## Background changes

- B-01 The Hopper licensing deadlock with China: updated, with the act in force (F-62), the reported pause of permitted chips (F-66) and Huawei (F-89).
- B-02 Offshore compute and the remote-access gap: updated, with a milestone for the act and its remote-access rule due by early March (F-62), and the cut in Chinese server orders (F-64).
- B-03 GPU-backed neocloud debt: updated, with CoreWeave's year-end prices (F-74).
- B-04 Suppliers financing and owning the labs: updated, with Oracle as the reported borrower of Broadcom's loan (F-77), OpenAI's cash burn (F-78), Anthropic's close (F-73) and Nscale (F-91).
- B-05 Hyperscalers move from self-funding to outside funding: updated, with their share of investment-grade issuance (F-76) and the minutes (F-60).
- B-06 The AI memory squeeze: updated, with TrendForce's ranges (F-64) and the Bank of Japan (F-65).
- B-07 Data-center load and the price of power capacity: updated, with a milestone for the December auction (2026-12-26/F-80) and the Texas and Ohio rules (F-67, F-68).
- B-08 Organized local opposition to data centers: updated, with milestones for New York (2026-12-26/F-73) and Ohio (F-68), the NBER paper (F-57) and the week's votes (F-54).
- B-09 The post-quantum policy clock: retired. Its end condition, a disallowance date other than 2035 from NIST, the NSA or the NCSC, was met on 2026-12-30 (F-14).
- B-10 Reasoning traces stop being a reliable window: updated, with Grok 5 (F-03) and misbehavior left out of reasoning (F-10).
- B-11 Admission rails for agent commerce: updated, with the four banks' terms (F-35), Forter (F-28), South Korea (F-81) and the FCA (F-80).
- B-12 State incident-disclosure law for frontier labs: updated, with milestones for the four-state suit (2026-12-19/F-59) and the New York and Illinois laws (F-52), the declarations (F-85) and China's draft (F-51).
- B-13 The accelerated post-quantum timetable: added in B-09's place, because M-11, W-11 and a table row rest on what follows from NIST's new dates (F-14, F-13, F-20, F-15).

## Continuing shifts

- M-01: wording and shared context again moved behavior with the model unchanged.
- M-02: hidden computation spreads to a third developer while coverage stays undisclosed.
- M-04: machine checks get cheap, and the meaning of the statements stays the scarce part.
- M-05: cost follows effort and metering more than list price.
- M-06: banks hold their line, and regulators begin to write terms for agents.
- M-07: the Fed's own minutes carry the build-out's price pressure, and yields rose with chip stocks down.
- M-08: one more link between supplier, landlord and lab is named, while equity and swaps hold.
- M-09: permission and power become standing terms in state law.
- M-10: certification still stops short of a policy that keeps learning.
- M-12: limits on released models spread to cryptography and not to AI research.
