"""Settings for the second brain.

Settings live in a small JSON file (``brain.config.json`` at the repo root).
Every value has a sensible default, so the file is optional.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional

DEFAULT_ROOTS = [
    "~/Developer",
    "~/Projects",
    "~/projects",
    "~/code",
    "~/Code",
    "~/Documents/GitHub",
    "~/Desktop/projects",
]

# Folders we never walk into. They are either huge (dependencies, build
# output) or private (photos, mail, keychains).
DEFAULT_IGNORE_DIRS = [
    ".git", "node_modules", "bower_components", "vendor", "Pods", "Carthage",
    ".venv", "venv", "env", "__pycache__", ".mypy_cache", ".pytest_cache",
    ".tox", "dist", "build", "out", "target", ".next", ".nuxt", ".svelte-kit",
    ".turbo", ".cache", ".parcel-cache", "coverage", "DerivedData", ".gradle",
    ".idea", ".vscode", ".expo", ".angular", "site-packages",
    "Library", "Pictures", "Photos", "Music", "Movies", "Downloads",
    ".Trash", "Applications",
]

# Files we never read, even if they sit inside a project.
DEFAULT_SECRET_PATTERNS = [
    ".env", ".env.*", "*.pem", "*.key", "*.p12", "*.pfx", "*.keystore",
    "id_rsa*", "id_ed25519*", "*secret*", "*credential*", "*.sqlite",
    "*.db", "service-account*.json", "*.mobileprovision",
]


@dataclass
class Config:
    roots: List[str] = field(default_factory=lambda: list(DEFAULT_ROOTS))
    vault: str = "vault"
    ignore_dirs: List[str] = field(default_factory=lambda: list(DEFAULT_IGNORE_DIRS))
    secret_patterns: List[str] = field(default_factory=lambda: list(DEFAULT_SECRET_PATTERNS))
    max_depth: int = 3
    model: str = "claude-haiku-5-5"
    use_ai: bool = True

    @property
    def vault_path(self) -> Path:
        return Path(os.path.expanduser(self.vault)).resolve()

    def root_paths(self) -> List[Path]:
        out = []
        for r in self.roots:
            p = Path(os.path.expanduser(r))
            if p.is_dir():
                out.append(p.resolve())
        return out


def load_config(path: Optional[Path] = None) -> Config:
    """Read the JSON config file if it exists, otherwise use defaults."""
    cfg = Config()
    if path is None:
        path = Path("brain.config.json")
    if path.is_file():
        data = json.loads(path.read_text(encoding="utf-8"))
        for key, value in data.items():
            if hasattr(cfg, key):
                setattr(cfg, key, value)
        # A relative vault path is relative to the config file.
        if not os.path.isabs(os.path.expanduser(cfg.vault)):
            cfg.vault = str((path.parent / cfg.vault).resolve())
    return cfg
