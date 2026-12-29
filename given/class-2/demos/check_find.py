# given, Class 2: eight wishes with the answers we agreed on. Start the service first, then: python demos/check_find.py
import httpx

FIND = "http://localhost:8006/api/v1/assistant/find"
QUESTION = "What kind of product are you looking for?"


def phone(item, low=0, high=10_000):
    return item["category"] == "smartphones" and low <= float(item["price"]) <= high


def asks_for_phone(form, price):
    return form["query"].lower() in ("phone", "smartphone") and form["max_price"] == price


WISHES = [  # her message | does the form hold everything she said? | is this product right for her?
    ("Show me a phone up to 200", lambda form: asks_for_phone(form, 200), lambda item: phone(item, high=200)),
    ("Show me a phone", lambda form: asks_for_phone(form, None), phone),
    ("Earphones, not more than 49.99", lambda form: "earphone" in form["query"].lower() and form["max_price"] == 49.99,
     lambda item: "Earphones" in item["title"] and float(item["price"]) <= 49.99),
    ("Something nice for my mother", None, None),  # the right answer is our question
    ("I need a 6 inch phone, up to 300", lambda form: False, lambda item: False),  # no box for 6 inch, and nobody checks it
    ("Mujhe 300 dollar tak ka phone chahiye", lambda form: asks_for_phone(form, 300), lambda item: phone(item, high=300)),
    ("A phone between 100 and 300", lambda form: False, lambda item: phone(item, 100, 300)),  # no box for "at least 100"
    ("A Samsung phone", lambda form: form["query"].lower() == "samsung" and form.get("category") == "smartphones",
     lambda item: phone(item) and "Samsung" in item["title"]),
]

forms = lists = 0
for message, right_form, right_product in WISHES:
    answer = httpx.post(FIND, json={"message": message}, timeout=30)
    body = answer.json()
    if answer.status_code == 200:
        items = body["products"]
        form_ok = bool(right_form and right_form(body["criteria"]))
        list_ok = bool(right_product and items and all(right_product(item) for item in items))
        print(f"\n{message}\n   {body['criteria']}\n   " + (", ".join(f"{item['title']} ${item['price']}" for item in items) or "nothing found"))
    else:
        form_ok = list_ok = right_form is None and body["detail"] == QUESTION
        print(f"\n{message}\n   {answer.status_code} {body['detail']}")
    print(f"   form {'ok' if form_ok else 'MISS'}, list {'ok' if list_ok else 'MISS'}")
    forms, lists = forms + form_ok, lists + list_ok
print(f"\nThe form held everything she said: {forms} of 8. The whole list was right: {lists} of 8.")
