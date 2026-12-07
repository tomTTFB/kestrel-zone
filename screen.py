from world import *
from colours import *

# useful codes
ALT_ON = "\x1b[?1049h"
ALT_OFF = "\x1b[?1049l"
HIDE_CURSOR = "\x1b[?25l"
SHOW_CURSOR = "\x1b[?25h"
CLEAR = "\x1b[2J\x1b[H"
WRAP_OFF = "\x1b[?7l"
WRAP_ON = "\x1b[?7h"
SYNC_START = "\x1b[?2026h"
SYNC_END = "\x1b[?2026l"

MIN_WIDTH = 140
MIN_HEIGHT = 30

LEFT_WIDTH = 22
RIGHT_WIDTH = 28

# how many characters wide each map tile is
TILE_WIDTH = 2

# how far you can see
VISION_RADIUS = 24

def frame(width, height, player, game_map):
    if width < MIN_WIDTH or height < MIN_HEIGHT:
        return screen_too_small(width, height)

    out = [SYNC_START, CLEAR]

    middle = width - LEFT_WIDTH - RIGHT_WIDTH

    box(out, 1, 1, LEFT_WIDTH, height, "RAID")
    raid_pane(out, player)

    box(out, LEFT_WIDTH + 1, 1, middle, height, "PORT 22")

    half = height // 2
    box(out, LEFT_WIDTH + middle + 1, 1, RIGHT_WIDTH, half, "ACTIONS")
    box(out, LEFT_WIDTH + middle + 1, half + 1, RIGHT_WIDTH, height - half, "RADIO")

    inner_width, inner_height = game_area(width, height)

    view_width = inner_width // TILE_WIDTH
    view_height = inner_height

    player_x, player_y = player
    cam_x = player_x - view_width // 2
    cam_y = player_y - view_height // 2

    for screen_y in range(view_height):
        map_y = cam_y + screen_y
        line = ""

        for screen_x in range(view_width):
            map_x = cam_x + screen_x

            if 0 <= map_y < len(game_map) and 0 <= map_x < len(game_map[map_y]):
                character = game_map[map_y][map_x]
                text, fg, bg = TILESET.get(character, (character, None, None))

                diff_x = map_x - player_x
                diff_y = map_y - player_y
                in_range = diff_x * diff_x + diff_y * diff_y <= VISION_RADIUS * VISION_RADIUS
                lit = in_range and vision_check(game_map, map_x, map_y, player_x, player_y)

                line += tile_style(fg, bg, lit) + text * TILE_WIDTH + RESET
            else:
                line += " " * TILE_WIDTH

        out.append(move_cursor(2 + screen_y, LEFT_WIDTH + 2) + line)

    screen_x = (player_x - cam_x) * TILE_WIDTH
    screen_y = player_y - cam_y
    out.append(move_cursor(2 + screen_y, LEFT_WIDTH + 2 + screen_x) + bg_colour(*GROUND) + fg_colour(240, 220, 80) + "@" + " " * (TILE_WIDTH - 1) + RESET)

    out.append(SYNC_END)
    return "".join(out)

def move_cursor(row, column):
    return f"\x1b[{row};{column}H"

def box(out, column, row, width, height, title=""):
    out.append(move_cursor(row, column) + "┌" + "─" * (width - 2) + "┐")

    for i in range(row + 1, row + height - 1):
        out.append(move_cursor(i, column) + "│")
        out.append(move_cursor(i, column + width - 1) + "│")

    out.append(move_cursor(row + height - 1, column) + "└" + "─" * (width - 2) + "┘")

    if title:
        out.append(move_cursor(row, column + 2) + f" {title} ")

def screen_too_small(width, height):
    out = [CLEAR]

    out.append(move_cursor(height // 2, 2) + "Terminal too small")
    out.append(move_cursor(height // 2 + 1, 2) + f"Need {MIN_WIDTH}x{MIN_HEIGHT}, you have {width}x{height}")

    return "".join(out)

def game_area(width, height):
    inner_width = width - LEFT_WIDTH - RIGHT_WIDTH - 2
    inner_height = height - 2
    return inner_width, inner_height

# Pane Functions
def raid_pane(out, player):
    player_x, player_y = player

    pos_line = f"POS   {player_x}, {player_y}"
    lines = [
        "OPERATOR",
        "Talon Group",
        "",
        pos_line,
        "HP   100"
    ]

    for i, text in enumerate(lines):
        out.append(move_cursor(3 + i, 3) + text)