import requests
import pywhatkit as py
import winsound
import pyttsx3
import pyautogui
import time

# -------------------------------
# Weather API Configuration
# -------------------------------
API_KEY = "fc07cce58f450474e884deb14b3a521b"
CITY = "Hyderabad"
url = f"https://api.openweathermap.org/data/2.5/forecast?q={CITY}&appid={API_KEY}&units=metric"

# -------------------------------
# Fetch Weather Data
# -------------------------------
response = requests.get(url)
data = response.json()
rain_probability = data["list"][0].get("pop", 0) * 100

# -------------------------------
# Rain Alert System
# -------------------------------
if rain_probability >= 0:
    # Beep alert
    winsound.Beep(1000, 2000)

    # WhatsApp alert
    phone_no = "+918341322486"
    message = "There is a chance of rain. Please protect your crops."
    py.sendwhatmsg_instantly(
        phone_no,
        message,
        wait_time=15,
        tab_close=False   # keep tab open so we can press Enter
    )

    # Wait a moment for WhatsApp Web to load
    time.sleep(10)

    # Press Enter to send automatically
    pyautogui.press("enter")

    print("Rain alert sent via WhatsApp!")

    # Text-to-Speech alert
    engine = pyttsx3.init()
    engine.setProperty('rate', 120)
    engine.setProperty('volume', 1.0)

    voices = engine.getProperty('voices')
    if len(voices) > 1:
        engine.setProperty('voice', voices[1].id)
    else:
        engine.setProperty('voice', voices[0].id)

    alert_message = """
    Rythu Garu!

    Varsham padutundi.

    Mee dhaanyaanni ventane jaagraththaga cover cheyyandi.

    Auto Grain Saver System activate ayindi.

    Dhaanyam automatic gaa cover cheyadam start ayindi.
    """

    engine.say(alert_message)
    engine.runAndWait()
    print("Rain Alert Voice Message Sent Successfully!")

else:
    print("No significant chance of rain.")
