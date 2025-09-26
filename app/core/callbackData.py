from aiogram.filters.callback_data import CallbackData
from typing import Optional

class UserCallbackData(CallbackData, prefix="user"):
    action: str
    arg1: Optional[str] = None
    arg2: Optional[str] = None

class AdminCallbackData(CallbackData, prefix="admin"):
    action: str
    arg1: Optional[str] = None
    arg2: Optional[str] = None