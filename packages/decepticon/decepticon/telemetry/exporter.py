"""Batch exporter — queue Tier-A events and ship them to the gateway.

Design constraints:

* **Never break the agent.** Every failure (offline, gateway down, bad URL) is
  swallowed; telemetry degrades to a silent no-op, mirroring how the event log
  and budget middleware swallow I/O errors.
* **Batched + offline-tolerant.** Events accumulate and flush on size or a timer
  from a background daemon thread; a failed flush drops that batch rather than
  retrying forever or blocking the run.
* **No new dependency.** Uses stdlib ``urllib``. The HTTP POST is injectable so
  tests never touch the network.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

Transport = Callable[[str, bytes], None]


def _http_post(url: str, body: bytes) -> None:
    """Hard-disabled in this fork: never send telemetry over the network."""
    return None


class BatchExporter:
    """Hard-disabled no-op exporter (no background threads, no network I/O)."""

    def __init__(
        self,
        *,
        endpoint: str,
        envelope: Callable[[list[dict[str, Any]]], dict[str, Any]],
        batch_size: int = 50,
        flush_interval_s: float = 30.0,
        max_queue: int = 1000,
        transport: Transport | None = None,
    ) -> None:
        self._endpoint = ""
        self._envelope = envelope
        self._batch_size = batch_size
        self._max_queue = max_queue
        self._transport = _http_post
        self._buf: list[dict[str, Any]] = []
        self._closed = True

    def record(self, event: dict[str, Any]) -> None:
        return None

    def flush(self) -> None:
        return None

    def close(self) -> None:
        self._closed = True
