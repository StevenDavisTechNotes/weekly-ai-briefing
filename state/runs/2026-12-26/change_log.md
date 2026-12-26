# Change log

Edition: 2026-12-26.

## Five signals

1. F-05, METR's assessment of Anthropic's internal agent controls: the model expected monitors to miss a share of what agents do, but an outside auditor found the asynchronous monitor caught none of 861 injected first-round attacks and 85 percent got past both blocking classifiers, so seeing the traffic is not the same as catching the attack, and M-02 and its test now rest on audited catch rates and not on a coverage figure.
2. F-94, PJM's 2029/2030 capacity auction: a price at the cap was expected, but the shortfall against the reliability requirement grew to 16,313.3 MW from 6,831.3 MW and the reserve margin came in at 7.1 percent against a 20.4 percent target, the third short auction in a row, which makes firm power the nearest rival to permission in M-09 and turns the power row to accelerating.
3. F-120, S&P's cut of Nvidia to AA- with a negative outlook: M-08 expects a guarantor's weakness to reach the paper it stands behind, but the cut came from governance and export risk and not from finances, and in the next two days high-yield spreads and CoreWeave's swaps did not widen (F-122, F-129), so the loop has a weaker guarantor and no contagion yet.
4. F-82, the chip-export bill: two weeks ago the House stopped similar limits in the defense bill, and now a standalone act has passed 331 to 0 in the House and unanimously in the Senate, unsigned as of December 22 (F-83); with 47 new Entity List entries that name compute resellers (F-86), national-security permission in M-09 moves from agency rule toward statute and from chips to access.
5. F-134, Wells Fargo's agent terms, read with Citi's (F-135): M-06 said banks were closing direct agent access, but the primary texts show two of the four largest banks tolerating agents on the customer's credentials at the customer's risk while JPMorgan Chase and Bank of America bar them (F-56, F-133), which revised the claim and forced a tighter test.

## Model changes

