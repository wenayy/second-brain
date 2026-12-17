#!/usr/bin/env python3
"""Start the second brain's MCP server. AI apps run this file for you, e.g.

    claude mcp add second-brain -- python3 ~/second-brain/mcp_server.py
"""
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent
sys.path.insert(0, str(REPO))

from brain.config import load_config  # noqa: E402
from brain.mcp import serve  # noqa: E402

if __name__ == "__main__":
    serve(load_config(REPO / "brain.config.json").vault_path)
