from dataclasses import dataclass, field
from typing import Optional, List, Dict, Any
import json

@dataclass
class InlineKeyboardButton:
    text: str
    url: Optional[str] = None
    callback_data: Optional[str] = None

    def to_dict(self):
        d = {"text": self.text}
        if self.url:
            d["url"] = self.url
        if self.callback_data:
            d["callback_data"] = self.callback_data
        return d

@dataclass
class InlineKeyboardMarkup:
    inline_keyboard: List[List[InlineKeyboardButton]]

    def to_dict(self):
        return {
            "inline_keyboard": [[btn.to_dict() for btn in row] for row in self.inline_keyboard]
        }

    def to_json(self):
        return json.dumps(self.to_dict())
