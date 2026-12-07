import asyncio
import asyncssh

from screen import *
from world import *
from colours import *

class DevServer(asyncssh.SSHServer):
    def begin_auth(self, username):
        return False

async def handle(process):
    width, height, _, _ = process.term_size

    # x, y
    player = [1, 1]

    game_map = load_map("maps/test.txt")

    process.stdout.write(ALT_ON + HIDE_CURSOR + WRAP_OFF + frame(width, height, player, game_map))

    try:
        while True:
            try:
                key = await process.stdin.read(1)
            except asyncssh.TerminalSizeChanged as e:
                width, height = e.width, e.height
                process.stdout.write(frame(width, height, player, game_map))
                continue

            if key == "q" or key == "":
                break

            new_x, new_y = player

            if key == "w":
                new_y -= 1
            elif key == "s":
                new_y += 1
            elif key == "a":
                new_x -= 1
            elif key == "d":
                new_x += 1

            if can_walk(game_map, new_x, new_y):
                player = [new_x, new_y]
            
            process.stdout.write(frame(width, height, player, game_map))
    finally:
        process.stdout.write(SHOW_CURSOR + WRAP_ON + ALT_OFF)
        process.exit(0)

async def main():
    await asyncssh.create_server(
        DevServer, "", 2222,
        server_host_keys=["host_key"],
        process_factory=handle,
        line_editor=False,
    )
    print("listening on port 2222")
    await asyncio.Future()

asyncio.run(main())