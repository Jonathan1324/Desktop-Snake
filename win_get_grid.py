import win32gui
import win32con

# Konstante
LVM_FIRST = 0x1000
LVM_GETITEMSPACING = LVM_FIRST + 0x33

def get_desktop_listview():
    progman = win32gui.FindWindow("Progman", None)
    shellview = win32gui.FindWindowEx(progman, 0, "SHELLDLL_DefView", None)
    listview = win32gui.FindWindowEx(shellview, 0, "SysListView32", None)
    return listview

def get_icon_grid_spacing():
    lv = get_desktop_listview()
    if not lv:
        return None
    
    spacing = win32gui.SendMessage(lv, LVM_GETITEMSPACING, 0, 0)
    spacing_x = spacing & 0xFFFF
    spacing_y = (spacing >> 16) & 0xFFFF
    return spacing_x, spacing_y

if __name__ == "__main__":
    grid = get_icon_grid_spacing()
    print("Desktop Icon Grid:", grid)