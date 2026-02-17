from dataclasses import dataclass, field
from typing import Optional, List, Dict, Any
import json

@dataclass
class KeyboardButton:
    text: str

    def to_dict(self):
        return {"text": self.text}

@dataclass
class ReplyKeyboardMarkup:
    keyboard: List[List[KeyboardButton]]
    resize_keyboard: bool = False
    one_time_keyboard: bool = False

    def to_dict(self):
        return {
            "keyboard": [[btn.to_dict() for btn in row] for row in self.keyboard],
            "resize_keyboard": self.resize_keyboard,
            "one_time_keyboard": self.one_time_keyboard
        }

    def to_json(self):
        return json.dumps(self.to_dict())

@dataclass
class ReplyKeyboardRemove:
    remove_keyboard: bool = True

    def to_dict(self):
        return {"remove_keyboard": self.remove_keyboard}

    def to_json(self):
        return json.dumps(self.to_dict())
