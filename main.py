"""Bitcoin Next Friday: One Number, One Reason.

One line, at most 160 characters: one exact Bitcoin USD price for
next Friday (18 December 2026) and the single reason behind it.
Spot was about $47,900 on 13 December, up ~11% on the week after
$10B of Q4 long liquidations, with sentiment at extreme fear.
"""

LINE = (
    "BTC $49,850 next Friday: $10B of Q4 long liquidations left positioning "
    "net short into extreme fear, so holding $48k forces short covering."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "line must fit the 160-character cap"
    print(LINE)


if __name__ == "__main__":
    main()
