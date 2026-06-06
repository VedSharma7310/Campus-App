import pyautogui
import pyperclip
import time
from google import genai

# Give yourself 3 seconds to switch to the target window
time.sleep(3)

# Step 1: Click the icon
pyautogui.click(1837, 1776)

def islast(log,sender_name="Mahi"):
    pass

time.sleep(0.5)
while True :
    # Step 2: Drag from start point to end point to select text
    pyautogui.leftClick(1073,349)
    pyautogui.moveTo(1073,349)

    pyautogui.dragTo(2779,1531, duration=1, button='left')

    time.sleep(0.2)

    # Step 3: Copy selected text
    pyautogui.hotkey('ctrl', 'c')

    time.sleep(0.5)

    # Step 4: Read clipboard into a variable
    copied_text = pyperclip.paste()

    # print("Copied text:")
    # print(copied_text)

    client = genai.Client(api_key="Enter the API key")

    chat_text = copied_text

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=chat_text,
        config={
            "system_instruction":
            "You are Ved. Generate a WhatsApp reply exactly as Ved would send. Ved knows hindi as well as english."
        }
    )

    response = response.text
    print(response)
    pyperclip.copy(response)

    # Step 5: Click on message input box
    pyautogui.click(1400, 1611)

    time.sleep(0.2)

    # Step 6: Paste response
    pyautogui.hotkey('ctrl', 'v')

    time.sleep(0.2)

    # Step 7: Press Enter to send
    pyautogui.press('enter')