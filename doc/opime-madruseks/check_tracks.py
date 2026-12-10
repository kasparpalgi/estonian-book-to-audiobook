"""Check ElevenLabs track files: python3 -I check_tracks.py <dir-with-NN-*.txt>

Errors (exit 1): over 5000 chars, digits, symbols TTS reads badly, unknown [tags].
Warnings: abbreviations, ALL-CAPS words, very long sentences, many tags.
"""
import re
import sys
from pathlib import Path

LIMIT = 5000
ALLOWED_TAGS = {"[pause]", "[short pause]", "[long pause]"}
FORBIDDEN = set("/%°²³(){}*#_<>|&+=~§@$€\\")
ABBREV = r"\b(jne|jms|vms|st|jt|ca|nt|nr|mm|cm|km|kg|CO2|NB|SOS|NC|ABC|BC|EN|ET)\b"
CAPS_OK = {"IMO", "SOLAS", "MARPOL", "IFEX", "OK"}


def check(path: Path) -> tuple[list[str], list[str], int]:
    text = path.read_text(encoding="utf-8")
    errs, warns = [], []
    n = len(text)
    if n > LIMIT:
        errs.append(f"{n} chars > {LIMIT}")
    for m in re.finditer(r"\d", text):
        errs.append(f"digit: …{text[max(0, m.start()-25):m.end()+25]!r}")
        break
    bad = sorted({c for c in text if c in FORBIDDEN})
    if bad:
        errs.append(f"symbols: {' '.join(bad)}")
    tags = re.findall(r"\[[^\]]*\]", text)
    unknown = sorted({t for t in tags if t not in ALLOWED_TAGS})
    if unknown:
        errs.append(f"unknown tags: {unknown}")
    if len(tags) > 45:
        warns.append(f"{len(tags)} tags (many; v4 may get unstable)")
    for m in re.finditer(ABBREV, text):
        warns.append(f"abbrev {m.group(0)!r}: …{text[max(0, m.start()-20):m.end()+20]!r}")
    caps = sorted({w for w in re.findall(r"\b[A-ZÕÄÖÜŠŽ]{3,}\b", text) if w not in CAPS_OK})
    if caps:
        warns.append(f"CAPS (emphasis): {caps[:12]}")
    for s in re.split(r"(?<=[.!?])\s+", re.sub(r"\[[^\]]*\]", " ", text)):
        if len(s.split()) > 32:
            warns.append(f"long sentence ({len(s.split())} words): {s[:70]!r}…")
    return errs, warns, n


def main() -> int:
    files = sorted(Path(sys.argv[1]).glob("*.txt"))
    total, failed = 0, 0
    for f in files:
        errs, warns, n = check(f)
        total += n
        print(f"{'FAIL' if errs else 'ok  '} {n:5d}  {f.name}")
        for e in errs:
            print(f"       ERROR {e}")
        for w in warns:
            print(f"       warn  {w}")
        failed += bool(errs)
    print(f"{len(files)} files, {total} chars total, {failed} failing")
    return 1 if failed or not files else 0


if __name__ == "__main__":
    sys.exit(main())
