#!/usr/bin/env python3
"""Convert a WebVTT caption file into readable plain text."""

from __future__ import annotations

import argparse
import html
import re
from pathlib import Path


TIMING_RE = re.compile(
    r"^(?P<start>(?:\d{2}:)?\d{2}:\d{2}[.,]\d{3})\s+-->\s+"
    r"(?P<end>(?:\d{2}:)?\d{2}:\d{2}[.,]\d{3})(?:\s+.*)?$"
)
TAG_RE = re.compile(r"<[^>]+>")


def timestamp_seconds(value: str) -> float:
    """Return a VTT or SRT-style timestamp as seconds."""
    normalized = value.replace(",", ".")
    parts = normalized.split(":")
    if len(parts) == 2:
        hours = 0
        minutes, seconds = parts
    elif len(parts) == 3:
        hours, minutes, seconds = parts
    else:
        raise ValueError(f"Unsupported timestamp: {value}")
    return int(hours) * 3600 + int(minutes) * 60 + float(seconds)


def clean_caption_text(value: str) -> str:
    """Remove VTT markup, decode entities, and normalize whitespace."""
    without_tags = TAG_RE.sub("", value)
    decoded = html.unescape(without_tags).replace("\u00a0", " ")
    return " ".join(decoded.split())


def parse_cues(content: str) -> list[tuple[float, float, str]]:
    """Parse caption cues while ignoring headers, notes, and cue identifiers."""
    normalized = content.replace("\r\n", "\n").replace("\r", "\n")
    cues: list[tuple[float, float, str]] = []

    for block in re.split(r"\n\s*\n", normalized.strip()):
        lines = [line.strip() for line in block.splitlines() if line.strip()]
        if not lines or lines[0] == "WEBVTT" or lines[0].startswith(("NOTE", "STYLE", "REGION")):
            continue

        timing_index = next((i for i, line in enumerate(lines) if "-->" in line), None)
        if timing_index is None:
            continue
        match = TIMING_RE.match(lines[timing_index])
        if not match:
            continue

        text = clean_caption_text(" ".join(lines[timing_index + 1 :]))
        if text:
            cues.append(
                (
                    timestamp_seconds(match.group("start")),
                    timestamp_seconds(match.group("end")),
                    text,
                )
            )
    return cues


def vtt_to_text(content: str, include_timestamps: bool = False) -> str:
    """Render parsed cues as one readable line per cue."""
    rendered: list[str] = []
    for start, _end, text in parse_cues(content):
        if include_timestamps:
            minutes, seconds = divmod(int(start), 60)
            rendered.append(f"[{minutes:02d}:{seconds:02d}] {text}")
        else:
            rendered.append(text)
    return "\n".join(rendered)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("caption_file", type=Path)
    parser.add_argument("--timestamps", action="store_true")
    args = parser.parse_args()
    print(vtt_to_text(args.caption_file.read_text(encoding="utf-8"), args.timestamps))


if __name__ == "__main__":
    main()

