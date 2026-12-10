> Run with: Opus 5.5 / xhigh
> Machine: karel

# Creatw mp3 of textbook

## Original Requirement

[NEVER REMOVE]

See previous few todo tasks and see where are the sailot textbook's chapters, I want now them into mp3.

For that I have open on Mac's Chrome's Claude extension tabgroup <https://elevenlabs.io/app/speech-synthesis/text-to-speech> and logged in. Move from there and pick that best Estonian model - it was some Finnish model that was used previously on this project but not sure what settings. I think somewhere documented but if not then find out the best and document and point me also where you documented. 

Anyway, create in that browser one by one each chapter as mp3 and download to this repo so I have all the chapters as mp3 in this repo.

_From Kanban card `38c5e70d-150d-4b58-aa9b-8b3b3de4b9db`, moved to the agent list._

_GitHub issue #6 — end the commit subject with `(#6)`._

## Results

**Summary**: 6 of 29 tracks are MP3s in [`doc/opime-madruseks/mp3/`](../opime-madruseks/mp3/): `00`, `01`, `02`, `03`,
`07` and `20`. The other 23 wait for ElevenLabs credits.

- **Settings used:** Emppu – Deep Finnish Narrator, Eleven v4, Estonian, stability 50%, similarity 75%,
  clone strength 0%, MP3 44.1 kHz 128 kbps.
- **Where they are documented:** `SPEC.md` ("EXACT ElevenLabs settings") and `src/config.ts` already had them.
  They are now also in step 1 of "Make the audio" in `doc/opime-madruseks/README.md`.
- **File names:** each MP3 has the same name and number as its text file in `rajad/`, so they sort in course order.
- Two free accounts were used: the first made `00`, `07`, `20`, the second made `01`, `02`, `03` and has 594 credits left.
- The downloaded originals are in the Mac's Trash. Each was checked against its copy in the repo first.

**Needed from you**

1. **Credits.** The 23 tracks need about 80,800 credits (1 per character). On 2026-12-10 ElevenLabs offered Creator,
   121k credits, at $11 for the first month and then $22. Starter (30k) is too small. Subscribe in the Mac's Chrome,
   then move the card back to the agent list.
2. **Listen to `07` first.** `[long pause]` came out at about 1.5 seconds there, and 1.5 to 2 seconds in `01`, `02`, `03`
   and `20`. Is that enough to say the answer aloud? Do the English commands sound English? Say so on the card.

**Files changed**
- Created: six MP3s in `doc/opime-madruseks/mp3/` (22 MB)
- Modified: `doc/opime-madruseks/README.md`
- Renamed: this file

**Verification**
- Before each of `01`, `02` and `03` was generated, the page's character count equalled the text file's length.
- Every MP3 matches the Mac download's checksum, decodes in ffmpeg without errors, and is 128 kbps, 44.1 kHz.
- Pause lengths were measured with ffmpeg `silencedetect`. Nobody has listened to the tracks yet.
- No app code changed, so `npm test` and the build were not run.

**Deviations**
- Not every chapter is done, because the free credits ran out.
- `package.json` has no version field, so no version bump.
