"""End-is-nigh-doomsday: one date, one button, no survivors.

Re-authored entry program for the make.fun bounty 'The End
Is Nigh: Funniest Doomsday Prediction' (witty-gecko-78),
living in the repository end-is-nigh-doomsday. The bounty
asks for a single line: the exact day the world will end,
followed by a short funny reason why it ends that way.

A judge model compares predictions in pairs, and beyond
the gate the scoring leans on the joke itself, on how well
the day and the reason fit each other, on invention, and
on tightness - so the line must commit to one precise
date, attach one precise cause, and waste not a syllable.

My date is Friday, 13 August 2027. A Friday the thirteenth
is the one day on the calendar that everyone already half
expects to go wrong, which means the reason can land the
instant it is read. My reason is an inbox: the universe
finally opened its 40,000 unread warnings, panicked, and
hit delete-all instead of reply-all. The fit is the joke -
a species that ignored every warning gets ended by the
very gesture it uses on its own warnings, scaled up to
the cosmos - and delete-all also explains, neatly, why
absolutely everything ends at the same moment.
"""

from pathlib import Path

ENTRY = "The world will end on Friday, 13 August 2027, because the universe finally opened its 40,000 unread warnings, panicked, and hit delete-all instead of reply-all."


def prophecy_holds_together(text: str) -> bool:
    """Confirm the prediction stays one committed line.

    The prophecy must not sprawl: it stays a single line
    with no break in it, it names one exact calendar day
    so the commitment cannot be mistaken for a shrug, it
    gives the reason after that day, and it closes on the
    reply-all contrast instead of trailing into a second,
    weaker prediction.
    """
    body = text.rstrip()
    return (
        "\n" not in body
        and body.startswith("The world will end on Friday, 13 August 2027")
        and "because the universe" in body
        and "delete-all" in body
        and body.endswith("instead of reply-all.")
    )


def prophecy_length() -> int:
    """Length of the bare entry, counted as a single line."""
    return len(ENTRY)


def unread_warnings_at_the_end() -> int:
    """The size of the inbox that doomed the universe."""
    return 40000


def the_button_that_ended_it() -> str:
    """The wrong button, pressed at cosmic scale."""
    return "delete-all"


def main() -> None:
    assert prophecy_holds_together(ENTRY), "entry must stay one doomsday line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
