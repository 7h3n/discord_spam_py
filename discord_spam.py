import time
import urllib.parse

import requests

# ===================== SETTINGS =====================
USER_TOKEN = ""
CHANNEL_ID = "1571844158602084352"

START = 1          # default start number when you just press Enter
END = 1_000_000    # last number to send

DELAY = 5.0        # minimum pause between two messages (seconds)
REACT_DELAY = 1.5  # pause between sending a message and reacting to it (seconds)

# Reactions alternate between these emojis.
# Custom emojis must be written as "emoji_name:emoji_id".
EMOJIS = [
    "❤️",                              # :heart:
    "heh_anime:1509167675589529600",  # :heh_anime:
]
# ====================================================

url = f"https://discord.com/api/v9/channels/{CHANNEL_ID}/messages"
headers = {
    "Authorization": USER_TOKEN,
    "Content-Type": "application/json",
}
session = requests.Session()


def wait_for_bucket(r):
    """Read the rate limit headers. If no requests are left in the current
    bucket, wait until it resets so the next request doesn't get a 429."""
    remaining = r.headers.get("X-RateLimit-Remaining")
    reset_after = r.headers.get("X-RateLimit-Reset-After")
    if remaining is not None and reset_after is not None and int(remaining) == 0:
        time.sleep(float(reset_after) + 0.3)


def request_with_retry(method, req_url, **kwargs):
    """Send a request, waiting and retrying on 429 or network errors.
    Returns the final response."""
    while True:
        try:
            r = session.request(method, req_url, headers=headers, timeout=10, **kwargs)
        except requests.RequestException as e:
            print("Network error:", e)
            time.sleep(3)
            continue
        if r.status_code == 429:
            wait = r.json().get("retry_after", 1)
            print(f"Rate limited, waiting {wait} seconds (consider raising DELAY)")
            time.sleep(wait + 1)
            continue
        wait_for_bucket(r)
        return r


def react(message_id, emoji):
    e = urllib.parse.quote(emoji)
    r = request_with_retry("PUT", f"{url}/{message_id}/reactions/{e}/@me")
    if r.status_code != 204:
        print("Reaction error:", r.status_code, r.text)
        return False
    return True


def ask_start():
    """Ask for the start number in the terminal. Pressing Enter uses START."""
    while True:
        s = input(f"Start from which number? (Enter = {START}): ").strip()
        if s == "":
            return START
        if s.isdigit() and 1 <= int(s) <= END:
            return int(s)
        print(f"Please enter a whole number from 1 to {END}.")


def main():
    start = ask_start()
    n = start
    reacted = 0
    while n <= END:
        r = request_with_retry("POST", url, json={"content": str(n)})

        if r.status_code == 200:
            emoji = EMOJIS[(n - start) % len(EMOJIS)]
            time.sleep(REACT_DELAY)
            if react(r.json()["id"], emoji):
                reacted += 1
            print(f"Sent {n}, reacted to {reacted} messages")
            n += 1
            time.sleep(DELAY)
        elif r.status_code == 401:
            print("Invalid or expired token.")
            break
        elif r.status_code == 403:
            print("You don't have permission to send messages in this channel.")
            break
        else:
            print("Error:", r.status_code, r.text)
            time.sleep(2)
    else:
        print(f"Done! Sent up to {END}.")


if __name__ == "__main__":
    main()
