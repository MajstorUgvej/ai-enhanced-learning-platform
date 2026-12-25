# Business Rules: Phase 1 (AI-Assisted Learning Platform)

> **Scope:** the business rules of the learning platform described in `01-learning-platform.md`: what the system must do and allow, who may do what, which states exist and how scores are calculated. Technical decisions (tech stack, architecture, AWS, budget, plan: sections 13–19 of the spec) are **out of scope**; they were reviewed separately (11–15 December 2026, see §25).
>
> **Status:** agreed · **Decided:** 19–23 November 2026
>
> **Precedence:** where this document and `01-learning-platform.md` disagree, **this document wins**. Section 24 lists everything removed from the original spec.
>
> **References:** `[D2.6]` points to the decision round in which a rule was agreed. `[R]` marks rules that were written while drafting this document and agreed in the final review (23 November 2026).

---

## Table of contents

1. [Core principle](#1-core-principle)
2. [Accounts and roles](#2-accounts-and-roles)
3. [Permission matrix](#3-permission-matrix)
4. [Subjects, courses and enrollment](#4-subjects-courses-and-enrollment)
5. [Course materials](#5-course-materials)
6. [Questions, question bank and rubrics](#6-questions-question-bank-and-rubrics)
7. [AI question generation](#7-ai-question-generation)
8. [Assessments](#8-assessments)
9. [Taking an assessment](#9-taking-an-assessment)
10. [Scoring](#10-scoring)
11. [AI grading](#11-ai-grading)
12. [Review routing](#12-review-routing)
13. [Consistency and integrity](#13-consistency-and-integrity)
14. [Human review](#14-human-review)
15. [Publishing and corrections after publishing](#15-publishing-and-corrections-after-publishing)
16. [Appeals](#16-appeals)
17. [Finalization and gradebook](#17-finalization-and-gradebook)
18. [Notifications](#18-notifications)
19. [Audit log](#19-audit-log)
20. [Analytics](#20-analytics)
21. [Transparency and data](#21-transparency-and-data)
22. [Stretch goals](#22-stretch-goals)
23. [Deferred ideas](#23-deferred-ideas)
24. [Removed from the original spec](#24-removed-from-the-original-spec)
25. [Open questions outside this document](#25-open-questions-outside-this-document)

---

## 1. Core principle

**AI suggests, humans decide.**

- The AI never makes a final decision.
- Every grade a student sees has been approved by a teacher or TA.
- Every question a student sees has been approved by a teacher.
- Appeals are always handled by humans, never by the AI.

---

## 2. Accounts and roles

### 2.1 Accounts

- There is **no self-registration**. The app only offers login and logout. **Every account is created by the Admin.**
- Accounts are **never deleted**, only **deactivated** `[D2.7]`. A deactivated user cannot log in, and all their data and past decisions are kept.
- A **student** or **TA** can have an **index** (student index number, e.g. `RA122021`):
  - it is optional, because some students may not have one (e.g. exchange students),
  - when the Admin creates a student without an index, the admin panel shows a warning and asks for confirmation, but does not block it,
  - no two accounts can have the same one,
  - it contains only letters A–Z and digits, and letters are always uppercase,
  - it is part of the student's identity, so it is hidden during anonymous grading and never sent to the AI.

### 2.2 Account types

Every account has exactly one type: **Admin**, **Student**, **TA** or **Teacher**.

**Admin** `[D1.1]`

- The Admin is a **separate platform-maintenance account**.
- An Admin account can **never** be enrolled in any course and can never act as a teacher, TA or student.
- If a real person both maintains the platform and teaches, they use **two separate accounts**.
- The Admin manages the platform: accounts, the subject catalogue, courses, enrollments and AI settings.
- The Admin **cannot change academic content**: no questions, grades or appeals. In the admin panel, grades are **read-only**.

**The Student ↔ TA ↔ Teacher ladder** `[D2.7]`

- Upgrades go one step at a time: **Student → TA → Teacher**. Skipping a step (Student → Teacher) is not allowed. A student who becomes a TA **keeps** the index, because a TA can also be a master's student. A TA who becomes a teacher **loses** it.
- Downgrades go one step at a time: **Teacher → TA → Student**.
- A downgrade is allowed only if the person does not currently hold a course role above the new account type. Those enrollments must be removed first. Because of the "last teacher" rule (§4.4), the only teacher of an active course cannot be downgraded until another teacher is assigned to that course.

### 2.3 Course roles

A person's role in a course is one of **teacher**, **TA** or **student**. It depends on their account type and on how they joined the course `[D2.6]`:

| Account type | Added by Admin or teacher                                                                      | Joined with a course code |
| ------------ | ---------------------------------------------------------------------------------------------- | ------------------------- |
| Student      | — (can only join as a student)                                                                 | student                   |
| TA           | **TA**                                                                                         | **student**               |
| Teacher      | **teacher** (only the Admin adds teachers; a teacher who creates a course becomes its teacher) | ❌ rejected               |

Further rules:

- A Teacher account can **only** be a teacher. Adding it as a TA, or using a join code with it, is rejected.
- A Student account can **only** be a student.
- **One role per person per course** `[D1.4]`. This prevents, for example, someone reviewing their own answers.

### 2.4 Teachers and TAs within a course

- All teachers of a course have **equal rights**, and any of them may publish `[D1.3]`.
- Each TA has two permissions, set per course `[D1.2]`:
  - **may review grades**,
  - **may handle appeals**.

  Both start **off** when a TA is added `[D2.10]`. The teacher (or the Admin) turns them on.

- A TA can never publish, create or edit questions, or create assessments `[D1.2]`.
- Permission changes take effect immediately. Decisions made earlier stay valid. `[R]`

---

## 3. Permission matrix

"Teacher", "TA" and "Student" mean the **course role** in the given course.

| Action                                                                    |           Admin            |         Teacher          |                              TA                              |     Student      |
| ------------------------------------------------------------------------- | :------------------------: | :----------------------: | :----------------------------------------------------------: | :--------------: |
| Create accounts, upgrade/downgrade, deactivate                            |             ✅             |            ❌            |                              ❌                              |        ❌        |
| Manage the subject catalogue                                              |             ✅             |            ❌            |                              ❌                              |        ❌        |
| Create a course                                                           | ✅ (must assign a teacher) | ✅ (becomes its teacher) |                              ❌                              |        ❌        |
| Add teachers to a course                                                  |             ✅             |            ❌            |                              ❌                              |        ❌        |
| Add TAs to a course, set TA permissions                                   |             ✅             |            ✅            |                              ❌                              |        ❌        |
| Add students to a course directly                                         |             ✅             |            ❌            |                              ❌                              |        ❌        |
| Join a course with a code                                                 |             ❌             |            ❌            |                         (as student)                         |        ✅        |
| Manage the join code (on/off, regenerate)                                 |             ❌             |            ✅            |                              ❌                              |        ❌        |
| Remove students and TAs from a course                                     |             ✅             |            ✅            |                              ❌                              |        ❌        |
| Archive a course `[R]`                                                    |             ✅             |            ✅            |                              ❌                              |        ❌        |
| Configure global AI settings                                              |             ✅             |            ❌            |                              ❌                              |        ❌        |
| View the AI performance and cost dashboard                                |             ✅             |            ❌            |                              ❌                              |        ❌        |
| Upload and hide course materials                                          |             ❌             |            ✅            |                              ❌                              |        ❌        |
| View visible course materials                                             |             ❌             |            ✅            |                              ✅                              |        ✅        |
| Manage the question bank and topics of the subject                        |             ❌             |            ✅            |                              ❌                              |        ❌        |
| Request AI question generation, accept/edit/reject drafts                 |             ❌             |            ✅            |                              ❌                              |        ❌        |
| Create, schedule, unschedule, cancel assessments; extend the closing time |             ❌             |            ✅            |                              ❌                              |        ❌        |
| Take an assessment                                                        |             ❌             |            ❌            |                              ❌                              |        ✅        |
| Review grades                                                             |         read-only          |            ✅            |     ✅ if _may review_ (not grades decided by a teacher)     |        ❌        |
| Send failed answers back to the AI                                        |             ❌             |            ✅            |                              ❌                              |        ❌        |
| Publish grades                                                            |             ❌             |            ✅            |                              ❌                              |        ❌        |
| Correct a grade after publishing                                          |             ❌             |            ✅            |                              ❌                              |        ❌        |
| Handle appeals                                                            |             ❌             |            ✅            | ✅ if _may handle appeals_ (not grades decided by a teacher) |        ❌        |
| Submit or withdraw an appeal                                              |             ❌             |            ❌            |                              ❌                              | ✅ (own answers) |
| View course analytics                                                     |             ❌             |            ✅            |                              ✅                              |        ❌        |
| View the gradebook `[R]`                                                  |         read-only          |    ✅ (+ CSV export)     |                              ✅                              |        ❌        |
| View the audit log                                                        |      ✅ (everything)       |     ✅ (own courses)     |                              ❌                              |        ❌        |
| View own results                                                          |             ❌             |            ❌            |                              ❌                              |        ✅        |

---

## 4. Subjects, courses and enrollment

### 4.1 Subjects `[D2.3, D2.9]`

- A **Subject** (e.g. "Web Applications") groups the courses of all academic years (2025/26, 2026/27…).
- Only the **Admin** creates subjects. They form a catalogue that mirrors the official study program.
- Every subject has a **language**: Serbian or English `[D7.2]`.
- The **question bank and the topic list belong to the subject**, not to a single course.
- Access to a subject's question bank: any teacher who teaches, or used to teach, at least one course of that subject. TAs have no access to the bank, but they see questions and rubrics while reviewing answers.

### 4.2 Courses

- A course belongs to exactly **one subject** and one academic term.
- A teacher who creates a course picks its subject from the catalogue and **automatically becomes its teacher**.
- A course created by the Admin must be given **at least one teacher** at creation.
- Only the Admin adds further teachers. Teachers cannot add other teachers.
- **Lifecycle** `[D2.2]`: **Active → Archived**.
  - A course can be archived only when **every** assessment in it is `DRAFT`, `FINALIZED` or `CANCELLED`.
  - An archived course is **read-only**: no new assessments, no edits, joining is turned off. Everyone keeps the read access they had.
  - Un-archiving: only by the Admin. `[R]`

### 4.3 Enrollment `[D2.1, D2.8]`

- **Students** join with the course's **join code**. The Admin can add a student directly if the code doesn't work.
- **TAs** are added by a teacher of the course or by the Admin.
- **Teachers** are added only by the Admin.
- **Join code rules:**
  - each course has one join code,
  - a code **always enrolls the person as a student**,
  - the teacher can turn joining **on/off** and **regenerate** the code, which makes the old code stop working,
  - joining is turned off automatically when the course is archived.
- **Late enrollment** `[D2.5]`:
  - assessments that are still `OPEN` can be taken under the normal rules,
  - assessments that closed before the enrollment are **not applicable** to that student: they don't count as missed and are left out of that student's gradebook.

### 4.4 Removing people `[D2.4, D2.8]`

- Removal is **soft**: the enrollment is marked inactive and nothing is deleted.
- A removed **student**:
  - loses access to the course, except **read-only access to their own published results**,
  - cannot be removed while they have an attempt in progress,
  - **cannot rejoin with the code**; only a teacher or the Admin can reactivate them,
  - does not get `MISSED` for assessments that close after the removal. `[R]`
- A removed **teacher or TA** loses all access, but their past decisions stay recorded under their name.
- The **last teacher** of an active course cannot be removed.

---

## 5. Course materials `[D3.7]`

- Materials (lecture notes, PDFs) belong to a **course** and are uploaded by its **teachers**.
- They are **visible to enrolled students** by default. A teacher can **hide** individual items.
- Hidden materials can still be used as a source for AI question generation.
- Supported format: **text-based PDF**. If no text can be extracted (e.g. a scanned document), the material is marked as unusable for question generation, but it can still be shown to students. `[R]`

---

## 6. Questions, question bank and rubrics

### 6.1 Question type `[D3.1]`

- **Open (free-text) questions only.** There is no multiple choice and no true/false.

### 6.2 Question attributes

- Every question has:
  - its text,
  - exactly **one topic** from the subject's topic list,
  - a **difficulty** (`easy` / `medium` / `hard`),
  - a **source** (`manual` / `ai`),
  - a **status**,
  - a **version**,
  - a **rubric**.
- **Topics** `[D3.6]` are a managed list per subject. Any teacher of the subject can add a topic.

### 6.3 Status `[D3.2]`

| Status     | Meaning                                                                        |
| ---------- | ------------------------------------------------------------------------------ |
| `draft`    | Work in progress (manual) or an unreviewed AI draft. Editable. Can be deleted. |
| `approved` | In the question bank. Can be added to assessments. **Immutable.**              |
| `rejected` | Only for AI drafts. Always has a rejection reason.                             |
| `archived` | Hidden when building new assessments. All history is kept. Can be restored.    |

- Only **approved** questions can be added to an assessment.
- Approved questions are **never deleted**, only archived.
- A manually written question can be approved by any teacher of the subject.

### 6.4 Versioning `[D3.3]`

- **Approved questions are immutable.** Any edit, including a rubric edit, creates a **new version**. The old version is kept and can still be read.
- An assessment points to a **specific question version**.
- Nothing updates automatically. A `DRAFT` assessment shows "a newer version is available", and the teacher can switch to it with one click.
- Past grades therefore always refer to the exact question and rubric the student saw.

### 6.5 Rubrics `[D3.4]`

- Every question has a rubric, and the rubric is **part of the question version**.
- A rubric consists of:
  - a **reference answer** (required): what a full-credit answer looks like,
  - **one or more criteria**, each with a description, a maximum number of points (> 0, a multiple of 0.5) and optional **grading notes** (e.g. "accept 'scale out' as a synonym").
- The grader can give any value from 0 to the criterion maximum, in steps of 0.5 `[D6.1]`.

### 6.6 Points `[D3.5]`

- A question's points = **the sum of its rubric criteria maximums**.
- An assessment uses these points as they are. There is no per-assessment weighting or scaling. To change a question's points, create a new version.

### 6.7 Copying and reuse

- Questions are reused across academic years through the **subject's shared bank** `[D2.3]`.

---

## 7. AI question generation

**MVP** `[D10.6]`. The details below were agreed in the final review `[R]`.

1. A **teacher** selects one or more materials of a course they teach and requests questions:
   - the number of questions: **default 20**, the teacher can set any number from **1 to 30** per request,
   - the difficulty mix,
   - optionally, one or more topics from the subject's topic list.
2. A background job asks the AI to produce **drafts** in the **subject's language**. Each draft contains:
   - the question text,
   - the reference answer,
   - a proposed rubric (criteria with maximum points in multiples of 0.5),
   - the difficulty,
   - a topic chosen from the subject's topic list (left empty if none fits),
   - a **citation** of the passage in the material it is based on, so the teacher can check that it isn't invented.
3. AI output is validated using the same rules as rubrics (§6.5). Invalid drafts are discarded, and the job retries within its attempt limit.
4. Drafts land in the subject's question bank with status `draft` and source `ai`.
5. For each draft, the teacher can:
   - **accept** it → `approved`,
   - **edit** it, then accept it,
   - **reject** it, with a required reason: `too easy`, `not in material`, `ambiguous`, `incorrect` or `other`, plus an optional comment.

   A draft without a topic must get one before it can be approved.

6. **No AI-generated question reaches a student without teacher approval** (from the original spec).
7. Rejection reasons and acceptance rates are stored and shown on the Admin's AI dashboard (§20.2), where they are used to improve the generation prompts.
8. The Admin can turn question generation off globally.

---

## 8. Assessments

### 8.1 Settings

| Setting                | Rule                                                                                                                                                                                            |
| ---------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Title                  | Required                                                                                                                                                                                        |
| Questions              | The teacher selects them from the subject's question bank: **at least 1**, at most **all approved questions** of the subject `[R]`. Questions can be AI-generated (§7) or written manually (§6) |
| Opening / closing time | `opens_at` < `closes_at`                                                                                                                                                                        |
| Time limit             | **Optional** `[D4.2]`. If set, it can't be longer than the time between opening and closing                                                                                                     |
| Question order         | Fixed or shuffled per student                                                                                                                                                                   |
| Appeal window          | 1–30 days, default 7 `[D9.1]`                                                                                                                                                                   |

- Every student gets **exactly one attempt** `[D4.1]`.
- **Every student gets the same questions.** Only their order may differ, if the shuffle setting is on `[R]`. Harder questions can be worth more points (§6.6).
- Every assessment is for **all students** of the course `[D5.5]`.

### 8.2 Lifecycle

```
DRAFT ──► SCHEDULED ──► OPEN ──► CLOSED ──► GRADING ──► IN_REVIEW ──► PUBLISHED ──► FINALIZED
  ▲            │          │         │          │            │
  └────────────┘          └─────────┴──────────┴────────────┴──► CANCELLED
   (unschedule, before opens_at)
```

| State         | Meaning                                                                                                                        | Transition out                                                                                               |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------ |
| **DRAFT**     | Being built. Invisible to students. Can be deleted                                                                             | Teacher schedules it (§8.3 checks)                                                                           |
| **SCHEDULED** | Students see the title, times and time limit, never the questions. **Locked** `[D4.3]`                                         | Automatic at `opens_at` → OPEN; or teacher moves it back to DRAFT (any time before `opens_at`)               |
| **OPEN**      | Students can start their attempt. Questions and settings are locked                                                            | Automatic at `closes_at` → CLOSED; or teacher cancels                                                        |
| **CLOSED**    | No new attempts. In-progress attempts are auto-submitted once their grace period ends. Students who never started get `MISSED` | Automatic → GRADING; or teacher cancels                                                                      |
| **GRADING**   | Empty answers get 0. All other answers are queued for AI grading `[D4.5]`                                                      | Automatic once every queued answer has a suggestion or has fallen back to manual grading; or teacher cancels |
| **IN_REVIEW** | Teachers and TAs review                                                                                                        | Teacher publishes (§15); or teacher cancels                                                                  |
| **PUBLISHED** | Students see their results. The appeal window is open                                                                          | Automatic → FINALIZED (§17)                                                                                  |
| **FINALIZED** | Everything is locked. Results are in the gradebook                                                                             | Final state                                                                                                  |
| **CANCELLED** | The assessment was voided                                                                                                      | Final state                                                                                                  |

### 8.3 Scheduling checks (`DRAFT → SCHEDULED`) `[D4.7]`

- At least one question.
- `opens_at` is in the future, and `closes_at` is after `opens_at`.
- The time limit (if set) is not longer than the time between `opens_at` and `closes_at`.
- The course is active.

### 8.4 Editing rules `[D4.3]`

- Only `DRAFT` assessments can be edited. To change a `SCHEDULED` assessment, the teacher moves it back to `DRAFT` (allowed any time before `opens_at`), edits it and schedules it again.
- While `OPEN`, the closing time can only be **extended, never shortened**. Students are notified.

### 8.5 Cancellation `[D4.4]`

- A teacher can cancel an assessment that is `OPEN`, `CLOSED`, `GRADING` or `IN_REVIEW`. A written reason is required.
- Cancellation is not possible after `PUBLISHED`, because students have already seen their grades.
- On cancellation:
  - submissions are kept for the audit trail,
  - AI grading still in the queue is stopped,
  - the assessment never appears in the gradebook,
  - students are notified.
- `DRAFT` assessments are deleted, not cancelled.

### 8.6 Results release `[D4.6]`

- **Publishing is the release.** There is no separate release date.

---

## 9. Taking an assessment

### 9.1 Personal deadline `[D5.2, D5.4]`

```
personal_deadline = min(started_at + time_limit, closes_at)      # without a time limit: closes_at
```

- There are **no late submissions** and **no individual exceptions** (extra time or extensions).
- The platform is online, so problems are solved **between the student and the teacher, outside the platform**.
- The **start screen shows the real available time** before the student confirms. For example: 10 minutes, if a 45-minute test is started at 21:50 and closes at 22:00.
- The server enforces the deadline. The browser only displays a countdown.

### 9.2 During the attempt `[D5.3]`

- **Autosave** every few seconds and on every change.
- **Grace period:**
  - saves arriving up to **30 seconds** after the personal deadline are accepted (network delay),
  - later saves are rejected,
  - when the deadline passes, the attempt is auto-submitted with the last saved answers.
- All questions are shown on **one page**. The student can move between them freely and change any answer until submitting.
- **Submitting** requires a confirmation. After that, nothing can be changed (no "un-submit").
- **Maximum answer length:** 3,000 characters, shown as a counter.
- Answers may be left empty.

### 9.3 Submission states `[D5.1]`

```
NOT_STARTED ──► IN_PROGRESS ──► SUBMITTED ──► GRADED ──► PUBLISHED
     │
     ├──► MISSED            (never started by the time the assessment closed: score 0)
     └──► NOT_APPLICABLE    (enrolled after the assessment closed)
```

- An auto-submitted attempt is a normal `SUBMITTED` attempt, marked **auto-submitted**.
- A `MISSED` submission scores **0**. It is not sent to the AI, not reviewed and **cannot be appealed**.
- `NOT_APPLICABLE` submissions don't appear in that student's gradebook.

### 9.4 Proctoring `[D5.6]`

- There is **no** proctoring or browser lockdown. It is out of scope.
- Integrity relies on identical-answer detection, manipulation flags and the teacher's judgment (§13).

---

## 10. Scoring

- **Point step:** 0.5 for everything: criterion maximums, AI suggestions and human grades `[D6.1]`.
- **Question score** = the sum of its criterion points `[D6.2]`.
- **Assessment score** = the sum of its question scores. `MISSED` = 0.
- The **percentage** = assessment score ÷ maximum points × 100, shown with at most one decimal (e.g. 35/40 = 87.5%).
- There is **no pass mark** and no passed/not passed label `[D6.3]`.
- There is **no course-level grade**. The gradebook shows points per assessment, and final marks are calculated outside the platform `[D6.4]`.

---

## 11. AI grading

### 11.1 Input

For each non-empty answer, the AI receives:

- the question,
- the rubric with its grading notes,
- the reference answer,
- the subject's language,
- the student's answer, **anonymized** (no name, no ID) and clearly marked as **untrusted data**.

### 11.2 Output

- Points per criterion, each with a short justification.
- Feedback text for the student, in the subject's language.
- A confidence score (0–1).
- Flags: `suspected_manipulation`, `off_topic`, `wrong_language`.

### 11.3 Validation

- Every rubric criterion is scored exactly once.
- Each criterion's points are within `[0, max]`.
- Points that are not a multiple of 0.5 are **rounded to the nearest 0.5, and the rounding is logged**, rather than retried `[D6.1]`. The total is then recalculated from the rounded criteria.
- Feedback is non-empty and within a length limit.

### 11.4 Special cases

- **Empty answers** (empty or whitespace only) get **0 points with no AI call**. They go to the _empty answers_ group `[D7.1]`.
- **Language** `[D7.2]`:
  - answers are expected in the subject's language,
  - for Serbian, both **Latin and Cyrillic** script are accepted,
  - an answer in another language is flagged `wrong_language`.
- **Retries:** up to **3 attempts** on invalid output or temporary errors. After that, the answer goes to **manual grading**. This hard limit means a bug can't cause runaway AI costs.
- **Sending failed answers back to the AI** `[D7.6]`:
  - while the assessment is `IN_REVIEW`, a teacher can send answers in _manual grading_ back to the AI **once**, with the normal 3-attempt limit,
  - answers that already have a suggestion are never re-graded.

### 11.5 Confidence `[D7.3]`

- One **global** threshold, set by the Admin. Default **0.70**.
- The AI's self-reported confidence is **not a reliable probability**. It is used only as one routing signal, and its reliability is measured on the Admin AI dashboard (§20.2).

### 11.6 Traceability

- Every suggestion stores the model, the prompt version, the token counts and the time, so any grade can be traced back exactly.
- Suggestions are never overwritten. A suggestion and the final grade are stored separately.

---

## 12. Review routing `[D7.4]`

Each answer gets a route. When several rules match, the **strongest route wins**: _manual > flagged > individual > bulk_. Empty answers are always in the _empty_ group.

| Condition                                                                                                 | Route                                                     |
| --------------------------------------------------------------------------------------------------------- | --------------------------------------------------------- |
| AI failed after 3 attempts                                                                                | **Manual grading**                                        |
| AI flag `suspected_manipulation`, **or** the keyword check matched (keyword lists in Serbian and English) | **Flagged:** individual review with a warning             |
| Very short answer (under 20 non-whitespace characters)                                                    | **Individual review**                                     |
| Flag `wrong_language` or `off_topic`                                                                      | **Individual review**                                     |
| Confidence below the threshold                                                                            | **Individual review**                                     |
| Identical answers to the same question received different suggestions (§13.1)                             | **Individual review**                                     |
| Empty answer                                                                                              | **Empty answers group:** 0 points, confirmed in one click |
| Everything else                                                                                           | **Bulk approval**                                         |

---

## 13. Consistency and integrity

### 13.1 Identical answers `[D7.5]`

- Answers to the same question are compared after **lowercasing, trimming and collapsing whitespace**.
- If identical answers receive different AI suggestions, **all of them** go to individual review.
- Identical answers **longer than 50 characters** from **different students** get the note **"identical to another student's answer"**. This is **information for the teacher only**, with no automatic penalty.

### 13.2 Manipulation attempts `[D8.8]`

- The platform only **flags and logs** manipulation attempts. The reviewer grades the answer on its actual content.
- Any disciplinary consequences are handled **outside the platform**.

---

## 14. Human review

### 14.1 Review screen `[D8.1]`

- Review is done **by question**: all answers to one question, one after another.
- **Student names are hidden** until publishing.
- For each answer, the reviewer sees:
  - the question, the rubric with grading notes, and the answer,
  - the AI's points and justification per criterion,
  - the suggested feedback, the confidence and any flags,
  - the "identical answer" note, if there is one.
- Answers are grouped by route: _manual, flagged, individual, empty, bulk_.

### 14.2 Reviewer actions `[D8.2]`

- **Approve:** the suggestion becomes the grade unchanged.
- **Change:** the reviewer edits points **per criterion** (never only the total) and/or the feedback text.
- **Grade manually:** the reviewer gives per-criterion points and writes feedback. Used when there is no suggestion.
- A comment explaining a change is **optional**.

### 14.3 Bulk approval `[D8.4]`

- Only answers in the **bulk** and **empty** groups can be approved in bulk.
- Bulk approval works within one question at a time.
- The bulk list shows each answer's text and suggested points, so the reviewer can skim before confirming.
- Each approved answer is recorded as a separate decision by that reviewer.

### 14.4 Changing a grade before publishing `[D8.3]`

- Anyone with review rights may change a grade, and the latest decision counts.
- **A TA cannot change a grade decided by a teacher.** A grade counts as decided by a teacher if its latest decision was made by a teacher.
- **Two reviewers at once:** if two reviewers edit the same answer, the **second save is rejected** with "This grade was changed by someone else, reload" (optimistic locking).
- Every decision records who made it, when, and whether it differs from the AI suggestion.

---

## 15. Publishing and corrections after publishing

### 15.1 Publishing `[D8.6]`

- Only a **teacher** can publish, and only when **every** answer has a final grade.
- Publishing applies to the **whole assessment at once** and **can't be undone**.
- On publish:
  - totals are calculated,
  - student names become visible to reviewers,
  - students are notified,
  - the appeal window starts.

### 15.2 What students see `[D8.5]`

- Points per criterion and the feedback text (as approved or edited by the reviewer).
- The **total as achieved points / maximum points** (e.g. **35/40**) and the **percentage** (e.g. **87.5%**) `[R]`.
- The AI's per-criterion justifications are **internal**, for reviewers only.
- Every result page shows the notice: _"An AI suggested this grade; it was reviewed and approved by your teacher."_

### 15.3 Corrections after publishing `[D8.7]`

- While the assessment is `PUBLISHED`, a teacher can correct a grade, **up or down**.
- A reason is required, and the student is notified.
- An answer with an **open appeal** cannot be corrected this way. The appeal must be resolved instead. `[R]`
- Once the assessment is `FINALIZED`, no changes are possible.

---

## 16. Appeals `[D9.1–D9.3]`

- **When:** during the appeal window, which starts at publishing.
- **What:** a **specific answer**, with a written reason (required). There is **one appeal per answer**, and a student may appeal several answers of the same assessment. `MISSED` submissions cannot be appealed.
- **Withdrawal:** the student can withdraw an open appeal. A withdrawn appeal can't be resubmitted.
- **Who handles it:**
  - any teacher of the course, or a TA with _may handle appeals_,
  - an appeal on a grade **decided by a teacher** can only be handled by a teacher,
  - the AI is never involved,
  - the handler sees the student's identity.
- **Outcome:**
  - **kept** or **changed**, always with a written response,
  - a change is entered per criterion, and the old and new scores are recorded,
  - the student is notified.
- **An appeal can only keep or raise a grade, never lower it** `[D9.2]`. Lowering a grade is only possible through a teacher's correction (§15.3).
- There is no deadline for handling appeals. Teachers are reminded (§18).

---

## 17. Finalization and gradebook `[D9.4]`

- When the appeal window has ended **and** no appeals are open, the assessment automatically becomes **FINALIZED**.
- A teacher cannot finalize early.
- After finalization, everything is locked: no corrections and no appeals.
- The **gradebook** shows finalized results per student and per assessment: points and percentage, with `MISSED` shown as 0 and marked as missed. It can be exported to **CSV**.

---

## 18. Notifications `[D10.1]`

All notifications are delivered **in-app and by email**. There are no notification settings in the MVP.

| Recipient                                  | Event                                                                                                                                                                                                                             |
| ------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Student                                    | Assessment scheduled · scheduled assessment withdrawn (moved back to `DRAFT`) · closing time extended · 24 h before closing (if not yet submitted) · assessment cancelled · results published · grade corrected · appeal resolved |
| Teacher, and TAs with _may review_         | AI grading finished, review ready                                                                                                                                                                                                 |
| Teacher, and TAs with _may handle appeals_ | New appeal · appeal window ended with appeals still open                                                                                                                                                                          |
| Teacher                                    | Question generation finished                                                                                                                                                                                                      |

---

## 19. Audit log `[D10.2]`

- Every significant change is recorded, including changes made by the **AI** and by the **system** (scheduled jobs). Each entry records:
  - the actor (user / AI / system),
  - the entity,
  - the action,
  - the old value → the new value,
  - the timestamp.
- The log is **append-only**. Nobody can edit or delete an entry, not even the Admin.
- **Who can read it:** the Admin sees everything, and teachers see the log of their own courses. TAs and students can't see it.
- **Examples of what gets logged:**
  - assessment state transitions,
  - AI suggestions and roundings,
  - grade decisions and corrections,
  - publishing and appeal outcomes,
  - closing-time extensions and cancellations,
  - enrollment and account-type changes,
  - AI settings changes.

---

## 20. Analytics `[D10.3]`

### 20.1 Teachers and TAs: how the class is doing

Per assessment:

- **per question:** average score and score distribution (questions everyone fails or nobody fails),
- **per topic:** averages (weak areas),
- **per criterion:** which rubric criteria students miss most often.

Teachers and TAs **don't see AI statistics**. They use the system, they don't maintain it.

### 20.2 Admin: AI performance and cost

The Admin sees aggregated statistics, with **no student identities and no answer texts** `[R]`.

- **Grading agreement:**
  - % of suggestions approved unchanged,
  - the average difference between the AI suggestion and the final score,
  - agreement per course, per assessment and per question.
- **Routing and failures:** the share of answers in each route, failures, retries and manual-grading fallbacks.
- **Confidence vs. agreement:** how well the AI's confidence matches reality.
- **Cost:** token usage and cost per assessment and per course, and latency.
- **Question generation:** acceptance rate and rejection reasons.

### 20.3 Students

- Students see **only their own results** `[D10.3]`.

---

## 21. Transparency and data

- **Before the test** `[D10.4]`, the start screen of every assessment says that answers will be graded with AI assistance and reviewed by a teacher.
- **After publishing**, every result page shows the AI notice (§15.2).
- **Data minimization:** the AI never receives student names or IDs.
- **Anonymous grading:** reviewers don't see identities until publishing.
- **Data retention** `[D10.5]`:
  - the MVP keeps all data indefinitely,
  - a real deployment would need a retention policy that follows faculty rules and the GDPR,
  - this is a **known limitation**, not something the MVP implements.

---

## 22. Stretch goals `[D3.8]`

Rules for features built only if time allows.

| Feature                            | Rules                                                                                                                                                                                                                              |
| ---------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Bulk correction** `[D8.9]`       | The teacher selects answers of one question (by hand, or by filtering on a word or phrase) and applies a points change to one criterion. Each affected grade is recorded as a separate decision. The AI never selects the answers. |
| **Semantic similarity**            | Answers from different students that are very similar in meaning are flagged as information for the teacher. There is never an automatic penalty.                                                                                  |
| **Student progress dashboard**     | A student's own results over time and by topic, with links to the relevant materials.                                                                                                                                              |
| **Course material Q&A assistant**  | Rules to be defined when picked up.                                                                                                                                                                                                |
| **Business-hours-aware reminders** | Rules to be defined when picked up.                                                                                                                                                                                                |

---

## 23. Deferred ideas

These were discussed and intentionally left out of Phase 1. They can be revisited later.

| Idea                                                                                     | Origin |
| ---------------------------------------------------------------------------------------- | ------ |
| Make-up tests; limiting an assessment to selected students (others get `NOT_APPLICABLE`) | D5.5   |
| Weighted course grade and conversion to the 5–10 scale                                   | D6.4   |
| Per-course confidence threshold set by the teacher                                       | D7.3   |
| Rubric performance levels per criterion                                                  | D3.4   |
| TAs drafting questions for teacher approval                                              | D1.2   |
| Browser signals during the test (tab switches, pastes)                                   | D5.6   |
| "Second pair of eyes": the original grader can't handle the appeal                       | D9.3   |
| Notification settings (turning email off per event)                                      | D10.1  |
| Class average and distribution visible to students                                       | D10.3  |

---

## 24. Removed from the original spec

| Removed                                                     | Reason                                                                                                                                                 |
| ----------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Admin acting as a teacher, reviewing or publishing grades   | Separation of duties: grades are academic decisions `[D1.1]`                                                                                           |
| Purely per-course roles                                     | Replaced by account types plus course roles `[D2.6, D2.7]`                                                                                             |
| Multiple choice and true/false, and their automatic grading | Only open questions `[D3.1]`                                                                                                                           |
| Separate per-assessment points / scaling                    | Points come from the rubric `[D3.5]`                                                                                                                   |
| Multiple attempts, "best/last counts"                       | No feedback between attempts, doubles the review work `[D4.1]`                                                                                         |
| Editing a `SCHEDULED` assessment                            | It must go back to `DRAFT` `[D4.3]`                                                                                                                    |
| Separate results release date                               | Publishing is the release `[D4.6]`                                                                                                                     |
| Late policy, late window, late penalties                    | No late submissions `[D5.2]`                                                                                                                           |
| Individual exceptions (extra time, extensions)              | Problems are solved outside the platform `[D5.4]`                                                                                                      |
| Pass mark and pass-boundary routing (±5 pp)                 | Passing is decided outside the platform `[D6.3]`                                                                                                       |
| The `empty` AI flag                                         | Empty answers never reach the AI `[D7.1]`                                                                                                              |
| AI statistics for teachers                                  | Moved to the Admin dashboard `[D10.3]`                                                                                                                 |
| Question generation as a stretch goal                       | Moved into the MVP `[D10.6]`                                                                                                                           |
| Question pools (a random subset of questions per student)   | Every student gets the same questions, with only the order shuffled. This is the fairest option, because questions can be worth different points `[R]` |

---

## 25. Open questions outside this document

> **Updated:** 15 December 2026. All four questions listed here on 23 November 2026 are resolved.

| Question                                    | Outcome                                                                                                                                                                                                                                                                                                                                        |
| ------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Pilot with a real class**                 | **Not planned.** The AI is evaluated by the developer acting as a teacher: uploading lecture PDFs, reviewing the generated questions, and checking the AI's grading suggestions on a small self-made set of answers (spec §19.4). A real pilot remains an optional extension; it would require the teacher's agreement and informing students. |
| **Grading quality in Serbian**              | Checked as part of that evaluation, with answers in both English and Serbian (spec §19.4). Whatever the result, every grade is still approved by a human (§1).                                                                                                                                                                                 |
| **Technical review of spec sections 13–19** | **Done** (11–15 December 2026). Each spec section lists its decisions (spec §13.4, §14.6, §15.4, §16.8, §17.8, §18.9, §19.6). The container registry is **Amazon ECR**; the development plan was re-estimated to about 7 months, including AI question generation in the MVP (spec §19.3).                                                     |
| **Update `01-learning-platform.md`**        | **Done.** Sections 1–12 were aligned with this document on 23 November 2026, and sections 13–19 were reviewed against it.                                                                                                                                                                                                                      |

The technical review did **not change any business rule** in this document. Its decisions only define how these rules are implemented.
