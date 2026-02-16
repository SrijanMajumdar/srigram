from dataclasses import dataclass, field
from typing import Optional, Dict, Any

@dataclass
class User:
    id: int
    is_bot: bool
    first_name: str
    last_name: Optional[str] = None
    username: Optional[str] = None
    language_code: Optional[str] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'User':
        return cls(
            id=data['id'],
            is_bot=data.get('is_bot', False),
            first_name=data['first_name'],
            last_name=data.get('last_name'),
            username=data.get('username'),
            language_code=data.get('language_code')
        )
