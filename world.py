# # = Wall, C = Container, ~ is water
COLLIDABLE = "#C~"

# ground colour
GROUND = (45, 47, 50)

# character, text colour, background colour ▣
TILESET = {
    "#": ("█", (110, 110, 110), None),
    ".": (" ", None, GROUND),
    "C": ("█", (150, 80, 40), GROUND),
    "~": ("~", (70, 130, 200), (20, 40, 70)),
}

CHARS_THAT_BLOCKS_SIGHT = "#C"

def can_walk(game_map, x, y):
    if y < 0 or y >= len(game_map):
        return False
    if x < 0 or x >= len(game_map[y]):
        return False

    return game_map[y][x] not in COLLIDABLE

def load_map(path):
    with open(path) as f:
        return [line.rstrip("\n") for line in f]

def vision_check(game_map, player_x, player_y, map_x, map_y):
    diff_x = abs(map_x - player_x)
    diff_y = abs(map_y - player_y)
    step_x = 1 if map_x > player_x else -1
    step_y = 1 if map_y > player_y else -1

    error = diff_x - diff_y

    x, y = player_x, player_y
    while (x, y) != (map_x, map_y):
        if (x, y) != (player_x, player_y):
            if game_map[y][x] in CHARS_THAT_BLOCKS_SIGHT:
                return False

        double_error = error * 2
        if double_error > -diff_y:
            error -= diff_y
            x += step_x
        if double_error < diff_x:
            error += diff_x
            y += step_y

    return True