
"""Telegram handlers: greeting, tea/coffee and Fortune Wheel."""

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ContextTypes

from fortune import spin_wheel, winner_message


def game_offer_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("Так, цікаво! 🎡", callback_data="play"),
            InlineKeyboardButton("Ні, дякую", callback_data="no_play"),
        ]
    ])


def wheel_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🎡 КРУТИТИ КОЛЕСО", callback_data="wheel")]
    ])


def again_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("🎡 Ще раз", callback_data="wheel"),
            InlineKeyboardButton("Завершити", callback_data="no_play"),
        ]
    ])


async def start_command(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    context.user_data["stage"] = "greeting"

    await update.message.reply_text(
        "Привіт! Спочатку привітайся зі мною."
    )


async def help_command(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    await update.message.reply_text(
        "Спочатку привітайся зі мною, а потім обери: чай чи кава. "
        "Після цього зможеш зіграти в колесо фортуни!"
    )


async def text_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    text = update.message.text.strip().casefold().replace("ё", "е")

    stage = context.user_data.get("stage", "greeting")

    # Етап 1: очікуємо привітання
    if stage == "greeting":
        greetings = ("привіт", "вітаю", "добрий день", "доброго дня")

        if text not in greetings:
            await update.message.reply_text(
                "Спочатку привітайся!"
            )
            return

        context.user_data["stage"] = "drink"

        await update.message.reply_text(
            "О, привітався! А що ти більше любиш — чай чи каву?"
        )
        return

    # Етап 2: вибір напою
    if stage == "drink":
        if text in ("чай", "чаек", "чайок", "чаю"):
            reaction = "На, красунчику!"
        elif text in ("кава", "кофе", "каву"):
            reaction = "Ти що, хочеш інсульт?"
        else:
            await update.message.reply_text(
                "Обери, будь ласка: чай чи кава?"
            )
            return

        context.user_data["stage"] = "finished"

        await update.message.reply_text(
            reaction
            + "\n\nДо речі, хочеш зіграти в одну секретну гру?",
            reply_markup=game_offer_keyboard(),
        )
        return

    await update.message.reply_text(
        "Ми вже завершили розмову. Напиши /start, щоб почати знову!"
    )


async def callback_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    query = update.callback_query
    await query.answer()

    if query.data == "play":
        await query.edit_message_text(
            "🎡 У грі шанс перемоги 50/50. Натискай!",
            reply_markup=wheel_keyboard(),
        )

    elif query.data == "no_play":
        await query.edit_message_text(
            "Гаразд! До зустрічі. Напиши /start, щоб почати знову."
        )

    elif query.data == "wheel":
        winner = spin_wheel()

        await query.edit_message_text(
            winner_message(winner),
            reply_markup=again_keyboard(),
        )
