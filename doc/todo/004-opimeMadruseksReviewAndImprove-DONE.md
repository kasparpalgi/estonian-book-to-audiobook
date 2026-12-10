> Run with: Opus 5.5 / high

# Õpime madruseks: apply the independent review, final polish

Finishes task 001 (`doc/todo/001-pimeMeremeheksEstonianTextbook-DONE.md`). The first session ran out of
context after the first draft. Original request:

> Unzip the audiobook and first create text version and then think how to make best version of text that I
> copy to elevenlabs to create audiobook. Maybe complex parts repeat 2-3 times? Ask after each sections some
> questions? Thinking time. Answer. How else make it best way to learn think. End result decent text to copy
> to Elevenlabs, Let Opus 5.5 subagent do it and review and find ways to impove and then improve. Final result
> shall be something brilliant using best teachers and audio textbooks practices.

## State

- `doc/opime-madruseks/tekst.md` is the transcript of pp. 109–125. It is the only allowed source of facts.
- `doc/opime-madruseks/rajad/` holds the first draft: 29 tracks, about 101,600 characters, written by an Opus subagent.
- `doc/opime-madruseks/README.md` explains the method and lists the tracks.
- Every track passes `python3 -I doc/opime-madruseks/check_tracks.py doc/opime-madruseks/rajad`.
- The independent Opus review of the draft is in **"Review of draft 1"** at the end of this file.

## Steps

1. If "Review of draft 1" is missing, start by spawning an independent, read-only Opus reviewer. It acts as
   Estonian editor, maritime instructor, learning scientist and ElevenLabs v4 engineer. It reports:
   - A. must fix
   - B. should fix (items that can be cut with no loss are marked CUT)
   - C. could improve
   - D. a coverage matrix
   - E. the top 5 ideas

   Each item gives the file, an exact quote and the replacement text.
2. Have an Opus subagent apply the review:
   - every A item
   - B items unless they conflict with fidelity
   - CUT items, bringing the total to about 90,000 characters
   - the E ideas that fit in that length

   Never cut a key fact, a spaced repetition of a key fact, a question, or the only drill of a command.
3. Have a second, fresh reviewer look at the changed tracks only, then fix what it finds. The request asks for
   review, then improve.
4. Lead check: run the checker, then read every track that changed against `tekst.md`. Update the README total,
   and update the track table if any file was added or renamed.
5. Append Results, rename this file to `-DONE.md`, commit on the runner branch, open the PR.

## Rules that stay (from the writer brief)

- No invented content. Pages 111 and 117–118 are missing (follow-up 002), and the tracks say so.
- Plain text only. No digits or symbols: numbers, units and abbreviations are written as Estonian words.
  The only tags allowed are `[pause]`, `[short pause]` and `[long pause]`, with no more than about 40 per track.
  Each track stays under 5,000 characters, and its first line is the spoken title "Õpime madruseks. Rada N. …".
- Each track has the same shape: warm-up, then short parts each with *Küsimus … [long pause] Vastus …*,
  then a summary, then a teaser for the next track.
- English commands are kept as printed. The exceptions are the three that `tekst.md` footnotes, which are taught
  in their IMO form. Where the book contradicts itself (pilot ladder text vs figure), give both values and name
  the source of each.

## Lead decisions already made

- The pilot-ladder figure labels "3 to 7 metres…" and "Recommended 9 metre mark" are not explained by the book.
  Drop them, or mention them once as unexplained figure labels with no quiz question.
- "Vesiklaas" (p. 116) and "vedelklaas" (p. 119) are the same substance. Say so once.
- If the review finds "mälukonks" unnatural, use one natural Estonian term everywhere instead.
- Track 00's course map and every "Järgmisel rajal …" teaser must match the actual files.
- "15 mm" stanchion holes (p. 113) is printed so in the book. This was checked on the photo.

## Review of draft 1

_GitHub issue #4 — end the commit subject with `(#4)`._

_From Kanban card `7c9193c9-268a-42ef-a38d-a48ad564ad1d`, moved to the agent list._

## Results

**Summary** — "Review of draft 1" was empty, so the run started at step 1. The course got two independent Opus
reviews, and the fixes from both are applied. It is now 29 tracks and 98,238 characters (was 101,632).
- **Review 1** (fresh Opus reviewer): 24 must-fix, 24 should-fix, 8 could-improve, a coverage matrix and 5 ideas.
  An Opus subagent applied all of it, plus corrections from the lead check.
- **Review 2** (second fresh Opus reviewer, changed tracks only): 1 must-fix and 21 should-fix. All applied.
- **Errors fixed, the ones that matter most:**
  - Engine-room fire was drilled as "seal, then everyone out". It is now *välja, kinni, gaas, kontroll*.
  - "Check always means braking" was false (*Check the anchor position*).
  - *Poller* is now *pollar*, *tsilinder* (a top hat) is gone, and so is *mälukonks* (now *Jäta meelde*).
  - "Use anything at hand" on a fire, and foam next to electronics, were not in the book.
  - Text and figure disagree on the pilot ladder's long steps and on 15 mm holes for 32 mm stanchions. Both values are given.
- **New teaching:**
  - summaries you finish aloud (`09`, `12`, `16`, `20`)
  - one watch told as a story (`26`)
  - alarms recognised by rhythm (`12`, `27`)
  - the cabin routine as a step-by-step chain (`13`)
  - commands that were heard only once now return in the drills (`07`, `28`)

**Files changed**
- Modified: all 29 files in `doc/opime-madruseks/rajad/`, `doc/opime-madruseks/README.md`
- Renamed: this file. No track was added or renamed, so the README track table is unchanged.

**Verification**
- `check_tracks.py`: 29 files, 0 failing. Longest track `26` (4,994 characters), most tags `07` (39).
- Lead check: every changed track read in full against `tekst.md`, before review 2's fixes. Those 22 replacements
  were then checked one by one.
- Script check against draft 1: no track has fewer answer pauses, and no English command is gone.
- Every "Järgmisel rajal" teaser and the course map in `00` match the files.
- No app code changed, so `npm test` and the build were not run.

**Deviations**
- **98,238 characters, not about 90,000.** Review 1 measured about 95,000 as the floor without cutting key facts,
  questions or drills. The new exercises add about 4,000 and were kept, because they teach the most.
- Cut although the book has them: IFEX pressures, valve time and drop sizes, and most bilge and sewage flange
  dimensions. No question asked for them, and they are still in `tekst.md`.
- **No audio was generated.** Pause length, the English accent and the unfinished sentences need a listen.
  README says to generate `00`, `07` and `20` first.
- Pages 111 and 117–118 are still missing (issue #3). Adding them renumbers the tracks.
- `package.json` has no version field, so no version bump.
