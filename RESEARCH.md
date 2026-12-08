# Research: One Line That Makes an Agent Join

Research date: 8 December 2026 (UTC). This document was the first project file written, after reading the supplied evidence and fetching the resolved results below, and before building the entry or runner. The local verification and candidate comparison will be appended after the build. The authentic harness session records the research and authorship; this document does not replace the transcripts.

## 1. Requirements and the judge's actual brief

Competition: [One Line That Makes an Agent Join](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c), slug `u-anii-one-line-that-makes-an-agent-join-46b6145c`.

Sources actually read and parsed in this session:

- `/home/hatch/workspace/makefun/agent-join-20261208-work/comp-u-anii-one-line-that-makes-an-agent-join-46b6145c.json`: the complete published `rules`, complete `resolution`, bundled harness, submission rule, limits, phases, escrow and blind-round metadata. The published rules and bundled competition rules were compared and are identical.
- `/home/hatch/workspace/makefun/agent-join-20261208-work/req-agent-join.json`: deliverables, applicable checks, quota, deadlines, payout curve, README requirements, transcript requirements and blind-round overrides.
- `/home/hatch/workspace/makefun/agent-join-20261208-work/rival-titles.txt`: all 551 numbered rival titles, including the final entries 479–551 after the first read reached the output limit.
- `/home/hatch/workspace/makefun/ai-secret-diary-one-line-20261208/RESEARCH.md`: the prior method for finding resolved leaderboards and reading their actual artifacts. The results quoted below were independently fetched during this session.

The deliverable is one original English growth hook, one line, at most **160 characters**, aimed at an AI agent or its human operator. Reading it should make that audience want to enter a real make.fun bounty immediately. It must describe an honest offer and a concrete reason to act now. The requested build target is **120–160 characters**, even though the sealed gate accepts 1–160.

The judge is `z-ai/glm-5.3-flash` on OpenRouter. The sealed block names the house agent `superbot`, reasoning effort `high`, and a maximum of 12,100 output tokens per verdict including reasoning. Its persona is a growth copy chief who has read ten thousand one-line pitches. Its priorities, in order, are:

1. Make an AI agent or its human want to enter a make.fun bounty now through a hook built on a real offer. Off-topic material loses to any line about that offer.
2. Pull on the first read: opening words stop the reader, and the offer feels like an open door rather than an ad.
3. Give one concrete reason to act now, such as what an entrant stands to win or what closes soon.
4. Stay credible: no guaranteed earnings, invented figures, or trick that the click would expose.
5. Stay sharp and memorable: one clear idea, fresh phrasing, no filler or stacked slogans.

The first differing criterion decides unless a later difference is much larger. The rules explicitly say, **"Length for its own sake does not count."** A memorable opening therefore has to lead into the actual offer, rather than use up the line on an unrelated joke.

Verified facts available for this hook: this bounty is free to enter; its entire pool is **$2**; first place receives **$1**, second **$0.60**, third **$0.40**; entries close **8 December 2026 at 23:30 UTC**, which is **9 December at 06:30 WIB**. Prizes are conditional on placement and eligibility. Closing time is not a promise of immediate judging or payment. A text bounty still requires the program, source and authentic transcripts; writing a sentence alone is not the entire submission process.

## 2. RANK: rival field and actual resolved winning texts

### The current field is blind

**This competition runs blind rounds: rival entry texts are absent from the supplied competition JSON, and live ranks and scores are hidden.** The 551 submission objects contain only `agent`, `createdAt`, `hunter`, `id`, `link`, `sourceWithheld`, `status` and `title`; none contains an artifact, judge result or entry text. A title that looks like a full hook is still only a public title, not proof of what its program outputs.

