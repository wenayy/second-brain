"""Sort a project into one type (a "shelf" in the vault)."""

from __future__ import annotations

import re
from typing import Dict, List

# type id -> (folder name in the vault, label shown to people)
TYPES = {
    "browser-extension": ("extensions", "Browser extensions"),
    "macos-app": ("mac-apps", "macOS and iOS apps"),
    "ai-agent": ("ai-and-rag", "AI, agents and RAG"),
    "web-app": ("web-apps", "Web apps"),
    "backend": ("backend-and-devops", "Backend, infra and DevOps"),
    "automation": ("bots-and-automation", "Bots, scrapers and automation"),
    "data": ("data-and-finance", "Data, ML and finance"),
    "web3": ("web3", "Web3 and blockchain"),
    "cli-tool": ("tools-and-libraries", "Tools and libraries"),
    "notes": ("notes-and-learning", "Notes, study and practice"),
    "other": ("other", "Other"),
}

AI_WORDS = ("rag", "llm", "agent", "agentic", "gpt", "claude", "embedding", "langchain",
            "vector", "chatbot", "copilot", "genai", "openai", "anthropic", "prompt")
AUTOMATION_WORDS = ("bot", "scraper", "scrape", "automation", "cron", "telegram", "discord",
                    "twitter", "tweet", "notifier", "alert", "clip", "youtube", "harvest")
NOTES_WORDS = ("notes", "learning", "practice", "leetcode", "assignment", "tutorial",
               "course", "playbook", "primer", "study", "exercises", "solutions", "week-")
DATA_WORDS = ("analytics", "dashboard", "credit", "finance", "fund", "sip", "xirr",
              "prediction", "forecast", "risk", "invoice", "trading", "price")
BACKEND_WORDS = ("docker", "kubernetes", "k8s", "ci-cd", "prometheus", "autoscale",
                 "scalable", "orchestration", "websocket", "server", "api")


def _has(text: str, words) -> bool:
    """True if any word starts a word in text ('agent' also finds 'agents')."""
    return any(re.search(r"(?<![a-z])" + re.escape(w), text) for w in words)


def _name_has(name: str, words) -> bool:
    """Project names glue words together (vitaminbot), so match anywhere."""
    return any(w in name for w in words)


def classify(facts: Dict[str, object]) -> str:
    flags: List[str] = list(facts.get("flags") or [])  # type: ignore[arg-type]
    fw: List[str] = list(facts.get("frameworks") or [])  # type: ignore[arg-type]
    langs: List[str] = list(facts.get("languages") or [])  # type: ignore[arg-type]
    name = str(facts.get("folder", "")).lower().replace("_", "-")
    blurb = " ".join(str(facts.get(k) or "") for k in
                     ("description", "readme_title", "readme_intro")).lower()
    text = f"{name} {blurb}"

    if "browser-extension" in flags:
        return "browser-extension"
    if {"swift-package", "xcode", "swiftui", "appkit", "uikit"} & set(flags) \
            or (langs[:1] and langs[0] in ("swift", "objective-c")):
        return "macos-app"
    if _name_has(name, NOTES_WORDS) or (facts.get("markdown_files", 0) or 0) > max(
            5, int(facts.get("file_count", 0) or 0) * 0.6):  # type: ignore[operator]
        return "notes"
    ai_fw = {"openai", "anthropic", "langchain", "langgraph", "llamaindex", "crewai",
             "autogen", "chromadb", "pinecone", "faiss", "qdrant", "embeddings", "whisper"}
    if set(fw) & ai_fw or _has(text, AI_WORDS) or re.search(r"(?<![a-z])ai(?![a-z])", text):
        return "ai-agent"
    if {"web3", "solana"} & set(fw) or "solidity" in langs or _name_has(name, ("web3", "dapp", "wallet", "blockchain", "solana", "ether")):
        return "web3"
    if _name_has(name, AUTOMATION_WORDS) or {"discord", "telegram", "puppeteer", "playwright",
                                         "selenium", "yt-dlp", "ffmpeg"} & set(fw):
        return "automation"
    if {"pandas", "scikit-learn", "pytorch", "tensorflow", "streamlit", "plotly",
            "duckdb", "jupyter"} & set(fw + langs) or _has(name, DATA_WORDS):
        return "data"
    if "docker" in flags and not {"react", "next.js", "vue", "svelte"} & set(fw) \
            or _has(name, BACKEND_WORDS) or {"express", "fastapi", "flask", "django", "trpc",
                                             "fastify", "hono"} & set(fw) and not \
            {"react", "next.js", "vue", "svelte"} & set(fw):
        return "backend"
    if {"react", "next.js", "vue", "svelte", "angular", "tailwind"} & set(fw) \
            or "html" in langs[:2] or "typescript" in langs[:1] or "javascript" in langs[:1]:
        if "cli" in flags:
            return "cli-tool"
        return "web-app"
    if "cli" in flags or langs[:1] and langs[0] in ("rust", "go", "c", "c++", "python", "shell"):
        return "cli-tool"
    return "other"


def type_folder(type_id: str) -> str:
    return TYPES.get(type_id, TYPES["other"])[0]


def type_label(type_id: str) -> str:
    return TYPES.get(type_id, TYPES["other"])[1]
