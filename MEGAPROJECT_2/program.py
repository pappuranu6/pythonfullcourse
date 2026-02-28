import pyautogui
import time
import pyperclip

# Step 1: Click on the icon at coordinates (1639, 1412)
pyautogui.click(973, 1167)
time.sleep(1)  # Wait for 1 second to ensure the click is registered

# Step 2: Drag the mouse from (1003, 237) to (2187, 1258) to select the text
pyautogui.moveTo(1003, 237)
pyautogui.dragTo(1495, 412, duration=1.0, button='left')  # Drag for 1 second

# Step 3: Copy the selected text to the clipboard
pyautogui.hotkey('ctrl', 'c')
time.sleep(1)  # Wait for 1 second to ensure the copy command is completed

# Step 4: Retrieve the text from the clipboard and store it in a variable
text = pyperclip.paste()

# Print the copied text to verify
print(text)