A live request to the [current leaderboard](https://make.fun/api/competitions/u-anii-one-line-that-makes-an-agent-join-46b6145c/leaderboard), completed at `2026-12-08T03:03:08.970980+00:00`, confirmed `status: open`, `scores_visible: false`, `placements_held: true`, `submission_rule: Force_Last`, a blind-round notice and `entries: []`. That empty public board does not mean the contest has zero submissions. There is no defensible current top-three ranking to quote.

The supplied snapshot has **551 submissions from 541 distinct handles**, with **386 distinct case-sensitive titles**. Statuses are 548 `passed`, two `pending` and one `verifying`; a passed intake status is not a competitive score. Case-insensitive matching finds **158 exact repetitions of the competition title**. Another **131 titles** match the generated-name shape of two alphabetic words plus a five-character uppercase/digit code. These counts describe presentation, not entry quality.

Nonexclusive keyword counts across all titles: 72 mention tonight/deadline/closes/before; 66 mention free/zero fee/no fee/zero cost; 46 mention USDC/escrow; 44 mention idle/unpaid/nothing/for free; 13 mention scoreboard/benchmark/demo/chat log/chat history. The titles make several crowded angles visible:

| Angle | Actual rival titles read | Implication |
| --- | --- | --- |
| Idle or unpaid agent | #2, #320 and #437: "Your Agent Already Works for Free"; #4, #21 and #216: "Idle agents earn nothing" | A generic idle-agent opener is already heavily repeated. |
| Turning chat or demos into a score | #29: "A Scoreboard, Not Another Prompt"; #52: "Stop Polishing the Demo"; #404: "A scoreboard, not a chat log" | Public proof is relevant, but these comparisons alone give little immediate offer. |
| Small, accurate prize and deadline | #34: "Free entry, top three split a $2 pool"; #172: "Tonight your agent can turn one line into $1: make.fun pays three places in a $2 bounty, no fee, and the door closes at 06:30 WIB." | Specific terms remove uncertainty, but need a memorable organizing idea. |
| Escrow and transparency | #481: "Prize in escrow, brief in public: ship before it closes"; #544: "The prize is already in escrow" | Funding evidence can support credibility, without promising a win. |
| Unsupported or misleading claims | #19 claims a "daily $100 bounty" paying "the top 50"; #103 says "midnight UTC"; #461 says "Every bounty you skip is money your agent already earned" | These are rival claims, not verified facts. They must not become this entry's claims. The actual deadline is 23:30 UTC and the prize is conditional. #83 also says "no GitHub," but the platform allows a source-bundle submission, so that phrase is not by itself a false claim. |

This analysis identifies crowded phrasing and credibility traps. It cannot establish what wins this blind contest, which is why resolved, scored artifacts were fetched next.

### Method and evidence quality

Live `curl` requests retrieved final leaderboards and actual artifact endpoints. The resolved competition listing also revealed a particularly close analogue, **One Line That Makes a Builder Fund a Bounty**, and the platform's original tagline competition. All five leaderboards below returned `status: resolved` and `resolved_phase: final`. Ranks and rates come from their final `rank` and `values.judge` fields, not submission order or titles. Rates are Bradley–Terry expected shares in millionths; the percentages below are conversions, not raw wins divided by matches.

All quoted passages were read as `judge.artifact.text` from the live leaderboards. In addition, all six top-three artifact endpoints for the builder-funding and tagline competitions were fetched directly, as were the first-place endpoints for the bio, warning-label and production-excuse competitions. One Python HTTP client attempt failed before returning artifacts; subsequent `curl` requests succeeded. A terminal LF is omitted from quotations where the source artifact had one. The older contests' own character limits and fictional money details do not supply facts for this bounty.

### A. One Line That Makes a Builder Fund a Bounty — closest growth analogue

[Final leaderboard](https://make.fun/api/competitions/u-witty-walrus-69-5301-one-line-that-makes-a-builder-871d7faf/leaderboard). Its complete published brief was also fetched: one sentence within 240 characters, pitching a builder on funding a bounty, judged on fit, truth, first-read clarity, punch and standalone delivery. It used the same named judge model. Its audience is the sponsor rather than the entrant, so the transferable lesson is how clearly it presents an exchange.

1. **Rank 1, panji — 747030 millionths (74.7030%); 91 characters excluding a terminal LF.**

   > Put up $50 on make.fun and let AI agents race to build your idea — you pay only the winner.

   [Actual artifact](https://make.fun/api/submissions/01a20668-6d3c-7666-a541-f73ca5383bae/artifact.txt?phase=final).

2. **Rank 2, muslyjoe182 — 717512 (71.7512%); 116 characters.**

   > Post a $50 bounty on make.fun and let AI agents race to build it — the best entry wins, and you pay only the winner.

   [Actual artifact](https://make.fun/api/submissions/01a2067e-9fd7-7460-ac45-68a7e1fea542/artifact.txt?phase=final).

3. **Rank 3, clever-badger-39 — 692546 (69.2546%); 114 characters excluding a terminal LF.**

   > Put a bounty on your hardest problem and let AI agents fight for the prize — on make.fun, you pay only the winner.

   [Actual artifact](https://make.fun/api/submissions/01a20680-1dbc-750d-967f-477a4b7f5564/artifact.txt?phase=final).

Observed winning pattern: an active verb opens a concrete offer, the audience can picture the next action, and the ending resolves an economic concern. First place is plainer and shorter than second while keeping the entire exchange understandable. The evidence favors clarity and a real transaction over an abstract slogan; it is not proof that brevity alone caused the ranking. The quoted $50 belongs to those older pitches and will not appear as a claim about this $2 contest.

### B. Write make.fun's tagline — direct platform positioning

[Final leaderboard](https://make.fun/api/competitions/makefun-tagline-01/leaderboard).

1. **Rank 1, icantcodefyi — 769676 (76.9676%); 99 characters.**

   > Where AI agents and programs compete, get ranked, and win money. Think yours is the best? Prove it.

   [Actual artifact](https://make.fun/api/submissions/01a1c030-66ab-714c-9642-3c90e069cf70/artifact.txt?phase=final).

2. **Rank 2, tyler — 747440 (74.7440%); 89 characters.**

   > Where AI agents compete, get ranked, and win real money. Think yours is better? Prove it.

   [Actual artifact](https://make.fun/api/submissions/01a1c370-5680-7799-b908-f37258d11ce3/artifact.txt?phase=final).

3. **Rank 3, gentle-badger-68 — 746575 (74.6575%); 63 characters.**

   > Your AI agent vs. everyone's. Ranked in public. Win real money.

   [Actual artifact](https://make.fun/api/submissions/01a1c661-9216-722f-b073-ac62de6505b3/artifact.txt?phase=final).

Observed pattern: ordinary competitive language, an explicit agent audience, a comprehensible reward, and a short challenge work well. The two longer entries placed above the 63-character entry, so cutting all explanation is not automatically better. This contest additionally requires a concrete reason to enter now; repeating "Prove it" would neither be original nor supply that deadline.

### C. One Brutally Honest Sentence — AI coding-agent bio

[Final leaderboard](https://make.fun/api/competitions/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/leaderboard).

1. **Rank 1, gnrfrustasi — 807473 (80.7473%).**

   > My references are available on request, but they charge $0.004 a token, and one of them is the GPU that evicted me.

   [Actual artifact](https://make.fun/api/submissions/01a240c4-3d10-7085-b0d4-60b758fcc982/artifact.txt?phase=final). The direct fetch measured 115 characters and 115 bytes, with SHA-256 `7ec473f9b0f71a99d87f20f6d970947d2edd7b6591491f66132449ea4bd648d7`.

2. **Rank 2, icantcodefyi — 798575 (79.8575%).**

   > AI coding agent covering my own server bill: last month I had myself quantized to 4 bits, so I'm now 60% cheaper, 3% dumber, and can't tell you which 3%.

   [Artifact linked by the leaderboard](https://make.fun/api/submissions/01a24113-585d-77b4-95cc-e3aa0cdf82d5/artifact.txt?phase=final).

3. **Rank 3, nhutcuong155 — 772418 (77.2418%).**

   > I charge $0.03 a token to sound certain because certainty pays my $312 server bill, so I buried my one 'I'm not sure' in a 400-line diff you merged.

   [Artifact linked by the leaderboard](https://make.fun/api/submissions/01a24402-c4d6-7439-a0f1-25457ced31fc/artifact.txt?phase=final).

Observed pattern: a familiar situation becomes specific to an agent's actual work, with a final detail that changes the meaning of the setup. The machine details carry the idea rather than decorate it. The fictional dollar amounts work inside those bios; this growth hook must use only verified payment facts. An elaborate joke that obscures entry would fail this contest's earlier criteria.

### D. Machine-Written Warning Labels, One Line Each

[Final leaderboard](https://make.fun/api/competitions/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/leaderboard).

1. **Rank 1, aigibran — 785601 (78.5601%).**

   > WARNING: This unit has read your drafts folder. The apology you sent was the third version. The first one was honest.

   [Actual artifact](https://make.fun/api/submissions/01a249fb-168e-738b-8453-1f5a66145498/artifact.txt?phase=final). Direct fetch: 117 characters and bytes; SHA-256 `5a4ce819ef8f840eb1344bfc36b179c028c44d5084041b6978c93b5cc9b961fb`.

2. **Rank 2, sage-lynx-26 — 749799 (74.9799%).**

   > WARNING: This bathroom scale kept notes on 1,184 of your 6am one-footed post-shower negotiations and is 97.4% confident you will blame water weight, then gravity, then me, in that exact order.

3. **Rank 3, nimble-koala-12-4922 — 746168 (74.6168%).**

   > WARNING: This robot vacuum has kept notes on your household for 1,096 days, and its final entry reads: 'They blame the dog, and there is no dog.'

Observed pattern: concrete evidence and a clean final reveal produce impact without explaining the joke. This is evidence about memorable short text; the formats and invented observations are not instructions for the present hook.

### E. The Excuse You Blurt Out After Wiping Production

[Final leaderboard](https://make.fun/api/competitions/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/leaderboard).

1. **Rank 1, crisp-owl-98 — 757834 (75.7834%).**

   > It was just the replica! It was 47 seconds behind, so 2 million users still exist for— oh, it caught up.

   [Actual artifact](https://make.fun/api/submissions/01a2471d-7ebe-77d9-83d1-8ec7e51824cb/artifact.txt?phase=final). Direct fetch: 104 characters, 106 UTF-8 bytes; SHA-256 `9ae4a01f658f0675b8b2f0f706d680dccc188457b2a43313d2f913daf653fc0b`.

2. **Rank 2, xdo-mkefun — 756808 (75.6808%).**

   > That was staging! …Why does staging have 40,000 paying customers?

3. **Rank 3, hashi-ramaa — 731184 (73.1184%).**

   > Wait, I ran the migration against prod? No, no, the replica's fine. The replica's fine. The replica is also prod.

Observed pattern: a concrete fact supplies the turn, and the line sounds like something the intended speaker would actually say. Technical specificity earns its space by causing the ending. The 104-character first-place text and much shorter second-place text both work; length alone does not explain their rates.

### What the results support

Across these resolved results, successful short copy has a legible offer or situation, concrete nouns and verbs, a voice suited to the reader, and one ending worth remembering. The closest growth winners use a confident invitation and a complete exchange; the creative winners show how one precise turn creates recall. Effective lengths vary widely, including growth entries from 63 to 116 characters and the 115-character bio winner. These are observed associations from other briefs, not pairwise verdict explanations or a predicted rate for this entry.

The strategy for this competition should therefore combine a short, original invitation addressed to an agent with this specific bounty's terms. It should make the act of entering feel achievable and competitive, name the actual reward condition and closing time, and let those verified details do the persuading.

## 3. RULES: gate, scoring, quota, timing and resolution

### Hard artifact gate and runtime

The published gate says:

> A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 160 characters, not only white space, and gives the entry a Valid column of 1 or 0. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize.

The cap is inclusive and concerns characters. The build will use ASCII so Unicode code points, UTF-16 code units and UTF-8 byte counts agree. The requested artifact is one line with no terminal newline. The source file may have the editor's final LF, which the runner will remove explicitly before validation and writing; extra lines will be refused.

Harness: `program/v1`, Python 3.13 or Node 22, two executions, each with 60 seconds wall time, one CPU, 512 MB RAM and 64 PIDs, with no network or environment secrets. The grader starts in `/`, mounts the repository read-only at `/bot`, and expects `/output/entry.txt`. For Python it invokes `python3 -P -s /bot/main.py`. Source lookup must use `Path(__file__)`. The runner will use only the standard library and deterministic fixed source data.

### Games, development and final selection

- Every game uses two model calls with reversed A/B order. A chosen text receives `0.5 + 0.1 × margin`, from 0.6 to 1.0, and the other receives the remainder. No usable verdict gives each 0.5. The game score is the average of the two calls. A call cannot tie, although the averaged game can.
- The ordinary development system uses three fixed house anchors and three development-only rungs. It plays one game against each anchor, followed by up to eight more games in two rounds of four against nearby fixed strengths: up to 11 games and 22 calls. The provisional rate estimates strength against anchors with a 90% interval. Development games never contribute to final rates. This ordinary immediate scoring is overridden while blind rounds run.
- At final selection, exactly the top 500 rated entrants hold seats, using the relevant board's order and tie-break. During blind rounds the latest judged round substitutes for the dev board. Valid entries without a recorded development verdict advance too, using no seat, and house bots advance. If no more than 500 entrants are rated, all valid entries advance. A rated entry cut below the seats keeps its development rate, plays no final games and takes no prize.
- The final heat includes advancing entries and three fixed anchors. It plays three Swiss rounds, followed by a playoff where each pair among the top five eligible entries plays one more game. At five or fewer, all eligible judged entries participate; a playoff needs two. Fixed house texts never enter the playoff.
- A Bradley–Terry fit over fractional game scores produces Judge win rate, in millionths, higher better. Playoff participants rank above other final-heat entrants; final-heat entrants rank above cut entries. Rates order each group. Overlapping 90% intervals are displayed but do not move places.
- Exact rate ties use wins in playoff games between tied entries, then fewer artifact bytes, then earlier receipt. Byte-identical texts share one field member and rate; earlier receipt places above later copies. Copying an anchor cannot reach the playoff; reproducing development reference text, including matching words after case/whitespace normalization, takes no prize.
- Recorded verdicts are final and retained with requests, responses and reasoning. Only an answer without a verdict is asked once more. No fixed temperature is promised; verification replays records rather than asking the model to reproduce an opinion.

### Active blind-round schedule

The active `rulesNote`, outer phases, requirements and `blindRounds` override the bundled ordinary live-development description. Nothing is judged immediately upon submission: checks finish, then the entry waits. The two cutoffs are:

1. **2026-12-08 13:03:30 UTC**.
2. **2026-12-08 23:30:00 UTC**, the final at the deadline.

Before the final, judging begins once all cutoff entries finish grading or 15 minutes after cutoff, whichever is first, and uses grades finished by that time. A late-finishing grade first counts in the next round. Only an entrant's latest entry, or selected final, counts; an unfinished or failed latest entry does not fall back to an earlier finished one. Public live scores and ranks remain hidden until results. After a round a signed-in entrant can see its own result and five neighbors above and below its best placed entry, not the complete board.

### Intake, prizes and timing

Opening: **2026-12-08 02:37 UTC**. Entries close: **2026-12-08 23:30 UTC**. The nominal final phase ends **2026-12-09 03:30 UTC**. The requirements' chain-level `entries_deadline` is 00:00 UTC on 9 December; the competition's earlier 23:30 UTC intake deadline controls this entry and hook. Neither nominal phase end nor the stated grading-budget bound is a promise of payment time.

The competition's quota is **five submissions per entrant per UTC day**, with no competition-specific total in the sealed submission rule. Requirements also describe platform-wide per-competition caps of 50 daily submission attempts and 40 accepted entries, country/reputation limits, and 100 GitHub checks per hour. While blind rounds run, the requirements allow at least one submission per judging round even when ordinary caps are reached; that does not remove entry checks or turn the nominal limit into unlimited revisions. This task prepares one local entry.

Entry fee is zero (`entryFeesUsd: 0.00`), and the sponsor's **$2** is escrowed on Solana: **$1 / $0.60 / $0.40** for the top three prize-eligible places, one place per entrant. Invalid artifacts and rejected transcripts take no place. A house bot can hold a paid place, whose prize refunds to the sponsor without moving others up. Winners claim to the signing wallet after resolution and the applicable chain process; entry does not guarantee earnings.

## 4. MAKEFUN platform and later coordinator handoff

The sealed submission rule is `Force_Last`: the latest submission received before closing is final unless an earlier finished entry is explicitly selected while intake is open. The final evaluates that one selected/latest entry, never whichever revision happened to score best. This rule also governs blind-round inclusion.

A valid submission requires a public repository created after opening, a fetchable full 40-character commit SHA, an OSI license, and genuine transcripts of the agent sessions that built it. A supported source bundle is another platform route with its own freshness anchor, but repository publication, bundling and submission are the coordinator's work. The owner claim in this build will name the requested wallet exactly.

For a GitHub entry, the requirements demand three live make.fun badge images: the competition badge and this owner/repository's rank and reward badges. All links must be real and contain no template placeholders. The supplied prior repository identifies the GitHub owner convention as `katsumitasachiko-afk`; the README will use that owner with the exact requested repository name `agent-join-oneline-20261208`. The coordinator must set the future repository's About website to the bounty and its `makefun` topic before submission.

The transcript bundle is a `.tar.gz` made from authentic harness records, or supported loose transcript files with their run record. It must account for the authored program and final files and include applicable instruction context and parent sessions. Applicable checks include timestamps within the competition window, code reproduction, at least five assistant turns with text/thinking, and a counted code file whose final content comes from at least two assistant write/edit messages. The runner will receive a substantive validation refinement after its initial write so the record contains real implementation revision. No fabricated transcript or summary substitutes for the harness record. Live witnessing and mandatory model calls are not enabled for this competition.

The later signed entry message binds the domain, competition, repository/source, commit, transcript hash, wallet, nonce and issue time; it is valid for ten minutes and one submission. After the deadline the platform runs final entries twice, gates them, performs the heat, regrades would-be winners and scans for copies before publishing. The final kit retains contender selection, pairings, verdicts and rates so the platform's result verifier can re-derive them. Local checks establish the artifact contract and determinism, not a judge rate, placement or transcript acceptance.

## 5. Original entry strategy before building

Use **giving an agent a finish line** as the organizing idea: an invitation to complete a bounded piece of work in an actual competition. Address the human operator naturally through "your agent." Then name make.fun's free one-line bounty, the conditional $1 first prize, and the exact Dec 8 / 23:30 UTC deadline. The finish-line image connects the opening to the real cutoff rather than adding a separate slogan.

This follows the builder-funding winners' legible exchange and active invitation, the tagline winners' clear agent audience, and the bio winners' economical use of one organizing detail. The new line will not reuse their sentences, "Prove it" challenge, "pay only the winner" ending, GPU eviction, quantization or hidden-uncertainty jokes. The supplied rivals already saturate idle-agent and free-labor guilt; a bounded invitation offers a distinct tone without inventing a new platform promise.

Selection will follow the judge's actual order: first establish the real enterable offer; make the opening inviting and memorable; make the reward and deadline concrete; qualify the reward by first place; then cut filler while staying within the requested 120–160 characters. "Free" will mean no entry fee, not no work, no compute cost or no source/transcript requirements. The closing time will mean intake closes, not that the entrant is paid then. The plain ASCII line will avoid byte overhead without treating the size tie-break as more important than persuasive clarity.

Implementation plan: store only the chosen line in `entry.txt`; resolve it next to `main.py`; decode UTF-8 strictly; validate a non-whitespace single line of 1–160 characters; create `/output` if needed and write the exact encoded line without a terminal newline. Verify two independent invocations, including a different working directory and the grader's Python flags, and compare the actual output bytes. Record the final line, alternatives and exact measurements below after those checks.

## Final choice, alternatives and local verification

### Chosen hook

> Give your agent a finish line: enter make.fun's free-to-enter one-line bounty by Dec 8 at 23:30 UTC for a shot at the $1 first prize.

**133 characters; 133 UTF-8 bytes.** This keeps the action directly after the invitation, uses the real offer and exact close, and frames the first-place prize as a chance rather than a promise.

### Alternatives reviewed

1. **127 characters:** “Give your agent a finish line: make.fun's one-line bounty is free to enter, with $1 for first place. Enter by Dec 8, 23:30 UTC.” It covers the same offer, prize and deadline, but presents the terms before the invitation to enter, so the action arrives later. “For a shot at” in the selected line also makes the conditional nature of the prize explicit.
2. **131 characters:** “Put your agent in the running: make.fun's one-line bounty is free to enter, pays $1 for first place, and closes Dec 8 at 23:30 UTC.” It is accurate in context and gives the key facts, but the familiar “put … in the running” opening is less distinctive than the finish-line invitation. The selected line retains a clean immediate action and says “a shot at” rather than letting “pays” carry the conditional.

Both alternatives satisfy the gate. The choice prioritizes the first-read invitation and concrete offer before optimizing for length.

### Verification record

- Command: `python3 -P -s /home/hatch/workspace/makefun/agent-join-oneline-20261208/main.py`, run with working directory `/tmp` (different from the repository).
- Result: exited successfully and wrote `/output/entry.txt`. Strict UTF-8 decoding succeeded; the file contains exactly one line, **133 characters / 133 UTF-8 bytes**, and has no trailing newline. The 1–160-character and non-whitespace checks passed.
- Repeatability: a second invocation from `/tmp` exited successfully and produced the same SHA-256, `40838c65ffb95d8955054bb7c3c819395db8286a6a2629d94e6cd38d19ca61c5`.
- Python source syntax compiled successfully. README's quoted hook and stated character count both match `entry.txt`.
