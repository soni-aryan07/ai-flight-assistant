# AI Flight Assistant

Ask for a flight in plain language and get the cheapest one-way price as text and speech, together with a generated picture of the destination.

> "How much is a flight from Berlin to Tokyo on 15 March?"
>
> "The cheapest one-way flight from Berlin to Tokyo on 15 March 2027 costs €664."

![The assistant answering in English and German, with an image of New York](assets/screenshot.png)

[Watch the demo video](https://youtu.be/V8ZapLwfIPk)

## How it works

```mermaid
flowchart TD
    U[User question] --> G[Gradio interface]
    G --> C[Claude]
    C -->|asks for get_flight_price| T[Python tool handler]
    T --> S[SerpApi: Google Flights]
    S -->|flight options| T
    T -->|cheapest price as JSON| C
    C -->|final answer| O[Chat text]
    C -->|final answer| V[OpenAI text-to-speech]
    T -->|city, only if a price was found| I[OpenAI image or cached image]
    O --> G
    V --> G
    I --> G
```

Claude never runs the search itself. It asks for the tool with airport codes and a date, the Python code runs it, and Claude writes the answer from the result.

| File | Job |
|---|---|
| `app.py` | Gradio interface |
| `assistant.py` | Conversation with Claude and the tool loop |
| `tools.py` | Tool description and tool handler |
| `flights.py` | Flight search with SerpApi |
| `media.py` | Speech, images and the image cache |
| `config.py` | API clients and model name |
| `evaluate.py` | Tests with a mocked flight search |
| `evaluate_live.py` | End-to-end tests with real prices |

## Design decisions

- **Structured tool results.** The tool returns `found`, `price` and `currency` instead of a sentence, so the code can check whether a price exists before paying for an image.
- **One image per destination.** Images are cached in memory while the app is running.
- **Failures stay separate.** If speech or image generation fails, the user still gets the answer. If the flight search fails, the assistant says so and does not claim that there are no flights.
- **Claude remembers its lookups.** Tool calls and results are kept in a separate memory for each user, next to the visible chat.
- **No false bookings.** The assistant is told that it can only look up prices.

## Evaluation

| Test | What it checks | Result (29 December 2026) |
|---|---|---|
| `evaluate.py` | 9 questions with fixed prices: typos, "NYC", German, missing information, unknown routes | 9 of 9 |
| `evaluate_live.py` | 3 questions compared with a separate search on real prices | 3 of 3 |

The first run of the 9 questions scored 7 of 9. One failure was a real problem: Claude passed "NYC" to the tool, which only knew "New York". A clearer tool description fixed it. The other was a test that was too strict and did not accept the German number format "1.000".

**A bug the tests missed:** in longer chats, the assistant could deny its own correct price. Only the text of each reply was saved, not the tool call behind it, so Claude saw a price without a lookup. The app now keeps tool calls and results in memory. The tests only use single messages, so they did not catch this.

**Limits of these results:** this is a small set of single-message questions, and answers can vary between runs. `evaluate.py` does not check the date that Claude searches for.

## Setup

You need [uv](https://docs.astral.sh/uv/) and API keys for Anthropic, OpenAI and SerpApi.

1. Clone the repository and open the folder.
2. Copy `.env.example` to `.env` and fill in the values.
3. Start the app:

```bash
uv run python app.py
```

Run the tests:

```bash
uv run python evaluate.py        # no SerpApi searches
uv run python evaluate_live.py   # uses SerpApi searches
```

Both tests call Claude, so they use a small amount of API credit.

## Limitations

- Prices come from Google Flights through SerpApi, which is an unofficial source. They can change at any time.
- One-way flights only, with prices in euros.
- The image cache is emptied when the app restarts.

## What came from a course and what I added

The starting point was the airline assistant from Ed Donner's LLM Engineering course. The basic chat, tool calling, SQLite price table, image generation, speech output and Gradio interface came from there.

I then added:

- the departure city, so that prices depend on the whole route (the course version only used the destination)
- the split into modules
- real flight prices through SerpApi, with airport codes and dates, in place of the SQLite table
- structured tool results, the image cache and error handling
- a chat memory that keeps tool calls between messages
- both evaluations