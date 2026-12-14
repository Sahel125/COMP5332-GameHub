import jwt
from helpers.config import jwt_config

ALGORITHM = "HS256"

def create_access_token(user_id: int, username: str) -> str:
    payload = {
        "user_id": user_id,
        "username": username,
    }
    return jwt.encode(
        payload,
        jwt_config["jwt_secret"],
        algorithm=ALGORITHM
    )

def decode_access_token(token: str) -> dict:
    return jwt.decode(
        token,
        jwt_config["jwt_secret"],
        algorithms=[ALGORITHM],
        options={"require": ["user_id"]},
    )