import pygetwindow

def close_current_window():
    active_window = pygetwindow.getActiveWindow()
    if active_window:
        active_window.minimize()
