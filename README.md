# blackjack-card-counter

A blackjack card counter - built entirely from scratch - tracks the
Hi-Lo running count as cards are seen, converts it to a "true
count" that accounts for how many decks are left in the shoe, and
recommends a bet size that scales up with how favorable the
remaining deck has become.

## Decisions worth knowing

- **Hi-Lo groups every rank into exactly three buckets**: low cards
  (2-6) count `+1` since removing them leaves the shoe richer in
  tens and aces (good for the player); high cards (10 through ace)
  count `-1` for the opposite reason; middle cards (7-9) count `0`
  since their removal barely shifts the balance.
- **The running count alone isn't enough - you need the *true*
  count**: a running count of `+6` means very different things with
  6 decks left versus half a deck left - dividing by the estimated
  decks remaining is what makes the count comparable across
  different points in the shoe.
- **The bet spread only escalates past a true count of +1**: a true
  count at or below +1 isn't meaningfully favorable yet, so the bet
  stays at the table minimum through that whole range, climbing
  only once the count crosses into genuinely favorable territory.

## Usage

```python
from blackjack_card_counter import CardCounter

counter = CardCounter(num_decks=6)
counter.see_card("5")
counter.see_card("K")
recommended_units = counter.bet_units()
```

## Tests

`pytest` (10 tests, including the balanced-system full-deck check)
plus an end-to-end demo: a sustained low-card run driving the bet
recommendation up, a high-card run bringing it back down, and a
randomly shuffled full deck confirmed to return the running count
to exactly zero regardless of shuffle order.

- `test_a_full_balanced_deck_sums_to_zero` is the strongest
  available correctness check - Hi-Lo is specifically designed as a
  balanced system where every card in a complete deck must cancel
  out, and this verifies that property holds for the actual
  implementation, not just in theory.

## Known limitations

- Doesn't adjust for a casino's actual penetration (how deep into
  the shoe dealers reshuffle) beyond the fixed half-deck floor on
  `decks_remaining` - real tables vary significantly in this.
- Only implements the Hi-Lo system, not other counting systems
  (KO, Hi-Opt II, Omega II) that trade simplicity for additional
  betting/playing-deviation accuracy.
