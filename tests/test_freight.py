from gable.freight import Quote, cheapest


def test_total_includes_base_and_weight():
    assert Quote("Northern", 120).total_cents == 1850 + 120 * 42


def test_formatted_is_two_decimal_places():
    assert Quote("Northern", 120).formatted() == "Northern: 68.90"


def test_cheapest_picks_lowest_total():
    quotes = [Quote("Northern", 120), Quote("Coastal", 80), Quote("Inland", 200)]
    assert cheapest(quotes).carrier == "Coastal"


def test_cheapest_of_nothing_is_none():
    assert cheapest([]) is None
