# tg-alert

A minimal Python utility that posts a message to a Telegram chat via a bot.

## Features
- One‑liner command to send a message
- Reads the message from command‑line arguments or stdin
- Configuration via environment variables (`TELEGRAM_BOT_TOKEN` & `TELEGRAM_CHAT_ID`)
- Zero external dependencies (uses only the Python standard library)

## Usage
```bash
# Set the required environment variables (once per session)
export TELEGRAM_BOT_TOKEN=123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11
export TELEGRAM_CHAT_ID=987654321

# Send a message directly
python3 notifier.py "Build completed successfully!"

# Pipe output from another command
git log -1 --pretty=%B | python3 notifier.py
```

## Why?
When you need an instant, lightweight way to push a notification (e.g., CI/CD finishes, script alerts) to Telegram without pulling in heavy libraries or setting up a full‑blown bot framework.

## License
MIT – see the `LICENSE` file in the repository.
