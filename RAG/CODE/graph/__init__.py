"""Knowledge-graph extraction and entity normalization."""

from .extraction import (
    ENTITY_TYPES,
    RELATION_TYPES,
    EXTRACTION_PROMPT_VERSION,
    ChunkExtraction,
    DocumentExtractions,
    Entity,
    Relation,
    extract_chunk,
    extract_document,
)
from .normalize import entity_key, merge_entities

__all__ = [
    "ENTITY_TYPES", "RELATION_TYPES", "EXTRACTION_PROMPT_VERSION",
    "Entity", "Relation", "ChunkExtraction", "DocumentExtractions",
    "extract_chunk", "extract_document", "entity_key", "merge_entities",
]
