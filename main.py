import asyncio
import asyncssh

# useful codes
ALT_ON = "\x1b[?1049h"
ALT_OFF = "\x1b[?1049l"
HIDE_CURSOR = "\x1b[?25l"
SHOW_CURSOR = "\x1b[?25h"
CLEAR = "\x1b[2J\x1b[H"

class DevServer(asyncssh.SSHServer):
    def begin_auth(self, username):
        return False

def frame(width, height):
    out = [CLEAR]

    out.append("┌" + "─" * (width - 2) + "┐")

    for row in range(2, height):
        out.append(f"\x1b[{row};1H│")
        out.append(f"\x1b[{row};{width}H│")

    out.append(f"\x1b[{height};1H└" + "─" * (width - 2) + "┘")

    title = " KESTREL ZONE "
    out.append(f"\x1b[1;{(width - len(title)) // 2 + 1}H{title}")

    return "".join(out)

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