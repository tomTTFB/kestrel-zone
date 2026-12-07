RESET = "\x1b[0m"

def fg_colour(r, g, b):
    return f"\x1b[38;2;{r};{g};{b}m"

def bg_colour(r, g, b):
    return f"\x1b[48;2;{r};{g};{b}m"