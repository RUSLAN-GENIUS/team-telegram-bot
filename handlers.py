"""Telegram update handlers for the chat and Fortune Wheel game."""

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ContextTypes

from fortune import answer_reaction, spin_wheel, winner_message


def game_offer_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [[
            InlineKeyboardButton("Так, цікаво! 🎡", callback_data="play"),
            InlineKeyboardButton("Ні, дякую", callback_data="no_play"),
        ]]
    )


def wheel_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [[InlineKeyboardButton("🎡 КРУТИТИ КОЛЕСО", callback_data="wheel")]]
    )


def again_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [[
            InlineKeyboardButton("🎡 Ще раз", callback_data="wheel"),
            InlineKeyboardButton("Завершити", callback_data="no_play"),
        ]]
    )


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Привіт! Як справи? Напиши «Добре» або «Погано»."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Напиши «Привіт», «Добре» або «Погано». "
        "Після відповіді «Добре» чи «Погано» я запропоную секретну гру."
    )


async def text_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = update.message.text.strip()
    normalized = text.casefold()

    if normalized == "привіт":
        await update.message.reply_text("Привіт! Як справи?")
        return

    reaction = answer_reaction(text)
    if reaction is not None:
        await update.message.reply_text(
            reaction
            + "\n\n🤫 До речі, хочеш зіграти в одну гру, про яку майже ніхто не знає?",
            reply_markup=game_offer_keyboard(),
        )
        return

    await update.message.reply_text("Ну навіть не привітався, хамло! 😡")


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
        await query.edit_message_text("Гаразд, тоді іншим разом!")
    elif query.data == "wheel":
        winner = spin_wheel()
        await query.edit_message_text(
            winner_message(winner), reply_markup=again_keyboard()
        )
