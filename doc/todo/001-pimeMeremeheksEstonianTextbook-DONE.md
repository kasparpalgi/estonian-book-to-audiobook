> Run with: Opus 5.5 / max
> Machine: mac

# Õpime Meremeheks Estonian textbook

## Original Requirement

[NEVER REMOVE]

/doc/[opime-madruseks.zip](http://opime-madruseks.zip)

Unzip the audiobook and first create text version and then think how to make best version of text that I copy to elevenlabs to create audiobook. Maybe complex parts repeat 2-3 times? Ask after each sections some questions? Thinking time. Answer. How else make it best way to learn think. End result decent text to copy to Elevenlabs, Let Opus 5.5 subagent do it and review and find ways to impove and then improve. Final result shall be something brilliant using best teachers and audio textbooks practices.

_From Kanban card `5c57c6dd-ec07-4957-8a44-67ed29957c28`, moved to the agent list._

_GitHub issue #1 — end the commit subject with `(#1)`._

## Results

**Summary** — The zip was not on `master`. It was on branch `app-v1` (commit `e1049fd`): 14 photos of pages 109–125, with pages 111 and 117–118 missing.
- `doc/opime-madruseks/tekst.md` is a faithful transcript. It was drafted with Apple Vision OCR and every doubtful word was checked on high-resolution crops. Book typos are corrected and listed. The book's English errors are footnoted.
- `doc/opime-madruseks/rajad/` holds 29 ElevenLabs v4 tracks, about 101,600 characters, written by an Opus 5.5 subagent from a teaching brief:
  - the same shape in every track
  - retrieval: Küsimus → `[long pause]` → Vastus
  - each key fact spaced over 3–5 tracks
  - command drills from English to Estonian and back
  - scenarios and memory hooks
  - two review tracks that mix topics
- `doc/opime-madruseks/README.md` says how to generate the audio and how the course teaches, and has the track table and the verified v4 facts.
- `doc/opime-madruseks/check_tracks.py` checks that tracks are ready for ElevenLabs.
- An independent Opus reviewer reviewed draft 1. Applying that review (the request's "review … and then improve") is split into follow-up **003**, because this session ran out of context.

**Files changed**
- Created: `doc/opime-madruseks/{tekst.md,README.md,check_tracks.py,rajad/*.txt}`, `doc/todo/002-opimeMadruseksMissingPages.md`, `doc/todo/003-opimeMadruseksReviewAndImprove.md`
- Renamed: this file

**Verification**
- Checker: 29 of 29 tracks ok, with 0 errors and 0 warnings.
- I spot-checked these tracks against `tekst.md`, and all match:
  - pilot ladder (text vs figure values)
  - cement box
  - fire classes
  - shore-connection table
  - the three IMO phrases the book gets wrong
  - the tug command where port and starboard are swapped
- The doubtful "15 mm" (p. 113) was checked on the photo and is printed that way.
- No app code changed, so `npm test` and the build were not run.

**Deviations**
- The zip was not at `/doc/` on `master`; it came from `app-v1`. It was not committed again (35 MB).
- Pages 111 and 117–118 were never photographed. Follow-up 002 needs the user to photograph them.
- Review fixes and final polish are in follow-up 003.
- The draft is 101,600 characters against the planned 60,000–85,000. Follow-up 003 trims it to about 90,000.
- No audio was generated. There is no API key here, and the user pastes the tracks into ElevenLabs.
- `package.json` has no version field, so there was no version bump.
- **The repo is public, and `tekst.md` reproduces copyrighted textbook pages.** The photos were already public on `app-v1`. Consider making the repo private.
- Follow-up numbers 002 and 003 may not match GitHub issue numbers.
