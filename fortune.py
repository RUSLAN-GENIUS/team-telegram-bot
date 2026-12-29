"""Pure game logic for the Fortune Wheel."""

import random
from collections.abc import Callable


def normalize_reply(text: str) -> str:
    return text.strip().casefold()


def answer_reaction(text: str) -> str | None:
    """Return the original bot's reaction for Добре or Погано."""
    reply = normalize_reply(text)
    if reply == "добре":
        return "О, чудово! 😎 Радий це чути!"
    if reply == "погано":
        return "Не сумуй! Все обов'язково налагодиться ❤️"
    return None


def spin_wheel(choice: Callable = random.choice) -> str:
    """Choose the user or bot with equal probability."""
    return choice(("user", "bot"))


def winner_message(winner: str) -> str:
    if winner == "user":
        return "🎉 Ти переміг! Бот програв!"
    if winner == "bot":
        return "🤖 Цього разу бот переміг!"
    raise ValueError("winner must be 'user' or 'bot'")
