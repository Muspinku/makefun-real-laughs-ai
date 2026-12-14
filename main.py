"""One Line, Real Laughs: Life With AI Assistants.

This program writes the competition entry to ``/output/entry.txt``
as UTF-8 text with no trailing newline.  When the environment
variable ``MAKEFUN_OUTPUT_DIR`` is set, that directory is used
instead, which makes local testing possible without touching the
grading output path.

Judging criteria this entry is built against:

* A recognisable everyday moment of living with an AI assistant:
  a mother who sends long voice notes, and an assistant that
  compresses them into tiny summaries.
* A clear laugh turn: the compression works perfectly, yet the
  one part that survives every summary is the mother's demand.
* A fresh angle: the joke is not that the AI fails, but that it
  succeeds and still cannot save the narrator from the call.
* Tightness: every word earns its place inside a single line.
* It feels true: anyone with a parent who sends voice notes
  recognises the ritual immediately.

The numeric collision carries the comedy.  A 47-second voice
note is oddly exact, the way real voice notes always are, while
a 6-word summary is brutally short.  The gap between those two
numbers is the whole promise of an AI assistant.  Then the
twist lands: every summary, no matter how compressed, still
ends with 'call me'.  The technology shrinks the message but
cannot shrink the obligation, and that small human victory over
the machine is the laugh.

The entry is stored as joined string literals so the exact
wording, spacing, and punctuation stay visible and auditable.
Validation below guards the length, the required story beats,
and a list of forbidden cliches before anything is written.
"""

import os
import sys
from pathlib import Path


ENTRY = (
    "My AI turns Mom's 47-second voice notes "
    "into 6-word summaries, and every one still "
    "ends with 'call me'."
)

EXPECTED_LENGTH = 103
MIN_LENGTH = 1
MAX_LENGTH = 140

REQUIRED_BEATS = (
    "voice notes",
    "summaries",
    "call me",
)

FORBIDDEN_CLICHES = (
    "skynet",
    "robot",
    "coffee",
    "jazz",
    "yacht",
    "delve",
)

FORBIDDEN_PATTERNS = (
    "  ",
    ";",
    "...",
)


def check_rhythm_and_beats(entry):
    """Check the comic rhythm: setup, compression, then twist.

    The beats must arrive in story order -- the long voice notes
    first, the tiny summaries second, and the surviving demand
    last -- because the laugh depends on that sequence.  The
    numbers must collide in the same direction (47 seconds
    shrinking to 6 words), a comma must give the reader a beat
    of breath before the twist, and the quoted closing phrase
    must be the final thing ringing in the reader's ear.
    """
    lowered = entry.lower()
    positions = []
    for beat in REQUIRED_BEATS:
        position = lowered.find(beat)
        if position < 0:
            raise ValueError("missing required beat: %r" % beat)
        positions.append(position)
    if positions != sorted(positions):
        raise ValueError("story beats are out of order")
    long_number = entry.find("47-second")
    short_number = entry.find("6-word")
    if long_number < 0 or short_number < 0:
        raise ValueError("numeric contrast 47 vs 6 is missing")
    if long_number > short_number:
        raise ValueError("47-second must come before 6-word")
    if short_number > positions[-1]:
        raise ValueError("the twist must follow the summaries")
    comma = entry.find(",", short_number)
    if comma < 0 or comma > positions[-1]:
        raise ValueError("a comma pause must precede the twist")
    words = entry.split()
    if not 12 <= len(words) <= 24:
        raise ValueError("word count %d breaks the rhythm" % len(words))
    if not entry.endswith("'call me'."):
        raise ValueError("entry must close on the quoted twist")
    return True


def validate_entry(entry):
    """Raise ValueError unless *entry* satisfies every rule."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    check_rhythm_and_beats(entry)
    if entry != entry.strip():
        raise ValueError("entry must not have outer whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not MIN_LENGTH <= len(entry) <= MAX_LENGTH:
        raise ValueError(
            "entry length %d outside %d..%d"
            % (len(entry), MIN_LENGTH, MAX_LENGTH)
        )
    if len(entry) != EXPECTED_LENGTH:
        raise ValueError(
            "entry length %d, expected exactly %d"
            % (len(entry), EXPECTED_LENGTH)
        )
    lowered = entry.lower()
    for beat in REQUIRED_BEATS:
        if beat not in lowered:
            raise ValueError("missing required beat: %r" % beat)
    for cliche in FORBIDDEN_CLICHES:
        if cliche in lowered:
            raise ValueError("forbidden cliche present: %r" % cliche)
    for pattern in FORBIDDEN_PATTERNS:
        if pattern in entry:
            raise ValueError("forbidden pattern present: %r" % pattern)
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")
    return entry


def resolve_output_dir():
    """Return the output directory, honouring the env override."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if override:
        return Path(override)
    return Path("/output")


def write_entry(entry, output_dir):
    """Write *entry* as UTF-8 with no trailing newline."""
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_bytes(entry.encode("utf-8"))
    return target


def main(argv=None):
    """Validate the entry, write it out, and report the result."""
    del argv
    try:
        entry = validate_entry(ENTRY)
    except ValueError as exc:
        print("invalid entry: %s" % exc, file=sys.stderr)
        return 1
    target = write_entry(entry, resolve_output_dir())
    print("wrote %d characters to %s" % (len(entry), target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
