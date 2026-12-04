# Lesson Engine

The Lesson Engine is intended to turn lesson requests into plans. See the [repository architecture](../../docs/architecture.md#lesson-engine) for the current entry points and the [design draft](../../docs/design-docs/lesson-engine.md) for the planned behavior.

## Run the OpenAI smoke script

Set up the [local Python environment](../../CONTRIBUTING.md#local-setup). Create `services/lesson-engine/.env` using [`.env.example`](.env.example) as a guide and set `OPENAI_API_KEY` to your key. Run the script from the repository root to send the sample prompt to OpenAI and print the result.

```powershell
.\.venv\Scripts\python.exe services/lesson-engine/src/main.py
```

On macOS and Linux, use `.venv/bin/python` with the same script path.
