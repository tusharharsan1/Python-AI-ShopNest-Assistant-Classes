# ShopNest assistant

An AI assistant for the ShopNest shop, built in 8 classes with FastAPI and Pydantic AI. It runs next to the other ShopNest services, on port 8006.

| Folder or file | What it is |
|---|---|
| `given/class-1/` | the start for Class 1, with its own [README](given/class-1/README.md). Copy it and type along |
| `given/class-2/` | the start for Class 2, with its own [README](given/class-2/README.md) |
| `app/` | the service, finished up to the latest class |
| `demos/one_call.py` | one plain HTTP call to the model, and why it forgets |
| `demos/same_call.py` | the same two questions with Pydantic AI, in half the lines |
| `demos/teammate.py` | Class 2: the quick version that shows a phone above her budget |
| `demos/form_by_hand.py` | Class 2: a filled form from the model, without Pydantic AI |
| `demos/check_find.py` | Class 2: eight wishes and two scores for `/find` |
| `chat.py` | talk to the assistant in the terminal |
| `tests/` | tests with a pretend model: no key and no internet |

Every class has a tag. `git checkout class-1` shows the project exactly as it is at the end of Class 1, and `git checkout main` brings you back.

## Start the finished project

You need Python 3.11 or newer and a free Gemini key from [Google AI Studio](https://aistudio.google.com/apikey). Google may use the messages of the free tier, so never type real personal data.

```bash
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
read -rs GEMINI_API_KEY && export GEMINI_API_KEY
uvicorn app.main:app --port 8006 --reload
```

Paste the key after the second line and press Enter. It is not shown on the screen, and it is never written to a file.

In a second terminal, in the same folder:

```bash
source .venv/bin/activate && python chat.py
```

## Test it

```bash
python -m pytest
```
