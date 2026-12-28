import pytest

from fortune import answer_reaction, normalize_reply, spin_wheel, winner_message


def test_normalize_reply_strips_spaces_and_casefolds():
    assert normalize_reply("  ДОБРЕ  ") == "добре"


def test_good_reply_has_positive_reaction():
    assert "Радий" in answer_reaction("Добре")


def test_bad_reply_is_handled():
    assert "Шкода" in answer_reaction("Погано")


def test_unknown_reply_returns_none():
    assert answer_reaction("Інше") is None


def test_wheel_can_return_user():
    assert spin_wheel(lambda options: "user") == "user"


def test_wheel_can_return_bot():
    assert spin_wheel(lambda options: "bot") == "bot"


@pytest.mark.parametrize(
    ("winner", "expected"),
    [
        ("user", "Ти переміг"),
        ("bot", "переміг бот"),
    ],
)
def test_winner_message(winner, expected):
    assert expected in winner_message(winner)


def test_winner_message_rejects_invalid_value():
    with pytest.raises(ValueError):
        winner_message("unknown")
