# NU Registration Detector

A Python-based automation tool that monitors the NU student portal registration page in real-time and alerts the user with:

- **Loud alarm sound** on desktop
- **WhatsApp message** notification via Twilio

## Features

- Monitors the page for specific trigger text (e.g., "Course Registration")
- Plays a `.wav` alarm sound repeatedly until stopped
- Sends WhatsApp alerts directly to your phone
- Uses your existing logged-in browser session to bypass login
- Fully configurable via `.env` file (no hardcoded credentials)

## Requirements

- Python 3.8+
- Google Chrome (with remote debugging enabled)
- Twilio account (for WhatsApp alerts)
- Playwright
- dotenv
- winsound (built-in on Windows)

## Installation

1. **Clone this repository**

   ```bash
   git clone https://github.com/yourusername/nu-registration-watcher.git
   cd nu-registration-watcher
   ```

2. **Create and activate virtual environment**

   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Enable Chrome Remote Debugging**
   Run this command in CMD before starting the script:

   ```bash
   chrome.exe --remote-debugging-port=9222 --user-data-dir="C:/ChromeProfile"
   ```

5. **Create `.env` file**
   Create a `.env` in the project root:

   ```
   TWILIO_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxx
   TWILIO_AUTH=your_auth_token
   TWILIO_FROM=whatsapp:+14155238886
   TWILIO_TO=whatsapp:+923431786992
   ALARM_FILE=D:\regis_crash\alarm.wav
   TRIGGER_TEXT=Course
   ```

6. **Run the script**

   ```bash
   python watcher.py
   ```

## How It Works

- Connects to your already logged-in Chrome session via Playwright
- Checks the page content every 10 seconds
- If the `TRIGGER_TEXT` is found:

  - Plays the alarm sound in a loop
  - Sends a WhatsApp alert

## Security

- All sensitive data is stored in `.env` (not committed to GitHub)
- `.gitignore` prevents `.env` and `venv` from being uploaded

## License

MIT License
