# Saved answers of Class 2

Real answers of `gemini-3.5-flash-lite` from 29 December 2026. Your answers can be different.

**The solution of the mystery is in Part 6. Do not read it before the class gets there.**

## Part 3: the word and the price, without a form

Sent: `Find the search word and the highest price in this message: gaming phone under three hundred`

```text
Based on the message provided:

* **Search word:** gaming phone
* **Highest price:** 300 (three hundred)
```

## Part 4: the form

| Message | The filled form |
|---|---|
| gaming phone under three hundred | `{"query": "phone", "max_price": 300}`, 127 tokens in, 24 out |
| Show me a phone up to $200, by hand with `httpx` | `{"query": "phone", "max_price": 200}` |

## Part 5: the products for phone and 300

Selfie Stick Monopod $12.99, Selfie Lamp with iPhone $14.99, Apple iPhone Charger $19.99, iPhone 12 Silicone Case with MagSafe Plum $29.99, Beats Flex Wireless Earphones $49.99

## Part 6: "Answer only with JSON", three times the same message

```json
{"product": "phone", "highest_price": 200}
{"product": "phone", "highest_price": 200}
{"product": "phone", "highest price": 200}
```

## Part 7: must or may

| Message | The form | The answer |
|---|---|---|
| Show me a phone | the price is a must | `max_price` was 1000, 10000 and 100000 in three runs. Once the model first wrote 0, our check refused it, and the second try was 10000 |
| Something nice for my mother | the word is a must | `{"query": "gift"}`, and our catalog finds nothing |
| Something nice for my mother | the word may be missing | `{}`, so we ask her |
| Hi, how are you? | the word may be missing | `{}`, so we ask her |

## Part 8 and 9: the eight wishes

We ran some of them twice, and the model did not always do the same. Then both answers are here.

| Message | Two boxes | With the category | With the category and the new instruction |
|---|---|---|---|
| Show me a phone up to 200 | `phone`, 200 | no word, 200, `smartphones` (both times) | `phone`, 200, `smartphones` |
| Show me a phone | `phone` | no word, `smartphones`, or `phone`, `smartphones` | `phone`, `smartphones` |
| Earphones, not more than 49.99 | `earphones`, and 49 in a box for whole numbers, 49.99 with `float` | with whole numbers once 4999 | `earphones`, 49.99, `mobile-accessories` |
| Something nice for my mother | empty | empty | empty |
| I need a 6 inch phone, up to 300 | `phone`, 300 | `6inch`, 300, `smartphones` (both times) | `phone`, 300, `smartphones`, and once `6inchphone` |
| Mujhe 300 dollar tak ka phone chahiye | `phone`, 300 | `phone`, 300, `smartphones` | `phone`, 300, `smartphones` |
| A phone between 100 and 300 | `phone`, 300 | no word, 300, `smartphones` (both times) | `phone`, 300, `smartphones` |
| A Samsung phone | `Samsung` | `Samsung`, `smartphones` | `Samsung`, `smartphones` |

**The scores, forms and lists of 8:** two boxes 4 and 1, with `float` 5 and 2, with the category 4 and 4 or 5 and 5, with the new instruction 6 and 7 (twice).

Before the new instruction we tried nearly the same sentence in the hint of the word box. It repaired none of the broken wishes.

## Part 10: the first wish with the finished code

`gaming phone under three hundred`, sent twice:

| The form | The products |
|---|---|
| `phone`, 300, `smartphones` | Realme C35, iPhone 5s, Oppo A57, Vivo S1, iPhone 6 |
| `gaming`, 300, `smartphones` | nothing found |
