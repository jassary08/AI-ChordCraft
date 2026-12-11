from src._runtime import format_timestamp_precise, parse_timestamp_float


def test_format_timestamp_precise_rolls_rounded_seconds_into_next_minute():
    assert format_timestamp_precise(59.996) == "01:00.00"
    assert format_timestamp_precise(119.996) == "02:00.00"


def test_formatted_precise_timestamp_round_trips_through_parser():
    for seconds in (0.0, 1.25, 59.996, 61.5, 125.499):
        text = format_timestamp_precise(seconds)
        assert text is not None
        parsed = parse_timestamp_float(text)
        assert parsed is not None
        assert abs(parsed - round(seconds, 2)) < 0.005
