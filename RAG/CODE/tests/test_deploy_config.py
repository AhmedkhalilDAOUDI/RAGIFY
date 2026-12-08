"""Checks that deployment files keep private configuration out of source and manifests."""

from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[3]


def test_render_secrets_and_docker_exclusions():
    render = (ROOT / "render.yaml").read_text()
    blocks = re.findall(r"(?ms)^      - key: (\S+)\n(.*?)(?=^      - key: |\Z)", render)
    entries = {key: body for key, body in blocks}
    for key in ("NVIDIA_API_KEY", "NEO4J_URI", "NEO4J_USER", "NEO4J_PASSWORD",
                "NVIDIA_BASE_URL", "NVIDIA_RERANKING_URL", "NVIDIA_CV_URL", "NVIDIA_LLM_MODEL",
                "NVIDIA_EMBEDDING_MODEL", "NVIDIA_RERANKING_MODEL", "NVIDIA_OCR_MODEL", "NVIDIA_EXTRACTION_MODEL"):
        assert "sync: false" in entries[key]
        assert "value:" not in entries[key]
    ignored = set((ROOT / ".dockerignore").read_text().splitlines())
    assert {".env*", "**/.env", "**/*.env", "**/.env*", "EVIDENCE_ARCHIVE/", "TRASH/", "EXPERIMENTS/"} <= ignored
