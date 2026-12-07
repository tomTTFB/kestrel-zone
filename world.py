from colours import bg_colour, fg_colour

# # = Wall, C = Container, ~ is water
COLLIDABLE = "#C~"

GROUND = bg_colour(45, 47, 50)

TILESET = {
    "#": ("█", fg_colour(110, 110, 110)),
    ".": (" ", GROUND),
    "C": ("▣", fg_colour(150, 80, 40) + GROUND),
    "~": ("~", fg_colour(70, 130, 200) + bg_colour(20, 40, 70))
}

def can_walk(game_map, x, y):
    if y < 0 or y >= len(game_map):
        return False
    if x < 0 or x >= len(game_map[y]):
        return False

    return game_map[y][x] not in COLLIDABLE

def load_map(path):
    with open(path) as f:
        return [line.rstrip("\n") for line in f]

