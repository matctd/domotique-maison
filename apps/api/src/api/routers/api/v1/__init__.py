from fastapi import Depends, HTTPException, params
from mistralai_capabilities.apps.caller import serving_token


def require_caller() -> str:
    token = serving_token()
    if token is None:
        raise HTTPException(status_code=401, detail="Authentification requise")
    return token


dependencies: tuple[params.Depends, ...] = (Depends(require_caller),)
