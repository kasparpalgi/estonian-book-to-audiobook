> Run with: Opus 5.5 / high
> Machine: karel

# Õpime madruseks: add the missing pages 111, 117 and 118

## Original Requirement

[NEVER REMOVE]

> Run with: Opus 5.5 / high

# Õpime madruseks: add the missing pages 111, 117 and 118

## Original Requirement

Follow-up of task 001 (`doc/todo/001-pimeMeremeheksEstonianTextbook-DONE.md`), whose request was:

> Unzip the audiobook and first create text version and then think how to make best version of text that I copy to elevenlabs to create audiobook. Maybe complex parts repeat 2-3 times? Ask after each sections some questions? Thinking time. Answer. \[…\] Final result shall be something brilliant using best teachers and audio textbooks practices.

The photos in `opime-madruseks.zip` skip three pages of the book:

- **p. 111**: the helm orders (roolikäsklused, English and Estonian), the core of "Käsklused roolimehele".
- **pp. 117–118**: stopping a leak (soft and hard patch, wooden wedges and plugs) and the start of the cement box that p. 119 continues.

**Before running:** photograph these three pages and add them to the repo, for example as `doc/opime-madruseks-lk111-118.zip`.

Then:

1. Transcribe them into `doc/opime-madruseks/tekst.md`, replacing the two "PUUDU" sections.
2. Add matching tracks to `doc/opime-madruseks/rajad/` with the same method and rules as the existing ones (see `doc/opime-madruseks/README.md`): a helm-order track with a drill right after the helmsman track, and a leak-stopping track before the cement-box track. Renumber the files so the order stays right, and add the helm orders to the review and drill tracks.
3. Update the track table in `doc/opime-madruseks/README.md`.

*GitHub issue #3 — end the commit subject with* `(#3)`*.*

_From Kanban card `186b9fe9-548a-4e18-aa26-e3828993eb30`, moved to the agent list._

_GitHub issue #3 — end the commit subject with `(#3)`._

## Results

**Summary** — Blocked: the photos of pages 111, 117 and 118 are not in the repo, so there is nothing to transcribe.
No transcript text or tracks were added. The course only teaches what the book says, and filling the gap from
general seamanship knowledge would break that rule.

**What I need from you**
1. Photograph pages **111, 117 and 118**: one page per photo, flat, with the page number visible.
2. Commit them to `master` as `doc/opime-madruseks-lk111-118.zip`.
3. Move the card back to the agent list. Steps 1–3 at the top can then run as written.

Run this before task 004 if you can: it adds and renumbers tracks, and 004 reviews the whole course.

**Where I looked**
- All branches and the full git history: the only photos are in `doc/opime-madruseks.zip` on `app-v1` (`e1049fd`).
- That zip, opened again: 14 photos, showing pages 109, 110, 112–116 and 119–125.
- GitHub issue #3: no attachments or comments.
- Downloads, Pictures, Documents and Desktop on this machine, by file name: nothing. The Immich photo backup was
  not opened, because it is a private photo library.

**Files changed**
- Modified: `doc/opime-madruseks/README.md` (the link to this task pointed to a renamed file; it now points to issue #3)
- Renamed: this file

**Verification**
- Track checker: 29 files, 0 failing (tracks unchanged).
- No app code changed, so `npm test` and the build were not run.

**Deviations** — Steps 1–3 not started, for the reason above. `package.json` has no version field, so no version bump.
