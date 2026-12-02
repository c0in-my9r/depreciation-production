# DEPRECIATION — production showcase

[![Episode 1 cover: My Smart Door Won't Let Me Leave](assets/episode-01-cover.jpg)](https://www.youtube.com/shorts/6pCrDBOakmc)

**[Watch “My Smart Door Won’t Let Me Leave” — DEPRECIATION Episode 1](https://www.youtube.com/shorts/6pCrDBOakmc)**

DEPRECIATION is an original animated comedy about two roommates living in an apartment where everyday life comes with a subscription. This repository shows a small, public slice of the work required to move an AI-assisted episode from premise to release.

## My contribution

- Defined and refined the series premise and creative direction.
- Guided AI-assisted visual and production work.
- Reviewed scripts, staging, pacing, continuity, and mobile readability.
- Prepared and checked captions and release materials.
- Separated finished public episodes from unreleased production work.

The released episode uses AI-assisted animation and synthetic character voices. Creative selection, revision, quality review, and publication decisions remained human-directed.

## A repeatable production path

1. **Premise:** start with one recognizable product frustration and push it into absurd subscription logic.
2. **Script:** keep the setup clear, the escalation visual, and the final beat short enough to land on mobile.
3. **Visual production:** establish characters and locations, generate/select material, and correct continuity problems.
4. **Edit and captions:** tighten timing, keep captions readable, and verify dialogue against the finished cut.
5. **Release QA:** review the title, description, thumbnail, disclosures, links, and public playback.

See [production notes](docs/PRODUCTION_NOTES.md) for the practical review checklist used in this showcase.

## Public artifacts in this repository

- The public Episode 1 cover image.
- The episode’s English WebVTT captions, recovered from the public YouTube release.
- A small standard-library Python tool for turning WebVTT captions into readable text.
- Nine focused unit tests for timestamp parsing, markup cleanup, cue handling, and transcript output.

Run the tests with:

```bash
python3 -m unittest discover -s tests -v
```

Convert the included captions with:

```bash
python3 tools/vtt_to_text.py captions/episode-01.en.vtt
```

## Scope and privacy

This is not the complete production archive. It does not include unreleased episodes, private prompts, model credentials, full-resolution production sources, voice assets, or internal channel analytics. The linked public episode is the released result; the included tool is a small standalone portfolio example.

