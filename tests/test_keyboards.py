import pytest
from srigram.types.keyboards.inline_keyboard import InlineKeyboardButton, InlineKeyboardMarkup
from srigram.types.keyboards.reply_keyboard import KeyboardButton, ReplyKeyboardMarkup, ReplyKeyboardRemove

def test_inline_keyboard():
    btn = InlineKeyboardButton(text="Test", callback_data="data")
    assert btn.to_dict() == {"text": "Test", "callback_data": "data"}

    btn2 = InlineKeyboardButton(text="Link", url="http://example.com")
    assert btn2.to_dict() == {"text": "Link", "url": "http://example.com"}

    markup = InlineKeyboardMarkup(inline_keyboard=[[btn, btn2]])
    d = markup.to_dict()
    assert "inline_keyboard" in d
    assert len(d["inline_keyboard"]) == 1
    assert len(d["inline_keyboard"][0]) == 2
    assert d["inline_keyboard"][0][0] == {"text": "Test", "callback_data": "data"}

def test_reply_keyboard():
    btn = KeyboardButton(text="Text")
    assert btn.to_dict() == {"text": "Text"}

    markup = ReplyKeyboardMarkup(keyboard=[[btn]], resize_keyboard=True)
    d = markup.to_dict()
    assert d["keyboard"] == [[{"text": "Text"}]]
    assert d["resize_keyboard"] is True

    remove = ReplyKeyboardRemove()
    assert remove.to_dict() == {"remove_keyboard": True}
