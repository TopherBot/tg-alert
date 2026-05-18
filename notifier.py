#!/usr/bin/env python3
"""tg-alert – send a quick message to a Telegram chat.

Usage:
    python3 notifier.py "Your message"
    echo "Message from stdin" | python3 notifier.py

Environment variables:
    TELEGRAM_BOT_TOKEN – Bot token provided by @BotFather.
    TELEGRAM_CHAT_ID   – Numeric ID of the target chat (user, group, channel).
"""
import os
import sys
import json
import urllib.request

def _get_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        sys.stderr.write(f"Error: environment variable {name} is not set\n")
        sys.exit(1)
    return value

def _read_message() -> str:
    if len(sys.argv) > 1:
        # Join all arguments to allow spaces without quoting each word
        return " ".join(sys.argv[1:])
    # Fallback to stdin if no args supplied
    return sys.stdin.read().strip()

def _send_telegram(token: str, chat_id: str, text: str) -> None:
    payload = json.dumps({"chat_id": chat_id, "text": text}).encode("utf-8")
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as resp:
            resp_data = resp.read().decode()
            # Telegram returns JSON; we ignore it unless there's an error
            result = json.loads(resp_data)
            if not result.get("ok"):
                sys.stderr.write(f"Telegram API error: {result}\n")
                sys.exit(1)
    except urllib.error.HTTPError as e:
        sys.stderr.write(f"HTTP error {e.code}: {e.reason}\n")
        sys.exit(1)
    except urllib.error.URLError as e:
        sys.stderr.write(f"Network error: {e.reason}\n")
        sys.exit(1)

def main() -> None:
    token = _get_env("TELEGRAM_BOT_TOKEN")
    chat_id = _get_env("TELEGRAM_CHAT_ID")
    message = _read_message()
    if not message:
        sys.stderr.write("Error: no message provided (empty input)\n")
        sys.exit(1)
    _send_telegram(token, chat_id, message)
    print("✅ Message sent")

if __name__ == "__main__":
    main()
