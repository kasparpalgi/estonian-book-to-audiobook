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
