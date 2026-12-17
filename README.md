# Discord Counting Script

A small Python script that counts upward in a Discord channel. It sends `1`, `2`, `3`, … one message at a time, and after each message it adds a reaction, switching between the emojis you list.

> [!CAUTION]
> **Never share your token.** Anyone who has it can fully control your account. Do not commit it to Git.

## Features

- Counts from a chosen start number up to `END`
- Adds a reaction to every message, rotating through a list of emojis (custom server emojis work too)

## Installation

1. Install Python:

   ```powershell
   winget install 9NQ7512CXL7T
   ```

2. Close and reopen the terminal, then install `requests`:

   ```powershell
   python -m pip install requests
   ```

3. Download the script:

   ```powershell
   curl.exe -O https://raw.githubusercontent.com/7h3n/discord_spam_py/main/discord_spam.py
   ```

   Or open `discord_spam.py` on GitHub and click **Download raw file**.

## Setup

Open `discord_spam.py` and edit the `SETTINGS` block at the top:

| Setting | What it does |
|---|---|
| `USER_TOKEN` | Your Discord account token |
| `CHANNEL_ID` | ID of the channel to count in |
| `START` | Number used when you just press Enter at the prompt |
| `END` | Last number to send |
| `DELAY` | Minimum wait between two messages, in seconds |
| `REACT_DELAY` | Wait between sending a message and reacting to it, in seconds |
| `EMOJIS` | Emojis to rotate through. Use a Unicode emoji such as `"❤️"`, or a custom one as `"name:id"` |

### Turn on Developer Mode

Go to **Settings → Developer Mode** and toggle it on.

### Get the channel ID

Right-click the channel → **Copy Channel ID**.

### Get a custom emoji ID

1. Send the emoji in any channel.
2. Right-click the message → **Message Details**.
3. Click **Copy Emoji ID**.

Then write it in `EMOJIS` as `"emoji_name:emoji_id"`, for example `"heh_anime:1509167675589529600"`.

### Get your token

1. Open [discord.com/app](https://discord.com/app) in a browser and log in.
2. Press `F12` to open Developer Tools and go to the **Network** tab.
3. Type `api` in the filter box, then click any channel so new requests show up.
4. Click one of the requests (for example `messages`), open **Headers**, and scroll to **Request Headers**.
5. Copy the value of `authorization`. That is your token.

Your token changes when you change your password, so you will need to get it again after that.

## Usage

Run the script from the folder where you downloaded it:

```powershell
python discord_spam.py
```

The script asks where to start:

```
Start from which number? (Enter = 1):
```

Press Enter to use `START`, or type a number to start from it.

To stop the script, close the terminal window.
