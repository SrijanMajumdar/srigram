import pytest
from srigram.types import InlineKeyboardButton
from srigram import raw

@pytest.mark.asyncio
async def test_inline_keyboard_button_style_serialization():
    # Test primary style
    btn = InlineKeyboardButton("Text", callback_data="data", style="primary")
    raw_btn = await btn.write(None)
    assert isinstance(raw_btn, raw.types.KeyboardButtonCallback)
    assert isinstance(raw_btn.style, raw.types.KeyboardButtonStylePrimary)

    # Test success style
    btn = InlineKeyboardButton("Text", callback_data="data", style="success")
    raw_btn = await btn.write(None)
    assert isinstance(raw_btn, raw.types.KeyboardButtonCallback)
    assert isinstance(raw_btn.style, raw.types.KeyboardButtonStyleSuccess)

    # Test danger style
    btn = InlineKeyboardButton("Text", callback_data="data", style="danger")
    raw_btn = await btn.write(None)
    assert isinstance(raw_btn, raw.types.KeyboardButtonCallback)
    assert isinstance(raw_btn.style, raw.types.KeyboardButtonStyleDanger)

    # Test secondary style
    btn = InlineKeyboardButton("Text", callback_data="data", style="secondary")
    raw_btn = await btn.write(None)
    assert isinstance(raw_btn, raw.types.KeyboardButtonCallback)
    assert isinstance(raw_btn.style, raw.types.KeyboardButtonStyleSecondary)

    # Test default style (None)
    btn = InlineKeyboardButton("Text", callback_data="data")
    raw_btn = await btn.write(None)
    assert isinstance(raw_btn, raw.types.KeyboardButtonCallback)
    assert raw_btn.style is None

@pytest.mark.asyncio
async def test_inline_keyboard_button_read():
    # Test reading back
    raw_btn = raw.types.KeyboardButtonCallback(
        text="Text",
        data=b"data",
        style=raw.types.KeyboardButtonStylePrimary()
    )

    btn = InlineKeyboardButton.read(raw_btn)
    assert btn.style == "primary"

    raw_btn.style = raw.types.KeyboardButtonStyleDanger()
    btn = InlineKeyboardButton.read(raw_btn)
    assert btn.style == "danger"

    raw_btn.style = None
    btn = InlineKeyboardButton.read(raw_btn)
    assert btn.style is None
