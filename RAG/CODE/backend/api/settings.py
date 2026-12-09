"""Non-secret HTTP configuration."""

from dataclasses import dataclass
import os


@dataclass(frozen=True)
class ApiSettings:
    allow_registration: bool = False
    # No sign-in: every visitor shares one workspace. Only for a private or throwaway demo.
    open_workspace: bool = False
    session_hours: int = 12
    max_upload_bytes: int = 25 * 1024 * 1024
    max_documents_per_user: int = 10
    demo_banner: bool = False
    max_question_chars: int = 4000
    rate_capacity: int = 20
    rate_per_minute: float = 10.0
    login_rate_capacity: int = 10
    login_rate_per_minute: float = 5.0
    allowed_origins: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if min(self.session_hours, self.max_upload_bytes, self.max_documents_per_user, self.max_question_chars, self.rate_capacity,
               self.login_rate_capacity) <= 0 or min(self.rate_per_minute, self.login_rate_per_minute) <= 0:
            raise ValueError("API limits must be positive")

    @classmethod
    def from_env(cls) -> "ApiSettings":
        return cls(
            allow_registration=os.getenv("RAGIFY_ALLOW_REGISTRATION", "false").lower() == "true",
            open_workspace=os.getenv("RAGIFY_OPEN_WORKSPACE", "false").lower() == "true",
            session_hours=int(os.getenv("RAGIFY_SESSION_HOURS", "12")),
            max_upload_bytes=int(os.getenv("RAGIFY_MAX_UPLOAD_BYTES", str(25 * 1024 * 1024))),
            max_documents_per_user=int(os.getenv("RAGIFY_MAX_DOCUMENTS_PER_USER", "10")),
            demo_banner=os.getenv("RAGIFY_DEMO_BANNER", "false").lower() == "true",
            max_question_chars=int(os.getenv("RAGIFY_MAX_QUESTION_CHARS", "4000")),
            rate_capacity=int(os.getenv("RAGIFY_RATE_CAPACITY", "20")),
            rate_per_minute=float(os.getenv("RAGIFY_RATE_PER_MINUTE", "10")),
            login_rate_capacity=int(os.getenv("RAGIFY_LOGIN_RATE_CAPACITY", "10")),
            login_rate_per_minute=float(os.getenv("RAGIFY_LOGIN_RATE_PER_MINUTE", "5")),
            allowed_origins=tuple(origin.strip() for origin in os.getenv("RAGIFY_ALLOWED_ORIGINS", "").split(",") if origin.strip()),
        )
