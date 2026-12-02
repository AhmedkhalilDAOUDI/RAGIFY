"""Probe configured hosted NIM models without printing credentials or document text."""

import argparse
import json
import mimetypes
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from backend.nim import NimClient, NimResponseError, NimSettings


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--embedding-model", required=True)
    parser.add_argument("--reranking-model", required=True)
    parser.add_argument("--llm-model", required=True)
    parser.add_argument("--ocr-image", type=Path)
    parser.add_argument("--ocr-model")
    args = parser.parse_args()
    report = {}
    with NimClient(NimSettings.from_env()) as client:
        operations = {
            "models": (None, client.list_models),
            "embedding": (args.embedding_model, lambda: client.embed(["A short test passage."], "passage", args.embedding_model)),
            "reranking": (args.reranking_model, lambda: client.rerank("test", ["A short test passage."], args.reranking_model)),
            "chat": (args.llm_model, lambda: client.chat([{"role": "user", "content": "Say hello."}], args.llm_model)),
        }
        if args.ocr_image:
            operations["ocr"] = (args.ocr_model or client.settings.ocr_model,
                                 lambda: client.ocr(args.ocr_image.read_bytes(),
                                                    mimetypes.guess_type(args.ocr_image.name)[0] or "application/octet-stream",
                                                    args.ocr_model))
        for name, (model_id, operation) in operations.items():
            entry = {"model_id": model_id, "ok": False, "status_code": None,
                     "latency_seconds": None, "usage": {}}
            client.last_metadata = None
            try:
                result = operation()
                entry["ok"] = True
                if name == "embedding":
                    entry["embedding_dim"] = len(result[0])
                if name == "models":
                    entry["model_count"] = len(result)
                if name == "chat":
                    entry["finish_reason"] = result.finish_reason
                    entry["reasoning_tokens"] = result.reasoning_tokens
                if name == "ocr":
                    entry["detection_count"] = len(result)
            except NimResponseError as exc:
                entry["error"] = type(exc).__name__
                entry["status_code"] = exc.status_code
            except ValueError:
                entry["error"] = "ConfigurationError"
            except OSError:
                entry["error"] = "InputError"
            if client.last_metadata:
                entry["status_code"] = client.last_metadata.status_code
                entry["latency_seconds"] = client.last_metadata.latency_seconds
                entry["usage"] = client.last_metadata.usage
            report[name] = entry
    print(json.dumps(report, sort_keys=True))


if __name__ == "__main__":
    main()