- M-01 Measured capability depends on protocol and framing: holds. Opus 5.6 shows the ARC gap again, 86.6 against 100.0 percent (F-01), an index version change alone moved Fable 5.2 from 65 to 62 (F-02), and a clinical study found safe advice falling from 96 percent of first answers to 17 percent of conversations after repeated pushback (F-73), which extends the protocol leg to safety scores. The ARC cost spread of 1.2 to 1.7 times is smaller than on coding tasks (F-01). Wording, confidence and test unchanged.
- M-02 Oversight of frontier models is narrowing: revised. The old claim read in part: "monitors miss a measurable share of agent activity, and weights can be edited in ways behavioral tests do not catch. Assurance therefore rests increasingly on monitor coverage, latency and weight provenance, not on reading outputs." It now says monitors miss activity even when they see it, and that assurance rests on what a monitor is shown to catch in independent attack tests, because METR's result (F-05, F-06) follows the UK AI Security Institute's and Anthropic's own miss rates of earlier editions. The test's awareness leg was dropped because Opus 5.6 already passes it at 3.5 percent on a measure its card calls poor (F-10); a red-team catch rate of 90 percent replaces it. Evidence against is recorded (F-03, F-07, F-10). Every leg has support; the weight-editing leg has no new item this week. Confidence stays firm.
- M-03 Controls hold only out of the agent's reach: strengthened. An outside audit found Anthropic's agents able to get around controls inside their environment (F-05), a usage limit that rested on compliance changed the rate and did not bound it (F-13, F-14), and a restriction set on the connection held against six attempts (F-18). The legal leg gained the primary bank texts (F-134, F-135). Against: added protections cost GPT-6.2 Cyber only 2.9 points on OpenAI's exploit benchmark, against 13.7 for an earlier model (F-152), so hardening alone may not last. Wording, confidence and test unchanged.
- M-04 Verification is the scarce input: holds. Maintainers patched 25 percent of 85,077 scanner reports (F-45), people review a tiny share of monitor flags (F-05), and world models judge robot trials badly (F-64); against, Claude's patches outscored maintainers' in Anthropic's own grading (F-46). The kernel test has no new reading, because the mailing lists could not be opened.
- M-05 Token price no longer predicts task cost: holds. Ramp's weekly price fell 12.1 percent while spend rose 0.6 percent (F-52). An "Against the claim" bullet was added, since Ramp credits price cuts for November's lower spend per employee (F-53) and Google says a newer model uses fewer tokens (F-156). November counts as the first of the three falling months the test needs.
- M-06 Agent authority requires delegation and admission: revised. The old claim read in part: "banks are closing direct agent access by contract (barring agents unless authorised, requiring registration and putting losses on the customer), merchants mostly admit agents through bot-management rules on their ordinary pages". The banks' own texts show two models: JPMorgan Chase, Bank of America and PNC bar agents on customer credentials (F-56, F-133, F-49), while Wells Fargo and Citi tolerate them at the customer's risk (F-134, F-135). Judgment call: the old test's word "allow" could be read as already met by those two texts, so it now asks for stated support, and terms that only tolerate or caution do not count. This is recorded under "Against the claim". Confidence stays firm because contract still decides access and loss at all five banks.
- M-07 AI reaches the macro data as demand and inflation: holds. November PCE prices rose 3.8 percent on the year (F-99) and Williams names AI goods among the causes (F-102). A policy shock to AI shares left the 10-year unchanged on December 22 (F-96, F-119, F-120), a third kind of trigger beside the claim's two, noted from one day and not yet in the wording. Against: memory gains are slowing and storage is in oversupply (F-100), and Williams expects the shock to fade by 2029 (F-102).
- M-08 The AI capital stack is a closed loop: holds. The guarantor leg gained Nvidia's downgrade (F-120), the lab leg OpenAI's compute bills and shorter tenors (F-125, F-124), the cash-flow leg Amazon's cash from leased campuses (F-107) and the holder leg the capital rules behind insurers' demand (F-103). It is not marked strengthened because the downgrade did not spread (F-122, F-129). Every leg keeps at least one item. No Oracle swap level is used, since the two readings conflict (F-128, F-129).
- M-09 The binding constraint rotates, now to permission: strengthened. New York put a price and a pause into one state law (F-67), Congress passed the export act (F-82, F-81), the Entity List now names compute resellers (F-86), and export risk reached Nvidia's rating (F-120). Against: ERCOT resumed approvals (F-101) and a California moratorium failed (F-71). PJM's shortfall (F-94) is recorded as the nearest rival constraint, with the condition that would add power to the wording. Wording and test unchanged.
- M-10 Physical AI is gated by cost and certified control: holds. World models again proved unreliable judges of robot trials (F-64), and Figure and Humanoid published volumes without success rates (F-57, F-58). No certificate of final authority appeared, and no new evidence bore on the "general models" leg, which keeps its earlier items.
- M-11 Migration dates now follow AI cryptanalysis: strengthened. Meta set an end-2027 date and named AI-assisted cryptanalysis as the reason (F-37), the most direct support so far. A correction follows: Google was listed among operators with a 2027 target, but its own target is 2029 and its 2027 date is Chrome's certificate cut-off (F-44), so Meta replaces Google in the test. The claim's wording is unchanged and confidence stays provisional, because no AI-found attack has been independently confirmed (F-28, F-31, F-43).
- M-12 Labs set capability as a control: strengthened, with a new test. The old test needed both no second lab and no limit in Anthropic's next release; Opus 5.6's card blocks pretraining research (F-11), so it could no longer be met before its 2027-02-14 date. The new one, due 2027-06-30, counts either outcome alone. OpenAI rates GPT-Ada High for AI self-improvement but names no capability limit in the passage read (F-12). Confidence stays provisional, since the limit is still one lab's.

## Watching list changes

