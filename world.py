# # = Wall, C = Container, ~ is water
COLLIDABLE = "#C~"

def can_walk(game_map, x, y):
    if y < 0 or y >= len(game_map):
        return False
    if x < 0 or x >= len(game_map[y]):
        return False

    return game_map[y][x] not in COLLIDABLE

def load_map(path):
    with open(path) as f:
        return [line.rstrip("\n") for line in f]

