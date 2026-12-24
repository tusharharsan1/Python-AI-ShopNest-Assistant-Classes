# Saved answers of Class 1

Real answers of `gemini-3.5-flash-lite` from 24 December 2026. No key yet, or too many calls (`429`)? Read along here, and run your own calls later. Your answers will have other words.

## Part 1: the failed search

`GET /api/v1/products/search?query=I need a phone for photos, not more than 300` on our catalog:

```json
{"items":[],"page":0,"size":20,"total":0,"total_pages":0}
```

## Part 4: one call by hand

Sent:

```json
{"contents": [{"role": "user", "parts": [{"text": "I need a phone for photos, not more than 300. Suggest one, in two sentences."}]}]}
```

- **First time, 23 tokens in, 53 out:** The Google Pixel 7a is easily the best camera phone under $300, offering flagship-level photo quality and advanced editing features. Its exceptional low-light performance and true-to-life color processing easily outperform any other device in this price range.
- **Second time, 23 in, 61 out:** The **Google Pixel 7a** is easily your best choice, offering near-flagship photography and exceptional image processing well under your budget. With its stellar main sensor and Google's renowned software magic, it consistently beats out every other phone in the sub-$300 category for photo quality.

## Part 5: something cheaper

Request A, 7 tokens in:

```json
{"contents": [{"role": "user", "parts": [{"text": "Can you find something cheaper?"}]}]}
```

> I can definitely help with that, but I need a little more context! What item, service, or category are you looking for?

Request B, 84 tokens in. The second message is the full first answer from Part 4:

```json
{"contents": [
  {"role": "user", "parts": [{"text": "I need a phone for photos, not more than 300. Suggest one, in two sentences."}]},
  {"role": "model", "parts": [{"text": "The Google Pixel 7a is easily the best camera phone under $300, offering flagship-level photo quality and advanced editing features. Its exceptional low-light performance and true-to-life color processing easily outperform any other device in this price range."}]},
  {"role": "user", "parts": [{"text": "Can you find something cheaper?"}]}
]}
```

> The Google Pixel 6a can often be found for around $200 and still delivers nearly the same stellar photo quality as its successor. It offers incredible dynamic range and sharp details that completely destroy the competition at that price point.

## Part 6: the same questions with Pydantic AI

`demos/same_call.py` sends the same two questions. The first one has 23 tokens in again, because the same `contents` go to Google.

- **First question, 23 tokens in, 55 out:** The **Google Pixel 7a** is the best choice for your budget, offering industry-leading camera software and image processing that easily beats the competition. You can frequently find it on sale or renewed for under $300, making it an unbeatable value for photography.
- **Something cheaper:** The **Google Pixel 6a** can easily be found renewed or on sale for around $200, yet it shares much of the same stellar camera processing as its newer siblings. It delivers exceptional photo quality, natural colors, and impressive low-light performance that punches way above its low price tag.

## Part 6 and 7: our own /chat

| Message | Without rules | With the two rules |
|---|---|---|
| I need a phone for photos, not more than 300 | a long essay about used phones from other shops, 776 tokens | Check out the ShopNest Vision X at $289—it features a 48MP camera that takes fantastic photos within your budget! Let me know if you'd like to add it to your cart. (90 tokens) |
| Write a poem about the sea | a poem with five verses, 182 tokens | I'm here to help you shop at ShopNest, so I can't write a poem about the sea. Let me know if you need help finding beach gear or ocean-themed decor! (78 tokens) |

## Part 8: the price

| Message | Answer |
|---|---|
| What does the Realme C35 cost? | The Realme C35 is priced at $169.99 at ShopNest. Would you like to add it to your cart? |
| the same question again | At ShopNest, the Realme C35 is priced at $149.99. Let me know if you would like to add it to your cart! |
| the same question with the record of our catalog | The Realme C35 is priced at $149.99 and we currently have 48 in stock at ShopNest. (We asked three times, and the price was right each time) |

`GET /api/v1/products/search?query=Realme C35` on our catalog, the start of the answer. The prices of our catalog are in dollars:

```json
{"items":[{"id":"...","title":"Realme C35","price":"149.99", ...
```

## Part 9: the budget rule

| Message | Answer |
|---|---|
| Suggest a phone for me | I'd love to help you find a new phone at ShopNest! Could you please let me know what your budget is? |
| Suggest a phone for me, not more than 300 | I'd be happy to help you find a great phone at ShopNest within your $300 budget! We currently offer the **Nova Spark 5G** for $279, which features a great camera and all-day battery life. Would you like to add it to your cart, or see a few other options in this price range? |

`GET /api/v1/products/search?query=Nova Spark` on our catalog:

```json
{"items":[],"page":0,"size":20,"total":0,"total_pages":0}
```