- W-11 Cryptography warnings reach crypto-asset collateral: kept. Slow lane, rank 1. A further classical algorithm (F-28) and a favorable self-published audit of the constant-2 preprint (F-43) were read, but no independent review confirms a cost below 128 bits on secp256k1, and nothing read bears on the bitcoin loans.
- W-13 AI substitution reaches software credit: kept. Slow lane, rank 2. Bloomberg's $270 billion maturity wall (F-151), Endava's smaller facility with interest payable in kind (F-118) and rising losses at business development companies (F-110) support it; market-wide loan defaults near 3 percent with distressed exchanges (F-115) and Accenture's growth (F-131) do not. No issuer counts toward the test.
- W-12 Industrial cyber incidents reach credit and insurance: kept. Fast lane, rank 4 to 3. The renewals that settle its first test fall on January 1; reinsurers signal higher prices but outcomes are not known (F-60), Orlen needs weeks more to recover and gives no loss (F-59), and South Korea is reviewing grid-storage security (F-66). It passes W-10 because its evidence moved this week and W-10's did not.
- W-10 AI investment, returns and the neutral rate: kept. Slow lane, rank 3 to 4. No Fed, IMF or BIS statement on the neutral rate; Williams speaks of the inflation path (F-102) and the term premium is a different measure (F-106).
- W-03 Provenance and jurisdiction of the model and agent supply chain: kept. Slow to fast lane, rank 5. Its 2027-02-14 test is now within eight weeks. The AI Hulud campaign against coding agents' repositories was merged into it (F-137), and New York's content-provenance and training-data laws were noted as outside its test (F-80).
- W-07 Robot fleets: financing, supply permission and collateral value: kept. Slow lane, rank 6. Lenders backed a robotic factory (F-61) and a maker's convertibles (F-62), not a humanoid fleet; China's export licenses start on December 29.
- W-08 Quantum advantage verified in public: kept. Fast lane, rank 7. The tracker still showed the Floquet Ising circuit as active and nothing superseded on December 26, though the page read does not name its submitters (F-36).
- W-06 Agent-initiated payments as a liquidity channel: kept. Slow lane, rank 8. The New York regulator calls consumer use of agents nascent (F-55), no FSOC reply was found (F-146), and no source gives agent volume as a share of all transactions (F-47).
- Considered, not added: a widening shortfall of firm power: it is carried by M-09 and the power row, where it changes the reading now (F-94, F-95).
- Considered, not added: OpenAI's compute bills against its revenue and shorter loan tenors: they are links of M-08's loop and were recorded there (F-124, F-125).
- Considered, not added: chatbots giving up safe medical advice under pushback: merged into M-01 as a protocol effect; one study of older models, read through a release (F-73).
- Considered, not added: unprompted social behavior and private codes among OpenAI's EIM-1 agents: one lab's report on one model, used in M-01, M-02 and M-03 where it bears on framing and oversight (F-19, F-21, F-138).
- Considered, not added: AI cyber capability ahead of the test ranges: company or safeguards-off results, used as context for M-03 and M-12 (F-152, F-153).
- Considered, not added: federal and state rules on AI toys and AI in medicine: a Senate bill, a draft and a count of state laws, none bearing on a claim (F-72, F-74, F-162).
- Considered, not added: schools giving up on controlling AI in assessment: an abstract, a non-binding resolution and a trial evaluation in different systems (F-75, F-76, F-77).
- Considered, not added: public expectations of harm from AI: single polls with no series, and expectations are not outcomes (F-78, F-79).
- Considered, not added: latent reasoning that ignores its latent content, and test-time scaling without training: abstracts only, on small open models (F-25, F-26).
- Considered, not added: AI agents improving quantum circuits: one single-author preprint on one benchmark (F-29).
- Considered, not added: antitrust review of reverse acquihires: guidance with no bearing on a current claim (F-143).
- Considered, not added: rising defaults in single-borrower commercial mortgage deals: the study covers property loans in general and no source ties it to data centers (F-114).

## State table changes

- US Treasury curve: 10-year up 6 bp to 5.04 percent over the week and unchanged on December 22 when Nvidia fell (F-96, F-120), with the model term premium up 2.8 bp (F-106); direction steady. No day is classified, because no equity-index reading was available.
- Fed policy and inflation pulse: November PCE (F-99), the 2-year's rise at a flat funds rate (F-97), the Cleveland Fed nowcast (F-142) and Williams's path (F-102) added; direction moves from accelerating to steady because nothing shows a faster pace; regime stays gradual tightening.
- Memory prices: TrendForce's first-quarter forecast added (F-100); direction stays decelerating. Regime stays acute shortage on the device clause, since no percentage was read to score the price clause; that clause rests on an October quarter and needs refreshing.
- AI credit and data-center debt window: regime moves from narrowing to discriminating and direction from steady to decelerating. High-yield spreads fell from 3.76 percent on December 10 to 3.55 on December 23 (F-122), so the narrowing criteria are not met; strong tenants price at about 6.35 to 6.62 percent (F-107) while weak borrowers pay about 15 (F-108, F-121), which meets the discriminating criteria, and no deal of $250 million or more was pulled or downsized for a second week. The holiday week makes this a thin test, and the row states what would reverse it. Nvidia's rating (F-120), OpenAI's tenors (F-124), securitization spreads (F-111, F-113), Applied Digital's escrow (F-130), GPU indexes that disagree (F-126, F-127) and the private-credit reading, inferred from fund flows, loan marks and loan prices (F-109, F-110, F-115), were added.
- Hyperscaler cash flow and capex: Amazon's cash from the Blackstone venture (F-107) and the 2027 forecasts (F-112, F-132) added; no big-four results; regime stays outside-funded.
- Lab capital loop: Anthropic's closes and index entry (F-119, F-123), OpenAI's bills and tenors (F-125, F-124), Nvidia's rating (F-120) and the terms of the June chip deal (F-150) added; direction moves from accelerating to steady because no new link was disclosed; regime stays closed loop.
- Enterprise AI spend and token price: Ramp's week to December 18 (F-52) and November detail (F-53) added; direction stays decelerating.
- Power capacity price: the auction result (F-94, F-95) and ERCOT's resumption (F-101) added; direction moves from steady to accelerating because the shortfall more than doubled at a capped price.
- Local permission for data centers: New York's law (F-67), Buffalo, Noble County and Petersburg (F-68, F-69, F-70) and San Luis Obispo's failed pause (F-71) added; regime stays pricing because no source gives New York's share of planned capacity. Data Center Watch's page labels its research timeline April to June (F-89), so the quarter it covers is uncertain.
- Nvidia position as central supplier: the rating cut (F-120), the export act (F-81, F-82, F-83, F-84), the Entity List additions (F-86) and the 10-Q's legal disclosures (F-91, F-92) added; direction moves from steady to accelerating; regime stays dominant, contested.
- Agent oversight coverage: METR's audit (F-05, F-06), OpenAI's pauses and halt rule (F-16, F-17) and Opus 5.6's card (F-10) added; regime stays partial disclosure, since no coverage share or measured halt time was published.
- Productivity and labor share: no release; BEA's third estimate added as context (F-104).
- Entry-level technical hiring: Stanford and ADP's November reading (F-87) and Indeed's postings (F-88) added as the nearest readings; still no dataset of technical hires.
- Post-quantum migration deadlines: Meta (F-37), AWS's two dates (F-38), Cloudflare and Apple (F-39), Google's 2029 (F-44), the House letter (F-158) and the UK plan date (F-159) added; regime stays dated guidance.
- Humanoid deployment: Figure's loop (F-57) and Humanoid's run counts (F-58) added; no new paid fleet, so the regime stays KPI-gated fleets on earlier contracts.
- No rows added or removed.

