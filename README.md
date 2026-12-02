# DEPRECIATION — production showcase

[![Episode 1 cover: My Smart Door Won't Let Me Leave](assets/episode-01-cover.jpg)](https://www.youtube.com/shorts/6pCrDBOakmc)

**[Watch “My Smart Door Won’t Let Me Leave” — DEPRECIATION Episode 1](https://www.youtube.com/shorts/6pCrDBOakmc)**

I kept thinking about how everything seems to come with a subscription now. Then I wondered how far you could take that joke before two roommates couldn’t even leave their own apartment. That became DEPRECIATION. This repo shows how I took the first episode from that premise to a finished Short.

## What I did

- Defined and refined the series premise and creative direction.
- Guided AI-assisted visual and production work.
- Reviewed scripts, staging, pacing, continuity, and mobile readability.
- Prepared and checked captions and release materials.
- Separated finished public episodes from unreleased production work.

I used AI-assisted animation and synthetic character voices. I made the calls on what to keep, what to redo, and when the episode was ready to post.

## How I put an episode together

1. **Premise:** start with one recognizable product frustration and push it into absurd subscription logic.
2. **Script:** keep the setup clear, the escalation visual, and the final beat short enough to land on mobile.
3. **Visual production:** establish characters and locations, generate/select material, and correct continuity problems.
4. **Edit and captions:** tighten timing, keep captions readable, and verify dialogue against the finished cut.
5. **Release QA:** review the title, description, thumbnail, disclosures, links, and public playback.

The most important production decision is whether a generated shot serves the story and preserves continuity, rather than whether it looks impressive in isolation. The final edit, captions, and release checks are separate quality gates.

See [production notes](docs/PRODUCTION_NOTES.md) for the practical review checklist used in this showcase.

## What you can try here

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

## Project status and limitations

This is not the complete production archive. It does not include unreleased episodes, private prompts, model credentials, full-resolution production sources, voice assets, or internal channel analytics. The linked public episode is the released result; the included tool is a small standalone portfolio example.

## More of my work

[Portfolio](https://jay-clites-work-archive.the-fi9der.chatgpt.site) · [GitHub profile](https://github.com/c0in-my9r) · [LinkedIn](https://www.linkedin.com/in/justin-clites/)
