import asyncio
import os
from dotenv import load_dotenv
from playwright.async_api import async_playwright
import winsound
from twilio.rest import Client

# Load environment variables
load_dotenv()

account_sid = os.getenv("TWILIO_SID")
auth_token = os.getenv("TWILIO_AUTH")
from_number = os.getenv("TWILIO_FROM")
to_number = os.getenv("TWILIO_TO")
alarm_file = os.getenv("ALARM_FILE")
trigger_text = os.getenv("TRIGGER_TEXT")

client = Client(account_sid, auth_token)

def play_alarm():
    print("Playing alarm and sending WhatsApp...")
    while True:
        winsound.PlaySound(alarm_file, winsound.SND_FILENAME)
        client.messages.create(
            body="🚨 Registration is OPEN! Hurry up!",
            from_=from_number,
            to=to_number
        )

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[0]

        while True:
            content = await page.content()
            if trigger_text.lower() in content.lower():
                print("Registration is OPEN!")
                play_alarm()
                break
            print("Not yet... refreshing.")
            await page.reload()
            await asyncio.sleep(10)

asyncio.run(main())
