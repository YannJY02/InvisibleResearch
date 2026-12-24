# InvisibleResearch Project Management

Plane owns current tasks, assignment, dependencies, dates, and progress. The
user established this workflow on 2026-09-14 for this and future tasks in the
workspace. [AGENTS.md](../../AGENTS.md) makes it part of task startup and delivery.
The [registry](project-management.json) stores project, task, source and automation
identifiers; it is mapping and planning provenance, not a competing status tracker.

## Project and source boundaries

- Plane project: **InvisibleResearch**, identifier **INVIS**, UUID
  `0624dddb-fd32-4c90-870b-921183e73676`; timezone **Asia/Shanghai**.
- Sources: real [meeting actions](../../meeting-reports/README.md), selected
  repository issues/comments, project-related Mattermost exchanges with the
  supervisor, and explicit user instructions. [Signal exchanges](#signal-meeting-context)
  with the supervisor supplement the corresponding meeting records. Each Plane task
  links its source and acceptance criteria. New observations alone do not
  authorize invented tasks or automatic research execution.
- Monitor [invisibleinfo/invisible-research issues](https://github.com/invisibleinfo/invisible-research/issues)
  with **GET only**. Collect the issue list, comments including edits, assignment
  events, state, labels, milestones and timestamps across every available page.
  Exclude PRs. Do not mirror the issue collection, enable an integration, or
  write upstream. This differs from the local `YannJY02/InvisibleResearch` remote.
- Upload only project-safe summaries, links, metadata and evidence references.
  Raw Inbox material stays unchanged and ignored; no audio, private transcript,
  credential, meeting-access link, or personal administrative detail enters Plane.
- Saurabh's source assignments and meeting responsibilities are recorded in
  descriptions. Only Yann currently has a matching human Plane member; do not
  invent an account, invite a collaborator, or silently transfer their work.

## December 23 — review before the first Boruta-SHAP run

The [meeting record](../../meeting-reports/2026-12-23-feature-engineering-first-run.md) and
[Saurabh’s December 23 request on #5](https://github.com/invisibleinfo/invisible-research/issues/5#issuecomment-7993468840)
describe one action. Jinyi will post brief steps in his own words on #5 and
notify Saurabh. Saurabh will review them alongside the second Excel sheet,
`Feature Spec (40 Vars)`. The third sheet needs no review at this stage.
Only after agreement will Jinyi try one version of the data.

- **INVIS-14** covers preparation, including simple imputation, the distinction
  between absent and zero values, and explaining the checks in E18. Revisit
  the blanket pre-1900 exclusion. Preserve the October report's review history.
- **INVIS-10** covers the subsequent trial. Start with field and subfield
  representations. Defer individual topics, embeddings, clustering and
  logistic regression. The primary outcome, unresolved labels, observation
  time, data version and exact encoding choices still need confirmation.
- **INVIS-1** records intake provenance. The January 5, 2027 meeting is on the
  primary calendar for 21:00–22:00 Asia/Shanghai. Initial results depend on
  prior review. No checklist deadline was set.

The December 24 read-only collection found one new comment on #5 and mention
and subscription events, with no new assignment. Plane required renewed
authorization. The [registry](project-management.json) links the pending
receipt. Reconcile December 8 as history before applying the revised December
23 scope. No Plane updates, upstream posts, messages, workbook edits or model
runs were made.

## December 8 audio intake — feature engineering, topics proposal and weekly cadence

The [December 8 discussion record](../../meeting-reports/2026-12-08-feature-engineering-topics-and-cadence.md)
processes the 50-minute local audio file `Zitan Street 16.m4a` archived unchanged
in `inbox/` (25,250,467 bytes; SHA-256
`c915fe67e99f12b07869335ac279eb8fd9c61990c5ed1ed8dc0c841882d50b28`; embedded
creation timestamp `2026-12-08T12:59:59Z`). Raw audio, full local transcript
(400 segments, 6,431 words) and four greedy re-decode checks remain local and
ignored; personal non-project chatter is omitted from Git and Plane.

The call recapped the upstream `#5` roadmap (~200k OpenAlex journals and 0/1
Scopus outcome ready; Boruta-SHAP explainability next), walked through basic
feature-engineering mechanics (one-hot encoding for categoricals such as country,
z-score rescaling for continuous variables, and Google ML Crash Course tutorial
materials sent in the external call chat), and identified **`topics`** numeric
representation with back-interpretability as the central technical challenge.
The agreed immediate next step is for the researcher to study the tutorial
materials and bring at least one concrete `topics` representation proposal to
next week's meeting so both can finalize the encoding strategy before running
`INVIS-10`. The supervisor also emphasized line-by-line code logic verification
and framed the study explicitly as honest exploratory research. A separate
optional follow-up idea on OpenAlex missing/unmatched references is recorded as
future context only, not a Plane task.

Both agreed to make the call a weekly recurring Zoom meeting at the same time
slot, skipping the last week of December for winter break; the recurring calendar
invitation and external Zoom chat / Mattermost links were not independently read
in this session. Because this meeting did not walk through or accept the October
29 `INVIS-14` field-preparation report or `INVIS-13` conference comparison, those
prior review deliverables remain unchanged and unaccepted by this intake alone.
`INVIS-10` remains Backlog; no feature table, topic encoding, model run, or
collaborator message was executed.

Live Plane MCP tools were not exposed in this session, so remote Plane updates
were not performed and are queued in the ignored local receipt
`docs/operations/artifacts/project-management/audio-intake-2026-12-08/pending-sync.json`
rather than claimed as synced.

## October 27 — completed-scope reconciliation and authorized preparation

The user requested reconciliation of completed work against meeting conclusions,
followed by autonomous execution of work whose prerequisites are available.
Live Plane records and comments, the latest meeting records, the upstream
supervisor checklist, and the shared worksheet were read before changes.

INVIS-1/5/6/12 were moved to Done for their supported delivered scopes:
management setup and prior synchronization; the Crossref comparison; the adopted
BigQuery access route; and the now-agreed variable choices. This does not claim
an indefinitely running monitor, RPubs publication, repair of the old `insyspo`
permissions, or completed feature encoding. Already-Done INVIS-2/3/4/7/8/9
were preserved. The upstream collection remained read-only.

The shared `Labels!A1:D81` range was reread and compared cell-for-cell to
[the preserved CSV](../../research/openalex-journal-baseline/analysis/agreed-variable-labels.csv),
normalizing only trailing blank cells. All 80 rows agree: 40 yes and 40 no,
with 38 predictor candidates and two outcomes in yes. The earlier independent
proposal remains historical; it no longer determines the current task state.

INVIS-14 and INVIS-13 entered In Progress for the
[R field-preparation report](../../research/openalex-journal-baseline/analysis/feature-preparation-report.qmd)
and [official conference comparison](../../research/openalex-journal-baseline/conference-comparison.md).
The former checks frozen-data coverage and denominators and distinguishes
current documentation from unresolved version semantics. The latter separates
verified deadlines and formats from the human choice of audience and venue.
Delivery verification, commit/push and subsequent human-review state are recorded
in their Plane comments; these outputs do not constitute human acceptance.
The report was executed in R against all 207,602 rows with the frozen SHA-256,
80-column header, unique row IDs and language count/share identities checked.
Its final HTML tables, raw-value display, navigation and expandable language
inventory were inspected in the browser. Document governance passed locally.

INVIS-10 remains Backlog pending the main outcome, unknown-label treatment,
observation time and encoding choices. INVIS-11 remains Blocked: the existing
task/comments, July meeting action, local Inbox listing and a bounded connected
Gmail query did not establish receipt of the supervisor's selected seeds.
This is not proof of absence across all communication channels. Existing 18-note
literature work is retained rather than relabelled as new seed receipt or a draft.

No collaborator messages, calendar changes, submission, new recurring monitor,
or model fitting were performed. Prior meeting dates below are historical
observations, not a fresh confirmation of an upcoming appointment.

## October 22 audio intake — historical predictor discussion

The [new discussion record](../../meeting-reports/2026-10-22-predictor-decisions-and-encoding.md)
uses a 45-minute local audio source, with timestamped decisions and a stable hash.
Embedded creation metadata says October 20; the actual meeting date is not
independently verified. The record is dated by intake. Audio and raw transcript
remain ignored and local; the meeting discussion is source material, not an
instruction to execute research or write upstream.

The discussion reviewed language denominators, APC currency/year coverage,
alternative titles, names, URLs, Wikidata, OA years, preprint flags and ISSNs.
Several keep judgments are explicit; others remain conditional on definition
checks. A spoken total of about 40 variables is not a read-back final 80-row
worksheet. INVIS-12 remains In Review with this additional source; the existing
researcher-side workbook and its 27/7/46 proposal are not overwritten.

INVIS-14 is the Todo preparation action under INVIS-10: check unresolved field
semantics and coverage, read feature-engineering material, and bring explicit
encoding questions to the next meeting. October 27 is its meeting-preparation
checkpoint, not a promise to complete the numeric dataset or model. INVIS-10
retains later feature-table/SURFdrive/model scope and remains Backlog. Live Plane
readback on October 22 shows INVIS-7/8/9 Done; this intake preserves those newer
states rather than reverting them from historical records below.

The existing calendar event is independently confirmed for **October 27,
13:00–14:00 Europe/Amsterdam (+01:00), 20:00–21:00 Asia/Shanghai**. The organizer
is Saurabh Khanna. No meeting-access links, private contact details or raw
transcript enter Git/Plane, and no calendar invitation or collaborator message
is sent by this intake.

Delivery source `14cbbe9` was committed, pushed and independently read back.
Task/comment/overview readback confirms INVIS-1 In Review, INVIS-12 In Review,
INVIS-10 Backlog and INVIS-14 Todo under INVIS-10. The registry records the
readback receipt separately from research completion.

## October 16 meeting — historical intake and delivery

The [meeting record](../../meeting-reports/2026-10-16-variable-selection-and-conferences.md)
is grounded in the read-only Teams transcript, with speaker/time locators and a
private-source hash. The original stays in the ignored Inbox; personal discussion
and private transcript text do not enter Git or Plane.

The immediate sequence is a complete column list, two independent yes/no/maybe
judgments, discussion of disagreements, then numeric encoding and Boruta.
INVIS-12 records that concrete worksheet action as a child of INVIS-10;
INVIS-13 records the parallel conference-target choice. Both are upcoming work,
not completed outputs. Saurabh's independent review and invitation responsibilities
remain in task descriptions; only Jinyi has the mapped Plane assignment.

The meeting inspected Route B and found topics in a Journal of Communication
example. It did not select the sole analysis cohort, verify JSONL/CSV equality
for the full cohort, settle the Scopus outcome/unknown rules or choose a final
encoding. INVIS-7/8/9 retain their actual review scope and INVIS-10 retains its
model prerequisites. Existing A/B delivery and hash evidence remain valid.

Jinyi will message after the worksheet is ready; Saurabh will review it and
send an invitation. Monday/Tuesday were availability, not a booking or worksheet
due date. Candidate conferences and orally mentioned October 27 / November 3
dates require official verification; no fixed submission deadline is entered.

The [October 13 Mattermost intake](../issues/2026-10-16-mattermost-scopus-feature-intake.md)
remains the earlier source for data feedback and the Friday meeting arrangement.
Its OAuth failure is a dated observation: live Plane reads succeeded during this
meeting intake. Delivery descriptions, five evidence comments and the project overview were
written and read back after the verified `f3c1c36` push. INVIS-1 is In Review,
INVIS-12/13 are Todo and INVIS-10 remains Backlog; INVIS-7/8/9 retain In Review.
The source-to-task registry records synchronization evidence separately from
research completion. The raw source was reviewed independently against the
meeting summary. No model, workbook or new conference research is executed by
this intake.

## Current phase and historical cut

The latest substantive pivot is the [2026-09-05 comment on upstream #5,
edited September 8](https://github.com/invisibleinfo/invisible-research/issues/5#issuecomment-5553748839):
use all OpenAlex **journals** as the baseline, extract metadata to SURFdrive,
compare WoS/Scopus inclusion by ISSN, then investigate predictors with
Boruta/SHAP. This source settles the journal-level unit left ambiguous by the
recent transcript alone. Snapshot, journal filter, row identity and matching
rules still need explicit implementation choices and evidence.

Selected foundations from the July 16/28 meetings are backfilled, rather than
the whole earlier backlog:

| Plane item | Historical scope and evidence |
|---|---|
| INVIS-2 | Ten-row enrichment sample; [July 18 result and checked source task](https://github.com/invisibleinfo/invisible-research/issues/6#issuecomment-5010060289). Fixed matching-case sample, not representative random sampling. |
| INVIS-3 | Local PKP V7 full enrichment and interactive review; [July 29 delivery](https://github.com/YannJY02/InvisibleResearch/issues/98#issuecomment-5113777503), merged PR #103, later August improvements. August Mattermost delivery/feedback evidence is recorded below; this is not the new OpenAlex-wide extraction. |
| INVIS-4 | Initial 18-note conceptual literature evidence set and counter-explanation audit; [July 22 accepted closure](https://github.com/YannJY02/InvisibleResearch/issues/76#issuecomment-5041986142). This is not a literature-review draft. |

Historical completion dates belong in the evidence narrative. Plane's newly
created `completed_at` is the import time, not an invented historical timestamp.
The July script handoff/server run and supervisor seed-paper receipt have no
completion evidence. Preserve those gaps in the history page; do not restart
the old API run simply because the handoff is unconfirmed. Seed-based writing
remains the parallel carryover task INVIS-11.

## Signal meeting context

Since December 24, 2026, include relevant exchanges from the bound supervisor
chat when preparing [meeting records](../../meeting-reports/README.md#supervisor-conversations).
On the configured Mac, use `signal-supervisor status` to check coverage, then
`signal-supervisor recent N` for the needed text (1–50 rows). The project MCP
offers `supervisor_status` and `supervisor_recent`. Inspect only this chat on
demand. Never send or reply. Do not log or commit message text, contact or
conversation identifiers, access links, or unrelated personal details.

Record the observation date and timezone, covered dates, speakers and any
gaps. Resolve relative days at read time. Leave missing times unknown.
If the selected chat is unavailable, the newest rows are missing, or the
window cuts off relevant history, say what could be checked. Do not infer
silence or completion from missing evidence. The collector tracks the resulting
report, not Signal itself.

Match the meeting, topic, owner and requested outcome before adding an action.
Use a linked issue or comment to identify repeated requests. Distinguish a
shared resource from an adopted method and a shared link from completed review.
On December 23 the supervisor linked the same #5 comment recorded in the
[meeting report](../../meeting-reports/2026-12-23-feature-engineering-first-run.md).
The checklist stays with INVIS-14 and the conditional trial with INVIS-10.

## Mattermost source intake

On 2026-09-14 the user added project-related Mattermost exchanges with the
supervisor as a potential task source and background source. Record author,
message date, permalink, action or decision, and evidence scope. Explicit project
actions can support a task after deduplication; background, discussion, shared
articles and status reports normally supplement an existing task. Do not turn
social conversation, a suggestion, or an unsent composer draft into an assignment.

Use available authorized read-only access or user-supplied excerpts/Appshots.
State the actual coverage; the current collector does not poll Mattermost.
Do not claim complete chat history or automatic Mattermost monitoring. Preserve
message IDs for deduplication and attribute reported completion separately from
supervisor feedback and independent artifact verification. Attachment presence
is not knowledge of its contents. Store only project-safe paraphrases and source
references; omit private unrelated conversation and token-bearing sharing links.
This source authorization does not authorize sending messages.

### Evidence supplied on September 14

Source: user-provided Mattermost Appshot captured at 2026-09-14T15:06:39.083Z,
including its visible accessibility text. Dates below follow that supplied UI;
message timezone was not independently established. Permalinks were supplied in
the Appshot, not independently fetched from the server in this intake.

- **INVIS-3 — historical delivery:** [August 15 report message](https://mattermost.invisible.info/invisible-information-lab/pl/qb5de3uzi3fgbpfn9aqra9sb9r)
  shows Jinyi shared an RPubs report and described a full PKP-data version.
  The visible conversation includes a QMD attachment. [Saurabh's August 15 reply](https://mattermost.invisible.info/invisible-information-lab/pl/wmgw3hmfh3rk5rff5tjnqa1zee)
  says only the QMD was visible in SURFdrive and asks whether parquet upload
  finished. [Jinyi's August 16 message](https://mattermost.invisible.info/invisible-information-lab/pl/o7r8wjnc8pdnup7tgr6y3r149a)
  reports successful re-upload. [Saurabh's August 27 feedback](https://mattermost.invisible.info/invisible-information-lab/pl/5ggjckon8p817egctrf6h9cnky)
  describes the preceding work as useful and proposes discussing next steps.
  This adds actual sharing, self-reported upload and supervisor feedback evidence
  to the earlier local-only audit. It does not independently verify the remote
  parquet contents, a collaborator-repository handoff or a server execution.
  INVIS-3 remains historically Done in its accepted local-delivery scope;
  INVIS-8's new OpenAlex-wide delivery remains separate.
- **INVIS-5 — prior field explanation:** [Jinyi's September 8 message](https://mattermost.invisible.info/invisible-information-lab/pl/nawjj4usqby5zns9y6rakxba6w)
  already explains Crossref's DOI registration counts/yearly breakdowns and
  metadata provision/completeness indicators (abstracts, references, affiliations,
  ORCID, funding, licences), relative to OpenAlex fields in the existing dataset.
  This is a communicated finding to reuse, not a newly verified schema comparison.
  [The later message](https://mattermost.invisible.info/invisible-information-lab/pl/r6tpz8eya38cjdwi5xjx1qr1ao)
  contains two screenshot attachments; their contents have not been inspected.
  INVIS-5 remains Todo for the remaining sourced counts/examples, denominator,
  version evidence and field-specific missingness checks. Do not redo the sent
  explanation as though no prior work existed, or mark the whole task complete.

## September 29 Inbox intake and current follow-up

The [new meeting action record](../../meeting-reports/2026-09-29-source-json-language-scopus.md)
uses the file's September 29 intake timestamp, not a verified calendar event.
The supervisor-role speaker says the existing journal CSV was opened during the
call; this does not establish acceptance of all fields. Independently, the
September 29 edit to [upstream #5](https://github.com/invisibleinfo/invisible-research/issues/5#issuecomment-5553748839)
checks the earlier OpenAlex metadata delivery and narrows the upcoming
conference analysis to Scopus. The source edit and transcript add no new proof
that a full per-journal Source JSON archive or language distribution exists.

- INVIS-8: preserve the previously verified CSV/SURFdrive delivery and its
  review history. Next collect one complete Source API JSON response per journal
  ID and read back the new SURFdrive folder. The earlier 32-column CSV is not
  this new deliverable.
- INVIS-7/8: define and calculate publication-language proportions from works
  by source ID, with an explicit denominator and missing-language accounting.
  The BigQuery route was proposed and accepted in discussion, not executed.
- INVIS-9: prioritize the public Scopus list for the proposed ICA scope.
  Existing ISSN candidate matching is reusable, but its ambiguous, unmatched,
  missing-ID, inactive and date-scope cases still need label rules. WoS remains
  a later journal-paper question; do not treat its access gap as a block on
  Scopus-only preparation.
- INVIS-10: model work follows an auditable Scopus outcome and feature table.
  Mid-October analysis and this-week-Friday data work were aspirational timing
  discussed in the recording, not completed work or a verified submission date.

The next meeting was proposed for the following week; no invitation date or
duration was verified. Existing early targets in the sections below are
historical planning points, not current commitments.

## Current week: September 15–22, after the user's execution clarification

The user explicitly retired the old `insyspo` source for this work and selected
new `multiobs`, requested a persistent connection correction and a simple
Markdown report, and authorized starting the combined journal CSV. The
[current report](../../research/openalex-journal-baseline/journal-export.md)
is the concise delivery and weekly-work entry point.

- INVIS-6: persistent Toolbox scope now selects the two current multiobs datasets;
  real CLI/MCP public and work queries pass. The user's Brave query was separately
  read back from its existing BigQuery job.
- INVIS-7: January 2026 US input and journal-row join rules are implemented;
  remaining topics/empty-source limitations are documented, not a reason to
  keep the obsolete project active. September 17 is the internal review point.
- INVIS-8: the BigQuery merge produced 209,799 rows and 32 columns; source/final-
  column missingness and independent CSV checks passed. CSV and four companions
  were uploaded to the existing SURFdrive folder. Full remote bytes and SHA256
  match locally, with a stable remote version across 175 conditional ranges.
  Delivery is ready for human review; September 21 is the feedback checkpoint.
- INVIS-9: the supervisor investigates Scopus/WoS access in parallel; formal
  ISSN labels require versioned references and the established current baseline.
- INVIS-11: September 22 is the seed-receipt checkpoint for the existing parallel
  literature task. Existing evidence notes do not prove the requested seed set
  was received. Modelling follows usable coverage labels, with no invented date.

The sections below retain the earlier comparison/intake and initial scheduling
scope. They do not override the user's later active-database choice or current
execution evidence. The next meeting's exact date still needs the invitation.

## September 15 dataset comparison and available SQL route

The user's follow-up identified `multiobs` and supplied the supervisor's CLONE
example. [Live comparison](../../research/openalex-journal-baseline/dataset-comparison.md)
now verifies the January 2026 EU/US identifiers, 76 matching table inventories
and 12 matching complete journal-table fingerprints. The existing supervisor
workspace has 11 US-source clones whose current fingerprints also match.
Region-local queries succeed with YannJY's selected execution project
`gen-lang-client-0676290976`; direct job creation in `multiobs` remains denied.
No original-project IAM repair is claimed. INVIS-6 can be reviewed as delivery
of a working alternate SQL route; the earlier missing-identifier/SQL-route
observations below retain their historical intake scope.

INVIS-7's final snapshot acceptance and association rules remain for review.
INVIS-8 still needs a combined journal CSV, field missingness interpretation and
verified SURFdrive delivery; the existing clones resolve the earlier unknown
copy status for those 11 tables, not the entire delivery. The current dependency
chain and internal targets are unchanged. Current states remain in Plane.

## September 15 meeting intake and follow-up at that point

The [new meeting record](../../meeting-reports/2026-09-15-openalex-table-delivery.md)
adds source-backed requirements to existing INVIS-6/7/8/9: identify the displayed
snapshot alternatives, consolidate relevant journal metadata into one inspectable
CSV, check per-column missingness with the discussed BigQuery route, and deliver
to the previously shared SURFdrive folder. The supervisor will investigate
Scopus/WoS access. Journal-level analysis is explicit; article-level work remains
only a possible future extension. Tool names discussed are options.

The transcript does not verify SQL repair, a completed table copy/upload, final
snapshot acceptance, or acceptance of earlier Crossref work. Live Plane readback
retains INVIS-7 in In Review and INVIS-6/8/9 Blocked. The current native chain is
INVIS-7 → INVIS-8 → INVIS-9 → INVIS-10; the earlier successful alternate core read
already removed the hard SQL dependency for all of INVIS-8. BigQuery copy/audit
steps still need actual successful job evidence. Existing internal dates remain
planning targets, including the conditional September 21 delivery target.

**Next meeting:** the supplied transcript says next week at **09:30 Amsterdam**,
and reports an invitation sent. Exact date, duration and receipt are unverified;
Wednesday appears only in the generated summary. Confirm the invitation before
setting a date or changing reminders. The September 15 appointment below is
historical user-confirmed scheduling evidence, not the next meeting.

## Previous meeting and initial schedule

The user confirmed **2026-09-15, 16:00–16:30 China time** in this task. This
supersedes the transcript's 13:00 Amsterdam wording. The internal preparation
checkpoint is **15:00 China time**. Connected Gmail, Outlook and the primary
Google Calendar searches did not locate the invitation; the user confirmation
is the scheduling authority. It does not establish the date of the older
meeting in the imported recording.

The dates below are an initial internal plan, not supervisor-promised deadlines.
The meeting's “10–20 days” is a rough estimate. Replan in Plane when dependencies
change and record why; do not silently roll dates forward or claim success.

| Item | Initial checkpoint/target | Dependency and outcome |
|---|---|---|
| INVIS-1 — management setup | September 15 before meeting | Source-backed tasks, history, live readback, persistent workflow and monitoring; In Review after delivery. |
| INVIS-5 — Crossref increment | September 15, 15:00 internal checkpoint | Reuse existing comparisons; readable field increment, OA-empty/CR-present cases, denominators, and specific missing-value handling. |
| INVIS-6 — BigQuery access | September 15 before meeting | Diagnostic/status checkpoint, not an assurance of administrator repair. Unblock only with actual bounded query evidence or an explicitly selected alternative execution route. |
| INVIS-7 — snapshot/row contract | September 17 | Define the OpenAlex-wide input, version and journal filter; schema planning may proceed alongside access work. |
| INVIS-8 — extract and SURFdrive delivery | September 21, conditional | Blocked by INVIS-6 and INVIS-7. Verify both complete output and remote file; old PKP CSV cannot satisfy it. |
| INVIS-9 — commercial coverage | October 1, conditional | Formal labelling follows INVIS-8. Access-route research can proceed in parallel. Record versions and distinct unmatched/error/missing-identifier states. |
| INVIS-10 — feature modelling | Estimate after coverage review | Blocked by INVIS-9, held in Backlog; no unsupported completion date. |
| INVIS-11 — seed-based overview | September 22 status checkpoint | Confirm seed receipt, then scope and schedule the draft; old evidence notes do not settle this dependency. |

## Progress updates during every task

1. Read this workflow, the registry and the current linked Plane record with
   dependencies, assignees, dates, description and relevant comments. Check
   Git status and incoming source changes; preserve unrelated edits.
2. Reuse the existing source/action mapping. For a new task, name the real
   source, action, owner, dependency, acceptance and date basis. Use a stable
   `external_source=invisible-research-intake` and action-specific `external_id`.
   Search all current and archived project items before creating; one source
   issue can yield several distinct actions, but never a wholesale issue mirror.
3. Move to In Progress only when work starts. At meaningful findings, changed
   scope, dependency blocks, date risk and delivery, update Plane immediately
   and read it back. Comments state the change, evidence, remaining work and
   next checkpoint. Do not publish repetitive no-change comments or fabricate
   percentages, elapsed work or human acceptance.
4. Use Blocked with a named cause, responsible party and release condition.
   Todo is executable upcoming work; Backlog is deferred. For new agent
   delivery, verify, commit and push repository changes, then post evidence and
   move to In Review. Done requires actual acceptance/closure evidence; the
   historical backfill uses its original evidence, not the act of importing.
5. Update the affected dependencies, dates and project overview when material
   progress changes the plan. Newer human Plane edits take precedence over the
   registry's initial dates. Do not erase them in a bulk update.

Plane setup can partially succeed even when a tool returns an error. In the
initial run, project creation reported HTTP 400 although the project existed
on readback. Read the current remote objects before retrying any ambiguous
write. Reconcile by ID and source key; never blindly create a duplicate.

## Recurring source and schedule monitoring

The saved thread heartbeat was read back on September 15 with a
12-hour interval. This supersedes the initial hourly setup description; this
reconciliation preserved the saved interval rather than changing it. Future
runs use the current scheduler configuration, not an assumed hourly cadence.
Active task progress is updated at the events above; scheduled polling covers
idle source/schedule changes.
It is not a webhook and cannot guarantee wall-clock freshness while the host,
scheduler, network or credentials are unavailable. The heartbeat performs
management and source intake, not unrequested data runs or new research writing.

Use the existing authenticated Plane MCP. If its tools are not initially exposed,
discover the configured `plane` server through MCP resource listing, then search
the available tool metadata again. Do not reinstall or change credentials or
global approval settings to work around discovery.

Run from the repository root:

```sh
PYTHONPATH=src python3 -m invisible_research.project_intake collect
```

All outputs stay in ignored `docs/operations/artifacts/project-management/`:

- `github-snapshot.json`: last successful all-issue/comment/event read, including
  locally retained GitHub bodies and their SHA-256 identities so an observed
  intermediate edit remains recoverable. Inbox/report originals have only
  hashes; their text is not retained. This ignored evidence is not an issue-set
  mirror in Plane or a cloud index. Coverage and collection time are recorded.
- `change-summary.json`: latest attempt, changed/new/unavailable records,
  assignments, edited comments and outstanding change IDs. A failed read keeps
  the last good baseline. Unavailable is not proof of deletion.
- `pending/<change-id>.json`: durable observations awaiting reconciliation.
  An unchanged later collection must not erase an undelivered change.
- `acknowledged/<change-id>.json`: processed observations retained for audit.
- `plane-snapshot.json`: current project/task/state/relation/page readback with
  UTC collection time; keep project metadata and safe summaries only.
- `monitor-state.json`: last run, successful source collection, successful Plane
  reconciliation, pending failures and the last notified finding fingerprints.

Each heartbeat reads all pending observations, not just the newest diff. Inspect
the captured GitHub body and current source using read-only calls, or inspect
the local original for Inbox changes. Hashes alone cannot explain content;
hash-only legacy observations must be marked as content-unrecoverable if the
source has since changed. Polling cannot capture edits that occur wholly between
observations. Preserve changed-vs-new assignment and
the exact commenter/action attribution. Match to the current Plane item or
history/source page; collect unrelated or inactive source updates without
inventing a task. Reconcile edited deadlines or assignments against the source
and user instructions, not by blindly mirroring upstream values.

Only after the affected Plane writes have been read back, or a documented
no-action decision has been saved for an irrelevant change, acknowledge that
specific observation:

```sh
PYTHONPATH=src python3 -m invisible_research.project_intake acknowledge --change-id <change-id>
```

Before each run's acknowledgement, record the change ID, source review decision,
affected Plane IDs, readback time and any remaining issues in `monitor-state.json`.
Do not acknowledge incomplete collection, failed reconciliation or unknown
write results. An idempotent acknowledgement archives only the named observation.

Read current Plane work items, states, dependencies and dates with all pages.
Check upcoming checkpoints within 24 hours, overdue tasks, dependency/date
conflicts, new blocks and fresh human changes. Preserve explicit acceptance and
human scope decisions. A task in review is not a failed implementation merely
because acceptance is outstanding; record review delay separately.

Notify only for meaningful source/progress changes, delivery, new actionable
schedule risks, sync failures or required user decisions. Deduplicate findings
against `monitor-state.json`; unchanged known blockers should not trigger the
same reminder every hour. Never describe an unrun heartbeat as a passed live
check. Update this workflow and registry if the user changes these rules.

## Validation

For collector changes, run its behavioural tests and a bounded live collection.
For documentation changes, run the repository document-governance check.
Before delivery, read back the current Plane project, tasks, dependencies and
pages, verify the source/task mapping, and confirm Git push. Raw data pipeline
execution is outside this management setup's validation scope.
