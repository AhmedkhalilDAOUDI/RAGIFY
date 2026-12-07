"""Non-secret HTTP configuration."""

from dataclasses import dataclass
import os


@dataclass(frozen=True)
class ApiSettings:
    owner_id: str = "local"
    max_upload_bytes: int = 25 * 1024 * 1024
    max_question_chars: int = 4000
    rate_capacity: int = 20
    rate_per_minute: float = 10.0
    allowed_origins: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.owner_id or min(self.max_upload_bytes, self.max_question_chars, self.rate_capacity) <= 0 or self.rate_per_minute <= 0:
            raise ValueError("API limits must be positive")

    @classmethod
    def from_env(cls) -> "ApiSettings":
        return cls(
            owner_id=os.getenv("RAGIFY_OWNER_ID", "local"),
            max_upload_bytes=int(os.getenv("RAGIFY_MAX_UPLOAD_BYTES", str(25 * 1024 * 1024))),
            max_question_chars=int(os.getenv("RAGIFY_MAX_QUESTION_CHARS", "4000")),
            rate_capacity=int(os.getenv("RAGIFY_RATE_CAPACITY", "20")),
            rate_per_minute=float(os.getenv("RAGIFY_RATE_PER_MINUTE", "10")),
            allowed_origins=tuple(origin.strip() for origin in os.getenv("RAGIFY_ALLOWED_ORIGINS", "").split(",") if origin.strip()),
        )
