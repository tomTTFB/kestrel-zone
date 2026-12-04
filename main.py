import asyncio
import asyncssh

from screen import *

class DevServer(asyncssh.SSHServer):
    def begin_auth(self, username):
        return False

async def handle(process):
    width, height, _, _ = process.term_size
    process.stdout.write(ALT_ON + HIDE_CURSOR + frame(width, height))

    try:
        while True:
            try:
                key = await process.stdin.read(1)
            except asyncssh.TerminalSizeChanged as e:
                process.stdout.write(frame(e.width, e.height))
                continue

            if key == "q" or key == "":
                break
    finally:
        process.stdout.write(SHOW_CURSOR + ALT_OFF)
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