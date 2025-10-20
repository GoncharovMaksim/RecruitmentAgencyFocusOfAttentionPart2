from fastapi import Header, HTTPException, status


API_TOKEN = "secret-token"


def require_token(x_api_token: str | None = Header(default=None)):
    if x_api_token != API_TOKEN:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or missing token")


