from datetime import datetime


def test_ticker_is_msft(cfg):
    assert cfg["ticker"] == "MSFT"


def test_dates_are_valid(cfg):
    start = datetime.strptime(cfg["start_date"], "%Y-%m-%d")
    end = datetime.strptime(cfg["end_date_exclusive"], "%Y-%m-%d")
    assert start < end


def test_period_is_five_years(cfg):
    start = datetime.strptime(cfg["start_date"], "%Y-%m-%d")
    end = datetime.strptime(cfg["end_date_exclusive"], "%Y-%m-%d")
    assert end == start.replace(year=start.year + 5)


def test_seed_is_an_integer(cfg):
    seed = cfg["random_seed"]
    assert isinstance(seed, int)
    assert not isinstance(seed, bool)
