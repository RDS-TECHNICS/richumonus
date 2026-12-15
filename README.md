# BlogStream Photo-to-Telegram

This version displays a clear notice explaining that photos are sent to the site owner's Telegram account. The visitor must agree before the browser permission prompt. It shows a live preview and visible active status. Photos are taken from the available front and rear cameras sequentially, not simultaneously, and sent individually to Telegram. Capture stops when the page is hidden or closed.

Modern browsers require a user gesture before showing the camera permission prompt, so the consent/continue button is necessary. Some phones/browsers cannot switch cameras reliably; in that case only the front photo may be sent.

## Windows PowerShell setup
```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```
Edit `.env` with your Telegram bot token and chat ID. Open your bot in Telegram and press Start. Keep the bot token secret.

Start:
```powershell
.\.venv\Scripts\python.exe app.py
```
Open `http://127.0.0.1:5000`.

For hosting, use HTTPS and set `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` as private environment variables. Photos are stored in a temporary server file only while Telegram delivery is attempted, then deleted. Failed sends are not queued for retry.
