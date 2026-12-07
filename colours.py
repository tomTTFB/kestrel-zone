RESET = "\x1b[0m"

def fg_colour(r, g, b):
    return f"\x1b[38;2;{r};{g};{b}m"

def bg_colour(r, g, b):
    return f"\x1b[48;2;{r};{g};{b}m"

def dim(rgb):
    return tuple(int(colour * 0.35) for colour in rgb)

def tile_style(fg, bg, lit):
    style = ""
    if fg:
        style += fg_colour(*(fg if lit else dim(fg)))
    if bg:
        style += bg_colour(*(bg if lit else dim(bg)))
    return style