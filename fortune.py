"""Pure game logic for the Fortune Wheel."""

import random
from collections.abc import Callable


def normalize_reply(text: str) -> str:
    """Normalize a user's short reply."""
    return text.strip().casefold()


def answer_reaction(text: str) -> str | None:
    """Return a reaction for supported answers, or None for other text."""
    reply = normalize_reply(text)
    if reply == "добре":
        return "Радий це чути! 🎉"
    if reply == "погано":
        return "Шкода це чути. Сподіваюся, гра трохи підніме настрій."
    return None


def spin_wheel(choice: Callable = random.choice) -> str:
    """Choose the winner with equal probability."""
    return choice(("user", "bot"))


def winner_message(winner: str) -> str:
    """Format the result of a wheel round."""
    if winner == "user":
        return "🎉 Ти переміг! Цього разу бот програв."
    if winner == "bot":
        return "🤖 Цього разу переміг бот! Спробуєш ще?"
    raise ValueError("winner must be 'user' or 'bot'")
