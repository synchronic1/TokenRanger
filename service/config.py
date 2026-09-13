from __future__ import annotations

from typing import Optional

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configuration for the TokenRanger compression service."""

    ollama_base_url: str = "http://localhost:11434"
    ollama_timeout: float = 3.0

    service_host: str = "127.0.0.1"
    service_port: int = 8100

    gpu_compression_model: str = "qwen3:8b"
    gpu_fast_model: str = "qwen3:4b"
    gpu_max_context: int = 8192

    cpu_compression_model: str = "qwen3:1.7b"
    cpu_fast_model: str = "qwen3:1.7b"
    cpu_max_context: int = 8192

    probe_cache_ttl: float = 300.0

    log_level: str = "INFO"
    # Optional[...] rather than `str | None`: pydantic evaluates field annotations at
    # class-creation time, and on Python 3.9 (macOS system Python) `str | None` raises
    # TypeError there because pydantic ships no eval_type_backport for it. The
    # `from __future__ import annotations` above does not help — pydantic resolves the
    # string itself. See ruff.toml for why UP045 is disabled.
    metrics_file: Optional[str] = None

    model_config = SettingsConfigDict(env_prefix="TOKENRANGER_")
