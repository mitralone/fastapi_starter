class HealthService:
    def check(self) -> dict:
        return {
            "status": "ok",
            "service": "fastapi-starter",
        }
        