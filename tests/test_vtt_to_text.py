from __future__ import annotations

import sys
import unittest
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from vtt_to_text import clean_caption_text, parse_cues, timestamp_seconds, vtt_to_text


class TimestampTests(unittest.TestCase):
    def test_parses_minutes_seconds(self) -> None:
        self.assertEqual(timestamp_seconds("02:03.500"), 123.5)

    def test_parses_hours(self) -> None:
        self.assertEqual(timestamp_seconds("01:02:03.250"), 3723.25)

    def test_accepts_srt_decimal_separator(self) -> None:
        self.assertEqual(timestamp_seconds("00:01,750"), 1.75)


class CleanupTests(unittest.TestCase):
    def test_removes_vtt_markup(self) -> None:
        self.assertEqual(clean_caption_text("<v Mark>Hello</v>"), "Hello")

    def test_decodes_entities_and_normalizes_spaces(self) -> None:
        self.assertEqual(clean_caption_text("A&nbsp;  &amp;  B"), "A & B")


class CueTests(unittest.TestCase):
    def test_parses_basic_cue(self) -> None:
        cues = parse_cues("WEBVTT\n\n00:00:01.000 --> 00:00:02.000\nHello")
        self.assertEqual(cues, [(1.0, 2.0, "Hello")])

    def test_joins_multiline_caption(self) -> None:
        cues = parse_cues("WEBVTT\n\n00:00:01.000 --> 00:00:02.000\nHello\nworld")
        self.assertEqual(cues[0][2], "Hello world")

    def test_ignores_notes_and_keeps_cue_identifier(self) -> None:
        sample = "WEBVTT\n\nNOTE private editor note\nignore me\n\ncue-7\n00:00:03.000 --> 00:00:04.000\nKeep me"
        self.assertEqual(parse_cues(sample)[0][2], "Keep me")

    def test_renders_optional_timestamp(self) -> None:
        sample = "WEBVTT\n\n00:01:05.000 --> 00:01:06.000\nBreakfast?"
        self.assertEqual(vtt_to_text(sample, include_timestamps=True), "[01:05] Breakfast?")


if __name__ == "__main__":
    unittest.main()

