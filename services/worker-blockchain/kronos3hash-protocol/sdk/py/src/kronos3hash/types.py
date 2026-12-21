from typing import TypedDict

class RevokeResponse(TypedDict, total=False):
    ok: bool
    queued: int
    error: str
