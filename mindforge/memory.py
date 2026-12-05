"""Memory layer for MindForge."""

from __future__ import annotations

import json
import math
import os
from datetime import datetime, timezone
from pathlib import Path
import tempfile
from typing import Any


class MemoryStore:
    """Persistent memory store with typed memory entries and keyword retrieval."""

    def __init__(self, path: str | Path):
        self.path = Path(path).expanduser()
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.write_text("[]", encoding="utf-8")

    def _read(self) -> list[dict[str, Any]]:
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
            return data if isinstance(data, list) else []
        except (json.JSONDecodeError, OSError):
            return []

    def _write(self, data: list[dict[str, Any]]) -> None:
        payload = json.dumps(data, indent=2)
        fd, tmp_name = tempfile.mkstemp(dir=self.path.parent, prefix=f".{self.path.name}.", suffix=".tmp")
        tmp_path = Path(tmp_name)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as handle:
                handle.write(payload)
            os.replace(tmp_path, self.path)
        except BaseException:
            tmp_path.unlink(missing_ok=True)
            raise

    def add(
        self,
        text: str,
        *,
        title: str | None = None,
        memory_type: str = "note",
        tags: list[str] | None = None,
        source: str = "user",
        importance: float = 1.0,
    ) -> dict[str, Any]:
        if not text or not text.strip():
            raise ValueError("Memory text cannot be empty.")

        try:
            parsed_importance = float(importance)
        except (TypeError, ValueError) as error:
            raise ValueError("Memory importance must be a finite number.") from error
        if not math.isfinite(parsed_importance):
            raise ValueError("Memory importance must be a finite number.")

        normalized = text.strip()
        records = self._read()
        record = {
            "id": f"mem-{len(records) + 1}",
            "title": title or normalized[:48] or "untitled memory",
            "type": memory_type,
            "text": normalized,
            "tags": [tag.strip().lower() for tag in (tags or []) if tag and tag.strip()],
            "source": source,
            "importance": max(0.1, min(5.0, parsed_importance)),
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        records.append(record)
        self._write(records)
        return record

    def search(self, query: str, *, memory_type: str | None = None, limit: int = 5) -> list[dict[str, Any]]:
        if limit <= 0:
            return []
        q = query.lower().strip()
        if not q:
            records = self._read()
            if memory_type:
                records = [record for record in records if record.get("type") == memory_type]
            return list(reversed(records))[:limit]

        ranked: list[tuple[float, dict[str, Any]]] = []
        for record in self._read():
            if memory_type and record.get("type") != memory_type:
                continue

            text = (record.get("text") or "").lower()
            title = (record.get("title") or "").lower()
            tags = " ".join(record.get("tags") or []).lower()
            match_score = 0.0

            if q in text:
                match_score += 4.0
            if q in title:
                match_score += 2.0
            match_score += sum(0.5 for token in q.split() if token in text)
            match_score += sum(0.7 for token in q.split() if token in tags)

            if match_score > 0:
                ranked.append((match_score + float(record.get("importance") or 1.0), record))

        ranked.sort(key=lambda item: item[0], reverse=True)
        return [record for _, record in ranked[:limit]]

    def recent(self, *, limit: int = 5) -> list[dict[str, Any]]:
        if limit <= 0:
            return []
        records = self._read()
        return list(reversed(records))[:limit]

    def by_type(self, memory_type: str, *, limit: int = 10) -> list[dict[str, Any]]:
        records = [record for record in self._read() if record.get("type") == memory_type]
        return records[-limit:]

    def count(self) -> int:
        return len(self._read())

    def stats(self) -> dict[str, Any]:
        records = self._read()
        by_type: dict[str, int] = {}
        for record in records:
            key = record.get("type", "note")
            by_type[key] = by_type.get(key, 0) + 1
        return {"total": len(records), "by_type": by_type}
