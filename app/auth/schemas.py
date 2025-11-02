from pydantic import BaseModel


class LoginRequest(BaseModel):
    phone_number    :str
    password        :str

class LoginResponse(BaseModel):
    access_token    :str
    # refresh_token   :str 