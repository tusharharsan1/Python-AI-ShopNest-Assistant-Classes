# Class 1: the starter

| File | What it is |
|---|---|
| `app/config.py` | given: the two model names |
| `app/main.py` | given: the app and the error handler. **You type** `ChatIn` and the `/chat` route |
| `app/assistant.py` | not here yet. **You make this file in class**, with the agent and later the two rules |
| `demos/one_call.py` | given: the address, the key header and two messages. **You type** `ask` and the three calls |
| `demos/same_call.py` | given: the same two questions with Pydantic AI. We only read it and run it |
| `chat.py` | given: talk to the assistant in the terminal |
| `saved-answers.md` | real answers of the model and the catalog, for days when something does not run |

## Before class

1. **Make your own folder** `assistant/`, next to the cloned repository:

```bash
cp -R shopnest-assistant/given/class-1 assistant
cd assistant && python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
```

2. **Get a free Gemini key** from [Google AI Studio](https://aistudio.google.com/apikey). If you made one in the search class, use the same key. Your limits are on [this page](https://aistudio.google.com/rate-limit).
3. **Type the key in the terminal**, never in a file. Paste it after the first line and press Enter:

```bash
read -rs GEMINI_API_KEY && export GEMINI_API_KEY
export PYDANTIC_AI_NO_BANNER=1 PYDANTIC_AI_NO_VERSION_CHECK=1
```

`uvicorn app.main:app` does not start before you have typed `app/assistant.py` in class. That is normal.

## The catalog (only for the person who shows it)

Three small searches in class go to our catalog on port 8000. Start MySQL and Redis, then the catalog of the last classes. The products are loaded once, in the folder of the catalog, with `python -m scripts.load_products`.

- **No catalog on your laptop?** The [repository of the Docker class](https://github.com/tusharharsan1/python-class-29-Docker-reference-project) starts one with Docker. Its searches go to port 18080, so write 18080 where the class says 8000.
- **Nothing runs?** The answers of all three searches are in `saved-answers.md`.

## If something goes wrong

| You see | What it means |
|---|---|
| `KeyError: 'GEMINI_API_KEY'` or `Set the GOOGLE_API_KEY environment variable` | the key was typed in another terminal window |
| `400` | often a wrong key |
| `429` | a limit of your Google project is reached. Wait a minute |
| `503` from our own service | both models gave an error. The reason is in the window of `uvicorn` |
| `No module named 'app.assistant'` | you have not typed `app/assistant.py` yet |

The finished files are in the main folder of the repository.
