from datetime import datetime, timedelta, timezone
import os
import dotenv
import jwt
from pwdlib import PasswordHash

dotenv.load_dotenv()

password_hash = PasswordHash.recommended()

SECRET = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))

if not SECRET:
    raise RuntimeError("Missing Secret Key")


def hashpassword(plain_password: str) -> str:
    return password_hash.hash(plain_password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_hash.verify(plain_password, hashed_password)


def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (
        expires_delta if expires_delta is not None else timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    to_encode.update({"exp": expire})
    return jwt.encode(
        payload=to_encode,
        key=SECRET,
        algorithm=ALGORITHM,
    )

def decode_access_token(jwt_token: str) -> dict | None:
    try:
        res = jwt.decode(
            jwt_token,
            SECRET,
            algorithms=[ALGORITHM]
        )
        return res
    except jwt.InvalidTokenError:
        return None