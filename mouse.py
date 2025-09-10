import pyautogui

def move_icon(old_x: int, old_y: int, new_x: int, new_y: int):
    pyautogui.moveTo(old_x, old_y)
    pyautogui.mouseDown()
    pyautogui.moveTo(new_x, new_y)
    pyautogui.mouseUp()
