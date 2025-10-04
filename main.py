import dearpygui.dearpygui as dpg
import keyboard, webbrowser, pyautogui
import threading, time

dpg.create_context()

## gen
discord_link = "https://discord.com/invite/6RNpMRB5df" # discord link.

## auto clicker
clicker_bind:str = "F6" # clicker start/stop key.
clicker_delay:float = 0.1 # clicker delay in seconds.
is_running = False # is clicker running check.
can_autoclick = True # check to be able or not to enable auto clicker.
mouse_click_option = ["left", "right", "middle"] # available keys.
mouse_click_key = mouse_click_option[0] # default clicker key.

def bind_key():
    global clicker_bind 
    global can_autoclick

    dpg.set_value("bind-key", "Listening...")
    can_autoclick=False
    dpg.configure_item("bind-key-btn", enabled=False)

    while True:
        key = keyboard.read_key()
        if key:
            if key != "esc":
                clicker_bind = key.capitalize()
            
            dpg.set_value("bind-key", f"KEY: {clicker_bind}")
            dpg.configure_item("bind-key-btn", enabled=True)

            keyboard.clear_all_hotkeys() ## Clear previous hotkey.
            keyboard.add_hotkey(clicker_bind, toggle_clicker, suppress=True)

            can_autoclick=True
            break

def clicker():
    while is_running:
        pyautogui.click(button=mouse_click_key)
        time.sleep(clicker_delay)

def update_delay():
    global clicker_delay
    clicker_delay = dpg.get_value("clicker-ms")

def update_key():
    global mouse_click_key
    mouse_click_key = dpg.get_value("mouse-btn-combo")

def toggle_clicker():
    global is_running
    if not can_autoclick:
        return

    if not is_running:
        dpg.set_value("bind-key", f"KEY: {clicker_bind}")
        dpg.set_value("bind-status", f"(RUNNING)")
        is_running=True
        threading.Thread(target=clicker, daemon=True).start()
    else:
        dpg.set_value("bind-key", f"KEY: {clicker_bind}")
        dpg.set_value("bind-status", f"(STOPPED)")
        is_running=False


with dpg.window(tag="Primary Window"):
    with dpg.menu_bar():
        with dpg.menu(label="File"):
            dpg.add_menu_item(label="Save")
            dpg.add_menu_item(label="Save As")

            with dpg.menu(label="Themes"):
                dpg.add_menu_item(label="Dark Theme", check=True)
                dpg.add_menu_item(label="Light Theme", check=True)

        dpg.add_menu_item(label="Discord", callback=lambda: webbrowser.open(discord_link))

    with dpg.collapsing_header(label="Auto Clicker", default_open=True):
        with dpg.group(horizontal=True):
            dpg.add_text("Delay in seconds")
            dpg.add_input_float(default_value=clicker_delay, tag="clicker-ms", width=150, callback=update_delay)

        dpg.add_combo(label="Mouse button", tag="mouse-btn-combo", items=mouse_click_option, default_value=mouse_click_key, width=150, callback=update_key)

        with dpg.group(horizontal=True):
            dpg.add_button(label="Bind Key", tag="bind-key-btn", callback=bind_key, width=150, height=25)
            with dpg.tooltip("bind-key-btn"):
                dpg.add_text("Press a key to assign a new keybind.\n\n[ESC] allow you to cancel the bindind request.")
            dpg.add_text(f"KEY: {clicker_bind}", tag="bind-key")
            dpg.add_text(f"(STOPPED)", tag="bind-status")
            

def main():
    #dpg.bind_theme("dark-theme")

    dpg.create_viewport(title='TooolS APP', width=600, height=500)
    dpg.setup_dearpygui()
    dpg.show_viewport()

    dpg.set_primary_window("Primary Window", True)

    dpg.start_dearpygui()
    dpg.destroy_context()

if __name__ == "__main__":
    keyboard.add_hotkey(clicker_bind, toggle_clicker)
    main()
