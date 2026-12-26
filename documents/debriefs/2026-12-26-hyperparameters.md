# Hyper-parameter debrief: 2026-12-26, first run against second run

Written by the session that built the changes and ran the first run, so it is not neutral about them. The blind readers'
verdicts are reported as given. Each finding is marked **shown** (a log or file shows it), **likely** or **unknown**. One
run of each kind cannot separate the settings from each other or from chance.

## The two runs

| Measure | First run | Second run |
|---|---|---|
| Cost, omp's list prices | about $17 | about $114 |
| Minutes, phases A, B, C, D | 92, 17, 12, 10 (131) | 31, 16, 28, 17 (92) |
| Facts | 162 | 131 |
| Read in full, after verification | 40 (25%) | 83 (63%) |
| Corrected in a fact, figure, quotation or heading | 42 (26%) | 27 (21%) |
| Signals whose facts meet the evidence standard | 2 of 5 | 5 of 5 |
| Other briefing's developments found unaided | 4 of 39 lines | 4 of 20 lines |
| Claims revised | 2 | 5 |
| Context compactions | 176 | 1 |
| Orchestrator's largest context | about 299,000 tokens | about 128,000 tokens |
| Spoken words | 7,516 | 7,793 |

The first run's orchestrator context includes its long repair work. The coverage lines were split differently in the two
runs, so their shares do not compare well.

## Blind readers

Three fresh sessions read both editions without knowing which was which, two of them in the opposite order. All three chose the
second run: Opus 5.6 at about 65 percent confidence, GPT-6 Luna at about 70, and Sonnet 5.6 at about 60. They agreed on why:

- The second is better on causes, caveats, and links from technology to finance and policy.
- The first is easier to follow by ear, by all three scores, and its side-by-side reading of the banks' agent terms was
  praised by all three.
- The second leans on the model's internal terms ("the model had banks shedding this risk"), and is too dense in places.

## Setting by setting

| Setting | What moved | How sure | Verdict |
|---|---|---|---|
| Phase A: Haiku to Sonnet | Full reads 25% to 63%; phase A 92 to 31 minutes; no worker lost its thread | Likely the main cause; no compactions is shown | Keep |
| Phase B: Haiku to Opus | Caught a denied lockout, a misdated quotation and terms of a law not yet passed; about $41 | Catches shown; whether Sonnet or a second vendor would catch them unknown | Adjust: cheaper verifiers, Opus lead |
| Phase agents and one prompt file each | Every session on its set model; no improvised assignments | Shown | Keep |
| Full state files for workers | Each worker's context reached 353,000 to 628,000 tokens, which is most of phase A's $45 | Cost shown; benefit unknown | Test smaller packs (plan item 5) |
| `check-draft` and resumes | All drafts complete; it was never needed to send one back | Shown | Keep, run it early too |
| `merge-drafts`, `merge-verdicts` | No merge scripts written; the orchestrator's context fell by more than half | Shown | Keep |
| `check-quotes` | False alarms in most sessions; found no real error | Shown | Fix or drop |
| Checklist | 50 of 60 entries gave facts, 9 nothing new, 1 not opened; one entry set off a safety refusal | Shown; that it improved coverage is unknown | Keep, change the cryptanalysis entries |
| Evidence standard | All five signals meet it, and one full read changed a claim after the model was finished | Shown | Keep, apply it earlier |
| Three-session phase C with the ledger | Dossiers restored counter-evidence on five claims; phase C went from 12 to 28 minutes | Shown | Keep, with a brake on revisions |
| Edition check | 18 differences corrected, mostly lost caveats | Shown | Keep |
| Short reports to the orchestrator | Its context fell to 128,000 tokens and it cost about $2 | Shown | Keep |

## What the comparison found wrong with the second run

- **Too many revisions.** Judged against phase C's own rules, two of five were sound (M-02, M-05), M-09 half so, M-11
  marginal and M-12 premature. Better reading may make every week look like news: the older evidence in a dossier lent
  M-12's new leg a persistence it had not earned.
- **A source opened and wrongly passed over.** Wells Fargo's agreement was in the cache with its agent clause, and was
  recorded as unchanged. The model then said that none of four banks let agents pay. The first run made it a signal.
- **A rule with a hole.** Two facts cited for M-05's revision were read only in passages and never listed under the evidence
  standard; `check-standard` cannot see an omission.
- **A dossier that hid a test reading.** Only the latest six readings are shown, so an older one against M-06 was not.
- **A gap in a central topic.** The attack papers behind M-11 and W-11 were not read, after a safety refusal.
- **Two small errors in the published text**, and wording on the banks that was too strong. All three were corrected before
  release, and the statement in the model with them. The edition check had missed them.

About 84 facts were found only by the first run and 72 only by the second. Two runs of the same week share only about half
of what they find, so one run's silence is weak evidence that nothing happened.

## Confounders

Pages changed between morning and midday, and one, the President's stated intention to sign the export bill, was already public
when the first run missed it. The ledger and prompts carry lessons from the first run. The builder of the changes
wrote this comparison.

## Cheapest tests of the important unknowns

1. **Is Opus needed for verification?** Next week give two of the seven slices to both Sonnet and Opus and compare verdicts.
2. **Do workers need the full state files?** Run two of the seven workers from extracts and compare their full reads and cost.
3. **Does the checklist find more?** Mark each fact as from the checklist or from free search, and count which reach signals.
