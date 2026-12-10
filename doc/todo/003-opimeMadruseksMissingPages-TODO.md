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
