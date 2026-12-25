from blackjack_card_counter import HI_LO_VALUES, CardCounter


class TestHiLoValues:
    def test_low_cards_are_plus_one(self):
        assert HI_LO_VALUES["2"] == 1
        assert HI_LO_VALUES["6"] == 1

    def test_middle_cards_are_zero(self):
        assert HI_LO_VALUES["7"] == 0
        assert HI_LO_VALUES["9"] == 0

    def test_high_cards_are_minus_one(self):
        assert HI_LO_VALUES["10"] == -1
        assert HI_LO_VALUES["A"] == -1


class TestRunningCount:
    def test_accumulates_hi_lo_values_as_cards_are_seen(self):
        counter = CardCounter(num_decks=6)
        for rank in ["2", "3", "4", "K"]:
            counter.see_card(rank)
        assert counter.running_count == 2

    def test_a_full_balanced_deck_sums_to_zero(self):
        """Hi-Lo is a balanced counting system: every card in a
        complete deck's values must cancel out exactly."""
        counter = CardCounter(num_decks=1)
        for rank in ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]:
            for _ in range(4):
                counter.see_card(rank)
        assert counter.running_count == 0


class TestDecksRemaining:
    def test_one_deck_seen_leaves_the_rest_of_a_six_deck_shoe(self):
        counter = CardCounter(num_decks=6)
        for _ in range(52):
            counter.see_card("7")
        assert abs(counter.decks_remaining() - 5.0) < 0.001


class TestTrueCount:
    def test_divides_running_count_by_decks_remaining(self):
        counter = CardCounter(num_decks=6)
        counter.running_count = 10
        counter.cards_seen = 52
        assert abs(counter.true_count() - 2.0) < 0.001


class TestBetUnits:
    def test_a_true_count_of_one_or_below_gives_the_table_minimum(self):
        counter = CardCounter(num_decks=6)
        counter.running_count = 6
        assert counter.true_count() == 1
        assert counter.bet_units() == 1

    def test_escalates_with_a_higher_true_count(self):
        counter = CardCounter(num_decks=6)
        counter.running_count = 12
        assert counter.bet_units() == 2

    def test_caps_at_the_maximum_spread_for_a_very_high_true_count(self):
        counter = CardCounter(num_decks=6)
        counter.running_count = 30
        assert counter.bet_units() == 8
