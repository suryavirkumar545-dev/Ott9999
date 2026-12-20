# SK ANIME IS ON TOP — Telegram Bot

## Files
- `bot.py` — Telegram bot source code
- `requirements.txt` — Python dependencies
- `.env.example` — environment variable example

## Run locally
1. Install Python 3.11 or newer.
2. Install dependencies:
   `pip install -r requirements.txt`
3. Create a Telegram bot using `@BotFather` and copy its token.
4. Set the environment variable `BOT_TOKEN` to that token.
5. Run:
   `python bot.py`

Never share your bot token publicly or upload it to GitHub.

## Deploy
For Railway or Render, upload these files and add an environment variable:
- Key: `BOT_TOKEN`
- Value: your token from `@BotFather`

The service runs with Telegram long polling. Use a worker/background service if your host offers that option.
