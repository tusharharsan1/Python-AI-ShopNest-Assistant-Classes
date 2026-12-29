# Class 2: the starter

| File | What it is |
|---|---|
| `app/assistant.py` | the finished code of Class 1, and two hints. **You type** the form `SearchCriteria` and the agent `finder` |
| `app/main.py` | the finished code of Class 1, and one more error handler. **You type** the `/find` route |
| `app/shop.py` | given: the search in our own catalog |
| `demos/teammate.py` | given: the mystery. Run it, and **do not open it before Part 6** |
| `demos/price_from_text.py` | given: read a price with two rules and no AI |
| `demos/form_by_hand.py` | given: the form with `httpx`, without Pydantic AI |
| `demos/try_values.py`, `demos/must_or_may.py` | given: what Pydantic lets through |
| `demos/what_google_gets.py` | given: one of our rules does not travel to Google |
| `demos/price_is_a_must.py` | given: a must makes the model invent a price |
| `demos/check_find.py` | given: eight wishes and two scores |
| `saved-answers-class-2.md` | real answers of the model, for days when something does not run |

## Before class

1. **Get the starter.** Run this in the folder that holds `shopnest-assistant/` and your own `assistant/`:

```bash
cd shopnest-assistant && git pull && cd ..
mkdir -p assistant && cp -R shopnest-assistant/given/class-2/. assistant/
```

This writes over `app/assistant.py` and `app/main.py`. If you want to keep your own rules from Class 1, copy them somewhere else first.

2. **New here?** Then make the environment too: `cd assistant && python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`. The [README of Class 1](../class-1/README.md) shows how to get the free Gemini key.
3. **Type the key in both terminal windows today.** One window runs the service, and in the other one you run the small programs. Both need these two lines:

```bash
read -rs GEMINI_API_KEY && export GEMINI_API_KEY
export PYDANTIC_AI_NO_BANNER=1 PYDANTIC_AI_NO_VERSION_CHECK=1
```

`uvicorn app.main:app` does not start before you have typed `finder` in class. That is normal.

## The catalog: everybody needs it today

Start MySQL and Redis, and then the catalog of the last classes on port 8000. The products are loaded once, in the folder of the catalog, with `python -m scripts.load_products`.

**No catalog on your laptop?** The [repository of the Docker class](https://github.com/tusharharsan1/python-class-29-Docker-reference-project) starts one with Docker. Its searches go to port 18080. Then type this in both windows:

```bash
export CATALOG_URL=http://localhost:18080
```

## If something goes wrong

| You see | What it means |
|---|---|
| `ImportError: cannot import name 'finder'` | you have not typed the form and `finder` yet |
| `Set the GOOGLE_API_KEY environment variable` | this window has no key. Type the two lines of step 3 here too |
| `No module named 'app'` | start the file with `python -m demos.try_values`, with a dot and without `.py` |
| `503` "The shop is not answering right now" | the catalog does not run, or it runs on another port |
| `503` "The assistant is busy" | both models gave an error. The reason is in the window of `uvicorn` |
| `422` "I could not understand" | the model broke the rules of our form twice. The reason is in the window of `uvicorn` |
| `Connection refused` from `check_find.py` | our own service on port 8006 does not run |

The finished files are in the main folder of the repository.
