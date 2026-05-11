#!/usr/bin/env python3
import os
import pty
import select
import signal
import sys
import time


WORKDIR = "/mnt/c/Users/sriva/OneDrive/Documents/TDS/ROE"
CAST_PATH = os.path.join(WORKDIR, "session.cast")
HOME = os.path.expanduser("~")
ENV = os.environ.copy()
ENV["PATH"] = f"{HOME}/.local/bin:" + ENV.get("PATH", "")
ENV.setdefault("TERM", "xterm-256color")

COMMANDS = [
    "echo 'SESSION_68Z8TY5N'\n",
    "python --version\n",
    "echo 'print(2 + 2)' | python\n",
    "date +%Y-%m-%d\n",
]


def read_until_prompt(fd, timeout=30.0):
    end = time.time() + timeout
    data = b""
    while time.time() < end:
        ready, _, _ = select.select([fd], [], [], 0.2)
        if not ready:
            continue
        chunk = os.read(fd, 4096)
        if not chunk:
            break
        data += chunk
        if data.rstrip().endswith(b"#") or data.rstrip().endswith(b"$"):
            break
    return data


def main():
    os.chdir(WORKDIR)
    try:
      os.remove(CAST_PATH)
    except FileNotFoundError:
      pass

    pid, fd = pty.fork()
    if pid == 0:
        os.execvpe(
            "uvx",
            ["uvx", "asciinema", "rec", "session.cast"],
            ENV,
        )

    read_until_prompt(fd, timeout=60.0)
    time.sleep(0.3)

    for command in COMMANDS:
        os.write(fd, command.encode())
        read_until_prompt(fd, timeout=30.0)
        time.sleep(0.2)

    os.close(fd)
    _, status = os.waitpid(pid, 0)
    if os.WEXITSTATUS(status) != 0:
        raise SystemExit(f"asciinema exited with status {os.WEXITSTATUS(status)}")


if __name__ == "__main__":
    main()
