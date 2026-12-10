# Õpime madruseks: audio course, pages 109–125

An Estonian audio course built from pages 109–125 of the seamanship textbook *Õpime madruseks*.
Each track is plain text, ready to paste into ElevenLabs.

| Path | What it is |
|---|---|
| [`tekst.md`](tekst.md) | Text version of the photographed pages. It includes the tables, figure labels, notes on the book's English errors and a list of corrected typos. |
| [`rajad/`](rajad/) | Course tracks. Each file is one ElevenLabs generation of under 5,000 characters. |
| [`mp3/`](mp3/) | The finished audio, named like the track files. **Done: `00`–`03`, `07`, `20` (6 of 29).** |

The source is `doc/opime-madruseks.zip`, which holds 14 phone photos, on branch `app-v1` (commit `e1049fd`).
**Pages 111 and 117–118 were not photographed.** Page 111 has the helm orders and pages 117–118 cover stopping a leak.
The course says those pages are missing and does not guess their content. Adding them is
[issue #3](https://github.com/kasparpalgi/estonian-book-to-audiobook/issues/3).

## Make the audio

1. In ElevenLabs Text to Speech, use the same settings as the app. [`SPEC.md`](../../SPEC.md) is the source:
   - voice *Emppu – Deep Finnish Narrator* (`4aEwu7MlAcY3VhYhcoDz`), model *Eleven v4*
   - language *Estonian* (the page starts on *Auto*)
   - stability 50%, similarity 75%, clone strength 0%
   - MP3, 44.1 kHz, 128 kbps
2. Track `00`, the drill track `07` and track `20` are made. Listen to them before making the rest. Check three things:
   - Is the `[long pause]` long enough to say the answer?
   - Do the English commands sound English?
   - In the summary of track `20`, does *Aa-klass on... [long pause]* sound like a sentence you are meant to finish?

   If the English sounds Estonian-accented, switch the language to auto-detect for the command tracks
   (`01`–`07` and `28`).
3. Paste one whole file per generation and leave the tags in square brackets as they are.
4. Save each MP3 in `mp3/`, named like its file, for example `03-ankrule-minek-teine-osa.mp3`, so the tracks sort in order.

The whole course is about 98,000 characters. ElevenLabs bills 1 credit per character, and every regeneration
costs extra. The 23 tracks still to make need about 80,800 credits. A free account has 10,000.

Measured in the first six tracks: `[long pause]` lasts about 3 seconds in `00`, but only 1.5 to 2 seconds in
`01`, `02`, `03`, `07` and `20`. That is short for saying an answer aloud.

## How it teaches

The task asked whether hard parts should repeat 2–3 times and whether each section should end with questions,
thinking time and an answer. Both are built in, shaped by what learning research supports:

- **Questions with thinking time.** Each part ends with *Küsimus … [long pause] … Vastus …*.
  Say the answer aloud during the pause, and pause the player if you need longer. Recalling an answer
  fixes it in memory far better than hearing it again (Roediger & Karpicke 2006; Dunlosky et al. 2013).
- **Repetition, spread out.** A key fact is not repeated three times in a row. It comes back 3–5 times:
  in its own track, in the warm-up of the next track, and in the review tracks `26` and `27`.
  Spaced repetition beats repetition in one block (Cepeda et al. 2006).
- **Same shape every track.** Each track follows the same order:
  - warm-up questions on the previous track
  - new material in short parts, each part with questions
  - a summary. In tracks `09`, `12`, `16` and `20` you finish its sentences aloud.
  - a teaser for the next track
- **Command drills.** In the style of Pimsleur, you hear the English command, say the Estonian in the pause,
  then hear it. Track `28` runs the same drill from Estonian to English.
- **Guess first.** *Arva: …* asks for the answer before the track teaches it.
- **Scenarios.** Questions like *Kujuta ette …* make you apply a rule, not just repeat it.
  Track `26` ends with a whole watch told as one story.
- **Alarms by rhythm.** Tracks `12` and `27` speak the signals as *lühike* and *pikk*, and you name the alarm.
- **Memory hooks** for lists and numbers:
  - fire classes: A, B, C are solid, liquid, gas, like ice, water and steam; D *duralumiinium*; F *fritüür*
  - engine-room fire: *välja, kinni, gaas, kontroll*
  - distress signals in six groups: sound, fire and light, flags and shapes, arm signal, radio beacon, dye in the water
- **Numbers in small doses.** Numbers to learn are repeated. Dimensions you only look up stay in the book's table (p. 124).

**Listening plan:** one track a day, in order. Replay the review tracks one day, three days and one week later.

## Tracks

| File | Topic | Book pages |
|---|---|---|
| [`00-kuidas-kuulata.txt`](rajad/00-kuidas-kuulata.txt) | Kuidas seda kursust kuulata | – |
| [`01-kasklused-roolimehele.txt`](rajad/01-kasklused-roolimehele.txt) | Käsklused roolimehele | 109 |
| [`02-ankrule-minek-esimene-osa.txt`](rajad/02-ankrule-minek-esimene-osa.txt) | Ankrule minek, esimene osa | 109 |
| [`03-ankrule-minek-teine-osa.txt`](rajad/03-ankrule-minek-teine-osa.txt) | Ankrule minek, teine osa | 109 |
| [`04-ankrult-lahkumine.txt`](rajad/04-ankrult-lahkumine.txt) | Ankrult lahkumine | 110 |
| [`05-puksiiri-abi.txt`](rajad/05-puksiiri-abi.txt) | Puksiiri abi | 110 |
| [`06-sildumine.txt`](rajad/06-sildumine.txt) | Sildumine | 112 |
| [`07-kasklusharjutus.txt`](rajad/07-kasklusharjutus.txt) | Käskluste segaharjutus | 109–112 |
| [`08-lootsi-vastuvotmine.txt`](rajad/08-lootsi-vastuvotmine.txt) | Lootsi vastuvõtmine | 112–113 |
| [`09-lootsitrepi-ehitus.txt`](rajad/09-lootsitrepi-ehitus.txt) | Lootsitrepi ehitus | 112–113 |
| [`10-lootsitrepi-paigaldus.txt`](rajad/10-lootsitrepi-paigaldus.txt) | Lootsitrepi paigaldus | 112–113 |
| [`11-riigilipp.txt`](rajad/11-riigilipp.txt) | Riigilipp laevas | 114 |
| [`12-laevahaired.txt`](rajad/12-laevahaired.txt) | Laevahäired ja häirete plaan | 114–115 |
| [`13-kaitumine-haire-korral.txt`](rajad/13-kaitumine-haire-korral.txt) | Kuidas käituda häire korral | 115 |
| [`14-laeva-uppumatus.txt`](rajad/14-laeva-uppumatus.txt) | Võitlus laeva uppumatuse eest | 115–116 |
| [`15-avariivarustus.txt`](rajad/15-avariivarustus.txt) | Avariivarustus | 116 |
| [`16-betoonikast.txt`](rajad/16-betoonikast.txt) | Betoonikast | 116, 119 |
| [`17-tulekahju-esimesed-sammud.txt`](rajad/17-tulekahju-esimesed-sammud.txt) | Tulekahju: põhjused ja esimesed sammud | 119–120 |
| [`18-tulekahju-kustutamine-laevas.txt`](rajad/18-tulekahju-kustutamine-laevas.txt) | Tulekahju kustutamine laevas | 120 |
| [`19-tuleohutuse-vahendid.txt`](rajad/19-tuleohutuse-vahendid.txt) | Tuleohutuse vahendid ja tuletõrjevarustus | 121, 124 |
| [`20-kustutite-klassid.txt`](rajad/20-kustutite-klassid.txt) | Tulekustutite klassid | 122 |
| [`21-pulber-ja-vahtkustuti.txt`](rajad/21-pulber-ja-vahtkustuti.txt) | Pulberkustuti ja vahtkustuti | 122–123 |
| [`22-susihappegaas-ja-rasvakustuti.txt`](rajad/22-susihappegaas-ja-rasvakustuti.txt) | Süsihappegaasikustuti ja rasvakustuti | 123 |
| [`23-kaldauhendused.txt`](rajad/23-kaldauhendused.txt) | Rahvusvaheline kaldaühendus | 121, 123–124 |
| [`24-tuletorjuja-varustus-ja-ifex.txt`](rajad/24-tuletorjuja-varustus-ja-ifex.txt) | Tuletõrjuja varustus, tuletõrjepostid ja IFEX | 124–125 |
| [`25-hadasignaalid.txt`](rajad/25-hadasignaalid.txt) | Hädasignaalid | 125 |
| [`26-kordamine-a.txt`](rajad/26-kordamine-a.txt) | Suur kordamine, esimene osa | all |
| [`27-kordamine-b.txt`](rajad/27-kordamine-b.txt) | Suur kordamine, teine osa | all |
| [`28-kasklused-eesti-inglise.txt`](rajad/28-kasklused-eesti-inglise.txt) | Käsklused eesti keelest inglise keelde | 109–112 |

Check a track before pasting it: `python3 -I check_tracks.py rajad` (length, no digits or symbols, only the three pause tags).

## Fidelity

- Every fact comes from `tekst.md`. Where the book's text and its figure give different values,
  the course gives both and says which is which. The pilot ladder is one example.
- The book's English commands are taught as printed, with three exceptions where the English differs from the
  IMO standard phrase. `tekst.md` footnotes those three and the course teaches the IMO form.
- In tug command 7 the book's Estonian swaps port and starboard. The course follows the English
  (port is *vasak*).
- For an engine-room fire the book mentions sealing the room before everyone leaving it, without numbering the steps.
  The course teaches *everyone out* first, because the room is then filled with carbon dioxide.
- Typos in the book are corrected and listed at the end of `tekst.md`.

## ElevenLabs Eleven v4 facts used (checked 2026-12-10, elevenlabs.io docs)

- Pauses are made with the audio tags `[pause]`, `[short pause]` and `[long pause]`. SSML `<break>` does not work in v4.
  The docs give no pause length and no limit on tags. As a precaution each track stays at about 40 or fewer.
- Numbers, units and abbreviations are written out as words, because the model reads digits and symbols unreliably.
- The limit is 10,000 characters per generation, according to the v4 FAQ. Tracks stay under 5,000.
- v4 has no Style or Speed slider. Pace comes from the text and the tags.