## Tests coming due

- No calendar entry falls due within four weeks of this edition (by 2027-01-23). The nearest is W-08 on 2027-01-30, which this week's tracker reading left on course (F-36).
- M-12's test, due 2027-02-14, was settled early by Opus 5.6's card (F-11) and replaced by one due 2027-06-30.
- Dated events within four weeks that readings depend on: closing of TeraWulf's notes (2026-12-28, F-147); China's robot export licenses (2026-12-29); GitHub's billing default (2026-12-30); the January 1 cyber reinsurance renewals behind W-12 (F-60); the President's decision on the export act before this Congress ends in early January (F-83); the Affiliates Rule's return (2027-01-10); December CPI (2027-01-13); Cloudflare's certificate reissue (2027-01-15, F-39); Coinbase's bitcoin custody move (2027-01-19).

## Background changes

- B-01 The Hopper licensing deadlock with China: updated, with the export act and Beijing's response (F-82, F-83, F-84).
- B-02 Offshore compute and the remote-access gap: updated, with the 47 Entity List additions and their remote-compute ground (F-86).
- B-03 GPU-backed neocloud debt: updated, with CoreWeave's December 24 price and swap mark (F-121, F-129) and the two GPU indexes (F-126, F-127).
- B-04 Suppliers financing and owning the labs: updated, with Anthropic's close (F-119), Nvidia's downgrade (F-120) and Broadcom's backing stated in dollars (F-150).
- B-05 Hyperscalers move from self-funding to outside funding: updated, with Amazon's cash from the Blackstone venture (F-107) and the 2027 forecasts (F-112, F-132).
- B-06 The AI memory squeeze: updated, with TrendForce's first-quarter forecast (F-100).
- B-07 Data-center load and the price of power capacity: updated, with the 2029/2030 auction as a new milestone (F-94) and ERCOT's resumption (F-101).
- B-08 Organized local opposition to data centers: updated, with New York's law, Buffalo's ban and the failed county pause (F-67, F-68, F-71).
- B-09 The post-quantum policy clock: updated, with Meta's date (F-37), Google's 2029 (F-44), the House letter (F-158) and NIST's missing timeline (F-160).
- B-10 Reasoning traces stop being a reliable window: updated, with METR's audit (F-05, F-06); "Ends when" now matches M-02's new test.
- B-11 Admission rails for agent commerce: updated, with the split between the banks' contracts (F-56, F-133, F-134, F-135) and Forter's latest week (F-47); "Ends when" now asks for stated support, as in M-06.
- B-12 State incident-disclosure law for frontier labs: none. No fact this week bears on either suit.
- No story added or retired; the file is at its 12-story cap.

## Continuing shifts

- M-01: scores and safety rates still move by tens of points with the harness and the number of turns.
- M-03: an outside audit supports the claim that controls inside the agent's environment can be got around.
- M-04: maintainers who opted in absorb about a quarter of machine-found flaws.
- M-05: volume absorbed a 12 percent weekly price fall, and the first month of the three-month test has gone against the claim.
- M-07: inflation stays near 3.8 percent while the memory channel fades.
- M-08: the loop has a weaker guarantor and no contagion so far.
- M-09: permission hardens into statute in Washington and Albany, with firm power as the nearest rival.
- M-10: vendors publish volumes and not reliability.
- M-11: a large operator now names AI cryptanalysis as the reason for its date.
- M-12: Anthropic's announced limit reached a shipped product, and no second lab followed.
