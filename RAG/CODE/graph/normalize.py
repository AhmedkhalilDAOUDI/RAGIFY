"""Stable entity identifiers and deterministic duplicate merging."""

from collections import Counter
import re
import unicodedata

from .extraction import Entity


def entity_key(name: str, type: str) -> str:
    normalized = unicodedata.normalize("NFKD", unicodedata.normalize("NFKC", name.casefold()))
    normalized = "".join(char for char in normalized if not unicodedata.combining(char))
    normalized = re.sub(r"[^\w]+", " ", normalized, flags=re.UNICODE).strip()
    words = normalized.split()
    if words and words[0] in {"the", "a", "an", "le", "la", "les", "l", "un", "une"}:
        words.pop(0)
    return f"{type.upper()}:{' '.join(words)}"


def merge_entities(entities: list[Entity]) -> list[Entity]:
    groups: dict[str, list[Entity]] = {}
    for entity in entities:
        groups.setdefault(entity.key, []).append(entity)
    merged = []
    for key, group in sorted(groups.items()):
        names = Counter(entity.name for entity in group)
        name = min(names, key=lambda candidate: (-names[candidate], candidate.casefold(), candidate))
        description = min((entity.description[:500] for entity in group), key=lambda value: (-len(value), value))
        merged.append(Entity(key, name, group[0].type, description))
    return merged
