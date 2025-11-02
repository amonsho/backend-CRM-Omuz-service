import time 
from typing import Dict, Union
import jwt
from settings import conf
from passlib.hash import pbkdf2_sha256
from auth.schemas import LoginResponse



def sign_jwt(user_id:str) -> Dict[str, str]:
    payload = {
        "user_id": user_id,
        "expires": time.time() + 60 * 60 * 24
    }
    token = jwt.encode(payload, conf.SECRET_KEY , algorithm=conf.ALGORITHM)
    return token

def decode_jwt(token:str) -> Union[int, None]:
    try:
        decoded_token = jwt.decode(token, conf.SECRET_KEY, algorithms=[conf.ALGORITHM])
        return decoded_token['user_id'] if decoded_token["expires"] >= time.time() else None
    except Exception as e:
        print("decode error", e)
        return {}
    
def verify_password(password:str, password_hash:str):
    return pbkdf2_sha256.verify(password, password_hash)