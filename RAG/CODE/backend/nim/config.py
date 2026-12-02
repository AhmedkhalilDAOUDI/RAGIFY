"""Server-side configuration for NVIDIA hosted inference."""

from dataclasses import dataclass, field
import os


@dataclass(frozen=True)
class NimSettings:
    api_key: str = field(repr=False)
    base_url: str = "https://integrate.api.nvidia.com/v1"
    llm_model: str = ""
    embedding_model: str = ""
    reranking_model: str = ""
    reranking_url: str = "https://ai.api.nvidia.com/v1/retrieval"
    cv_url: str = "https://ai.api.nvidia.com/v1/cv"
    ocr_model: str = "nvidia/nemotron-ocr-v1"
    timeout: float = 30.0
    max_retries: int = 3
    max_retry_delay: float = 30.0
    batch_size: int = 32

    def __post_init__(self) -> None:
        if not self.api_key:
            raise ValueError("NVIDIA_API_KEY is required")
        if self.timeout <= 0 or self.max_retries < 0 or self.batch_size <= 0 or self.max_retry_delay <= 0:
            raise ValueError("timeout, batch_size and max_retry_delay must be positive; max_retries must be nonnegative")

    @classmethod
    def from_env(cls) -> "NimSettings":
        return cls(
            api_key=os.environ.get("NVIDIA_API_KEY", ""),
            base_url=os.environ.get("NVIDIA_BASE_URL", cls.base_url),
            llm_model=os.environ.get("NVIDIA_LLM_MODEL", ""),
            embedding_model=os.environ.get("NVIDIA_EMBEDDING_MODEL", ""),
            reranking_model=os.environ.get("NVIDIA_RERANKING_MODEL", ""),
            reranking_url=os.environ.get("NVIDIA_RERANKING_URL", cls.reranking_url),
            cv_url=os.environ.get("NVIDIA_CV_URL", cls.cv_url),
            ocr_model=os.environ.get("NVIDIA_OCR_MODEL", cls.ocr_model),
            timeout=float(os.environ.get("NVIDIA_TIMEOUT", "30")),
            max_retries=int(os.environ.get("NVIDIA_MAX_RETRIES", "3")),
            max_retry_delay=float(os.environ.get("NVIDIA_MAX_RETRY_DELAY", "30")),
            batch_size=int(os.environ.get("NVIDIA_EMBEDDING_BATCH_SIZE", "32")),
        )
