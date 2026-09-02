"""
Convention in this repo:
- All domain functions return a Result dict: {"ok": bool, "data": Any, "error": str | None}
- Never raise uncaught exceptions to caller
- All public functions must have docstrings
"""

def create_user(username: str, email: str) -> dict:
    """Create a new user record with validation."""
    if not username or not email:
        return {"ok": False, "data": None, "error": "Username and email required"}
    
    user = {"id": 101, "username": username, "email": email}
    return {"ok": True, "data": user, "error": None}

def get_user_by_id(user_id: int) -> dict:
    """Fetch user by ID."""
    if user_id <= 0:
        return {"ok": False, "data": None, "error": "Invalid user ID"}
    return {"ok": True, "data": {"id": user_id, "username": "alex"}, "error": None}
