import pytest
from scheduler_utils import parse_cron


def test_star_step():
    mins, *_ = parse_cron("*/15 * * * *")
    assert mins == {0, 15, 30, 45}


def test_list_and_range():
    _, hrs, *_ = parse_cron("0 9-11,14 * * *")
    assert hrs == {9, 10, 11, 14}


def test_bad_field():
    with pytest.raises(ValueError):
        parse_cron("61 * * * *")
