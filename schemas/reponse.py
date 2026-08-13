from datetime import datetime, timezone

from pydantic import BaseModel

from schemas.student import StudentReponse


def success_reponse(status_code, message, data, path):
    return {
        "statusCode": status_code,
        "message": message,
        "data": data,
        "error": None,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "path": path,
    }
