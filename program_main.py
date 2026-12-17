import pyray as pr
import sys
import subprocess
import json

def draw_button(
    rect: pr.Rectangle,
    text: str,
    base_color: pr.Color,
    hover_color: pr.Color,
    text_color: pr.Color,
    font_size: int = 20
) -> bool:
    mouse_pos = pr.get_mouse_position()
    is_hovered = pr.check_collision_point_rec(mouse_pos, rect)
    is_clicked = is_hovered and pr.is_mouse_button_pressed(pr.MOUSE_BUTTON_LEFT)

    current_color = hover_color if is_hovered else base_color

    pr.draw_rectangle_rec(rect, current_color)

    text_width = pr.measure_text(text, font_size)
    text_x = int(rect.x + (rect.width - text_width) / 2)
    text_y = int(rect.y + (rect.height - font_size) / 2)
    pr.draw_text(text, text_x, text_y, font_size, text_color)

    return is_clicked






pr.init_window(800,450, "WTAMU ICS Program")
pr.set_target_fps(60)

#screen variables
current_monitor = pr.get_current_monitor()
refresh_rate = pr.get_monitor_refresh_rate(current_monitor)
screen_width = pr.get_monitor_width(current_monitor)
screen_height = pr.get_monitor_height(current_monitor)
should_close = False

#colors
low_opacity_black = pr.fade(pr.BLACK, 0.3)
low_opacity_white = pr.fade(pr.WHITE, 0.3)
low_opacity_red = pr.fade(pr.RED, .3)

light_mode_background = pr.RAYWHITE
light_mode_button = pr.BLACK

black_mode_background = pr.BLACK
black_mode_button = pr.WHITE 

dark_mode_button_color = light_mode_background 
background = light_mode_background
header_color = low_opacity_black

#updating screen to fullscreen 
pr.set_target_fps(refresh_rate)
if pr.is_window_fullscreen() == False:
    pr.toggle_fullscreen()

#buttons declaration 
dark_mode = pr.Rectangle(screen_width / 100, screen_height / 120, screen_width / 120, screen_height / 80)
recon_button = pr.Rectangle(screen_width / 90, screen_height / 10, screen_width / 6, screen_height / 40)
false_button = pr.Rectangle(recon_button.x, recon_button.y + 50, recon_button.width, recon_button.height)
client_button = pr.Rectangle(false_button.x, false_button.y + 50, false_button.width, false_button.height)
exit_button = pr.Rectangle(client_button.x, client_button.y + 50, false_button.width, false_button.height)

#title calculations
title_text = "WTAMU ICS PROGRAM"
title_x = int(dark_mode.x + dark_mode.width + 20)
title_width = pr.measure_text(title_text, 40)

divider_x = title_x + title_width + 15  
remaining_width = screen_width - divider_x - 20 
star_width = pr.measure_text("*", 40)
star_count = max(0, remaining_width // star_width)
divider_str = "*" * star_count

header_rect = pr.Rectangle(0,0,screen_width, screen_height/12)
dark_mode_bool = False







#updating the variables above from the json file
try:
    with open("data.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    
    dark_mode_bool = data.get("dark_mode", dark_mode_bool)

except (FileNotFoundError, json.JSONDecodeError):
    pass




while not pr.window_should_close() and not should_close:
    # -- Update Logic -- 
    change_color_is_hovered  = pr.check_collision_point_rec(pr.get_mouse_position(), dark_mode)
    if change_color_is_hovered and pr.is_mouse_button_pressed(pr.MOUSE_BUTTON_LEFT):
        dark_mode_bool = not dark_mode_bool
        
    if dark_mode_bool == True:
        dark_mode_button_color = black_mode_button
        background = black_mode_background
        header_color = low_opacity_red
    else:
        dark_mode_button_color = light_mode_button
        background = light_mode_background
        header_color = low_opacity_black

    # -- begin drawing -- 
    pr.begin_drawing()
    pr.clear_background(background)
    pr.draw_rectangle_rec(header_rect, header_color)
    pr.draw_rectangle_rec(dark_mode , dark_mode_button_color)
    pr.draw_text(title_text, title_x, int(dark_mode.y), 40, pr.MAROON)
    pr.draw_text(divider_str, divider_x, int(dark_mode.y), 40, pr.MAROON)
    if draw_button(recon_button, "Recon", pr.MAROON, pr.RED, pr.WHITE, 20):
        subprocess.Popen([sys.executable, "recon_viz.py"])
    if draw_button(false_button, "False Data Injection", pr.MAROON, pr.RED, pr.WHITE, 15):
        subprocess.Popen([sys.executable, "recon_viz.py"])
    if draw_button(client_button, "Clients", pr.MAROON, pr.RED, pr.WHITE, 20):
        subprocess.Popen([sys.executable, "recon_viz.py"])
    if draw_button(exit_button, "Close", pr.MAROON, pr.RED, pr.WHITE, 20):
            should_close = True;
    
    
    
    
    pr.end_drawing()
    # -- end drawing -- 
pr.close_window()

data = {
    "dark_mode": dark_mode_bool
}
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4)