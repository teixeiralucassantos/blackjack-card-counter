"""A blackjack card counter - built from scratch - tracks the
Hi-Lo running count as cards are seen, converts it to a "true
count" that accounts for how many decks are left in the shoe, and
recommends a bet size that scales up with how favorable the
remaining deck has become.

## Why Hi-Lo groups ranks into exactly three buckets

The Hi-Lo system's whole appeal is that it reduces every rank down
to one of three simple values: low cards (2-6) each count as `+1`
because removing them from the shoe leaves it relatively richer in
tens and aces (good for the player), high cards (10, face cards,
and aces) each count as `-1` because removing them leaves the shoe
correspondingly poorer in them, and the middle cards (7-9) count as
`0` because their removal barely shifts that balance either way.
Tracking a running sum of these three values approximates how
favorable the remaining shoe is without needing to track every
individual rank's remaining count.

## Why the running count alone isn't enough - you need the *true*
count

A running count of `+6` means something very different with 6 decks
left in the shoe versus with half a deck left - the same numeric
excess of low cards removed is far more concentrated, and so far
more informative, in a nearly-exhausted shoe. Dividing the running
count by the estimated number of decks remaining (`true_count`) is
what makes the count comparable across different points in the
shoe, which is why bet sizing is driven by the true count, never
the raw running count directly.

## Why the bet spread only escalates past a true count of +1

A true count at or below +1 isn't meaningfully favorable to the
player yet, so the recommended bet stays at the table minimum
(1 unit) through that whole range - the spread only climbs once the
true count crosses +1, and keeps climbing in the same direction the
count does, which is the entire point of counting: betting more
when the odds are actually better, and no more than the minimum
otherwise.
"""

from __future__ import annotations

__all__ = ["HI_LO_VALUES", "CardCounter"]

HI_LO_VALUES = {
    "2": 1, "3": 1, "4": 1, "5": 1, "6": 1,
    "7": 0, "8": 0, "9": 0,
    "10": -1, "J": -1, "Q": -1, "K": -1, "A": -1,
}

_CARDS_PER_DECK = 52

_BET_SPREAD = [
    (5, 8),
    (4, 6),
    (3, 4),
    (2, 2),
    (1, 1),
]


class CardCounter:
    """Tracks the Hi-Lo running count across a shoe of `num_decks`
    decks."""

    def __init__(self, num_decks=6):
        self.num_decks = num_decks
        self.running_count = 0
        self.cards_seen = 0

    def see_card(self, rank):
        """Records one more card of the given rank being dealt."""
        self.running_count += HI_LO_VALUES[rank]
        self.cards_seen += 1

    def decks_remaining(self):
        """Returns the estimated number of decks left in the shoe,
        never going below half a deck (the point at which most
        real tables reshuffle anyway)."""
        remaining = self.num_decks - self.cards_seen / _CARDS_PER_DECK
        return max(0.5, remaining)

    def true_count(self):
        """Returns the running count adjusted for how many decks
        remain in the shoe."""
        return self.running_count / self.decks_remaining()

    def bet_units(self):
        """Returns the recommended bet, in betting units (1 unit =
        table minimum), based on the current true count."""
        count = self.true_count()
        for threshold, units in _BET_SPREAD:
            if count >= threshold:
                return units
        return 1
