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
    assert {".git", ".env*", "**/.env", "**/*.env", "**/.env*", "EVIDENCE_ARCHIVE/", "TRASH/", "EXPERIMENTS/"} <= ignored


def test_ci_triggers_permissions_and_jobs():
    ci = (ROOT / ".github/workflows/ci.yml").read_text()
    assert "on: [push, pull_request]" in ci
    assert re.findall(r"(?m)^ *permissions:.*\n((?: +[^\n]+\n)*)", ci) == ["  contents: read\n"]
    jobs = ci.split("\njobs:\n", 1)[1]
    assert set(re.findall(r"(?m)^  ([\w-]+):$", jobs)) == {"unit", "integration", "frontend", "e2e", "docker", "secrets"}
    assert "fetch-depth: 0" in jobs and "--log-opts=--all" in jobs


def test_neo4j_credentials_come_from_the_environment_or_job():
    compose = (ROOT / "compose.yaml").read_text()
    ci = (ROOT / ".github/workflows/ci.yml").read_text()
    assert "secrets." not in ci
    assignments = re.findall(r"\b(NEO4J_AUTH|NEO4J_PASSWORD)(?:=|: *)\s*(.+)$", ci + compose, re.M)
    assert set(assignments) == {
        ("NEO4J_PASSWORD", "$(openssl rand -hex 32)"),
        ("NEO4J_AUTH", '"neo4j/$NEO4J_PASSWORD" neo4j:2026.10.2'),
        ("NEO4J_AUTH", '"neo4j/${NEO4J_PASSWORD:?Set NEO4J_PASSWORD in .env}"'),
        ("NEO4J_PASSWORD", '"${NEO4J_PASSWORD:?Set NEO4J_PASSWORD in .env}"'),
    }


def test_compose_binds_only_loopback_ports_and_waits_for_neo4j():
    compose = (ROOT / "compose.yaml").read_text()
    blocks = re.findall(r"(?m)^    ports:\n((?:      - [^\n]+\n)+)", compose)
    ports = [line.strip().removeprefix("- ").strip('"') for block in blocks for line in block.splitlines()]
    assert sorted(ports) == ["127.0.0.1:7687:7687", "127.0.0.1:8000:8000"]
    assert "NEO4J_URI: bolt://neo4j:7687" in compose
    assert "depends_on:\n      neo4j:\n        condition: service_healthy" in compose
    assert "/api/health" in compose
