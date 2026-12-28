"""Telegram update handlers for the chat and Fortune Wheel game."""

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ContextTypes

from fortune import answer_reaction, spin_wheel, winner_message


def game_offer_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [[
            InlineKeyboardButton("Так, граємо!", callback_data="play"),
            InlineKeyboardButton("Не грати", callback_data="no_play"),
        ]]
    )


def wheel_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [[InlineKeyboardButton("🎡 КРУТИТИ КОЛЕСО", callback_data="wheel")]]
    )


def again_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [[
            InlineKeyboardButton("Ще раз", callback_data="wheel"),
            InlineKeyboardButton("Завершити", callback_data="no_play"),
        ]]
    )


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Привіт! Напиши «Добре» або «Погано», і я відповім. "
        "Після цього зможеш зіграти в окрему гру «Колесо фортуни»."
    )


async def play_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Хочеш зіграти в колесо фортуни?", reply_markup=game_offer_keyboard()
    )


async def wheel_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    winner = spin_wheel()
    await update.message.reply_text(
        winner_message(winner), reply_markup=again_keyboard()
    )


async def text_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = update.message.text.strip()
    normalized = text.casefold()

    if normalized == "привіт":
        await update.message.reply_text("Привіт! Як твої справи?")
        return

    reaction = answer_reaction(text)
    if reaction is not None:
        await update.message.reply_text(
            f"{reaction}\n\nХочеш зіграти в окрему гру?",
            reply_markup=game_offer_keyboard(),
        )
        return

    await update.message.reply_text(
        "Я поки розумію «Привіт», «Добре» та «Погано». "
        "Спробуй одну з цих відповідей або команду /help."
    )


async def callback_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    query = update.callback_query
    await query.answer()

    if query.data == "play":
        await query.edit_message_text(
            "Домовилися! Натискай кнопку, щоб запустити колесо.",
            reply_markup=wheel_keyboard(),
        )
    elif query.data == "no_play":
        await query.edit_message_text("Добре, можливо, зіграємо іншим разом!")
    elif query.data == "wheel":
        winner = spin_wheel()
        await query.edit_message_text(
            winner_message(winner), reply_markup=again_keyboard()
        )
