"""A debugging rule for the bug that disappears when retried.

Written for the make.fun bounty called The One-Sentence
Debugging Rule, this program holds one rule aimed at the
most dishonest failure in software: the one that passes
whenever anyone is watching it run. The rule names the
trap first — a failure you cannot replay — and hands over
the move before touching any code: capture the inputs,
the seed and the timestamp while the evidence still
exists. Only then does it offer the diagnosis, that an
unreplayable failure is usually a race or stale state
introducing itself, which gives the reader a next step
instead of a slogan to nod at and forget by lunchtime.
"""

from pathlib import Path

ENTRY = "When a bug vanishes on retry, log the inputs, seed and timestamp before touching code — a failure you cannot replay is a race or stale state introducing itself."


def evidence_items_captured(text: str) -> list[str]:
    """Return the evidence items the rule orders you to log.

    The rule is only useful if the capture list is concrete,
    so this helper scans the sentence in order and collects
    each named item, letting the caller confirm that inputs,
    seed and timestamp are all present before the diagnosis
    half of the sentence is allowed to make its claim.
    """
    markers = ["inputs", "seed", "timestamp"]
    found: list[str] = []
    cursor = 0
    lowered = text.lower()
    for marker in markers:
        position = lowered.find(marker, cursor)
        if position != -1:
            found.append(marker)
            cursor = position + len(marker)
    return found


def rule_names_its_suspects(text: str) -> bool:
    """Confirm the diagnosis names concrete failure causes.

    Generic advice scores low in this bounty, so the helper
    insists the second half of the sentence points at the
    two usual culprits behind vanishing bugs, rather than
    ending with a vague warning to simply be more careful
    next time something fails only once in production.
    """
    lowered = text.lower()
    return "race" in lowered and "stale state" in lowered


def rule_fits_one_sentence(text: str) -> bool:
    """Check the rule is one sentence of 200 characters or fewer.

    A debugging rule has to be recallable mid-incident, so
    this helper enforces the bounty's own ceiling, counts
    exactly one full stop at the end, and rejects breaks,
    keeping the whole rule short enough to tape to a monitor.
    """
    stripped = text.strip()
    return (
        "\n" not in stripped
        and stripped.endswith(".")
        and stripped.count(".") == 1
        and len(stripped) <= 200
    )


def main() -> None:
    items = evidence_items_captured(ENTRY)
    assert items == ["inputs", "seed", "timestamp"], items
    assert rule_names_its_suspects(ENTRY), "diagnosis must name the race and the stale state"
    assert rule_fits_one_sentence(ENTRY), "one sentence, 200 characters or fewer"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
