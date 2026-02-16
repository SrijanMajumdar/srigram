from typing import Callable, Optional

class SriCallbackHandler:
    def __init__(self, callback: Callable, filters: Optional[Callable] = None):
        self.callback = callback
        self.filters = filters
