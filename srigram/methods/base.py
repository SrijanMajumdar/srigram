import httpx
from typing import Optional, Dict, Any

class Methods:
    async def sri_request(self, method: str, data: Optional[Dict[str, Any]] = None, files: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> Dict[str, Any]:
        raise NotImplementedError
