from functools import wraps
from flask import request, g
from helpers import jwt
from helpers.utils import api_response

def auth(view):
    @wraps(view)
    def wrapper(*args, **kwargs):
        auth = request.headers.get("Authorization", "")
        token = auth.removeprefix("Bearer ").strip()
        print(token)
        if not token:
            return api_response({"status": False, "message": "Missing token", "statusCode": 401})
        try:
            payload = jwt.decode_access_token(token)
            print(payload)
        except Exception:
            return api_response({"status": False, "message": "Invalid or expired token", "statusCode": 401})
        g.user_id = int(payload["user_id"])
        g.jwt_payload = payload
        return view(*args, **kwargs)
    return wrapper