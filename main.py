import asyncio
import asyncssh

# useful codes
ALT_ON = "\x1b[?1049h"
ALT_OFF = "\x1b[?1049l"
HIDE_CURSOR = "\x1b[?25l"
SHOW_CURSOR = "\x1b[?25h"
CLEAR = "\x1b[2J\x1b[h"

class DevServer(asyncssh.SSHServer):
    def begin_auth(self, username):
        return False

async def handle(process):
    process.stdout.write(ALT_ON + HIDE_CURSOR + CLEAR)
    process.stdout.write("Welcome to Kestrel Zone\r\n")
    process.stdout.write("Press q to quit\r\n")

    try:
        while True:
            key = await process.stdin.read(1)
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