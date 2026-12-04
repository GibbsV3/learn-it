# Repository architecture

Learn-it is a monorepo for an AI-assisted learning platform. The [Lesson Engine](../services/lesson-engine/README.md) is its current service. The [Python version pin](../.python-version) and [dependency pins](../requirements.txt) live at the repository root.

## Lesson Engine

| Entry point | Current behavior |
| --- | --- |
| [src/main.py](../services/lesson-engine/src/main.py) | Reads `OPENAI_API_KEY` from a local `.env`, sends a sample prompt to the OpenAI Responses API, and prints the returned text. |
| [src/plan.py](../services/lesson-engine/src/plan.py) | Declares `get_plan(client: OpenAI, request: str) -> str` and raises `NotImplementedError` when called. |

The [Lesson Engine design draft](design-docs/lesson-engine.md) records the intended request-to-plan flow and the open question of how callers will invoke the engine.
