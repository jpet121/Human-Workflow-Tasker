"""Print recorded List sections only. Never resume a job or change its files."""
from pathlib import Path
import os
import re
import sys
import stat


LIST = re.compile(r"^ {0,3}#{1,6}[ \t]+List(?=\s|$)", re.I)
SECTION = re.compile(rb"^ {0,3}#{1,6}(?:\s|$)")


def redirected(path, info=None):
    if info is None:
        info = path.lstat()
    return stat.S_ISLNK(info.st_mode) or bool(getattr(info, "st_file_attributes", 0) & 0x400)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def summary(job):
    path = job / "WORK.md"
    require(not redirected(job), "redirected job")
    try:
        info = path.lstat()
    except FileNotFoundError:
        raise ValueError("missing checkpoint") from None
    require(not redirected(path, info), "redirected checkpoint")
    require(stat.S_ISREG(info.st_mode), "expected a regular checkpoint")
    require(info.st_nlink == 1, "shared checkpoint")
    lines = []
    with path.open("rb") as stream:
        opened = os.fstat(stream.fileno())
        require(os.path.samestat(info, opened), "checkpoint replaced")
        require(opened.st_nlink == 1, "shared checkpoint")
        require(info.st_mtime_ns == opened.st_mtime_ns, "checkpoint edited")
        require(info.st_size == opened.st_size, "checkpoint resized")
        heading = stream.readline(4097).decode("utf-8-sig")
        require(len(heading) <= 4096, "oversized heading")
        require(LIST.match(heading), "no initial List heading")
        for _ in range(64):
            line = stream.readline(16385)
            if not line or (line[0] in b" #" and SECTION.match(line)):
                break
            line = line.decode("utf-8").replace("\r\n", "\n")
            require(len(line) <= 4096, "oversized List line")
            require("\r" not in line, "malformed List line")
            lines.append(line)
        else:
            raise ValueError("long List section")
    result = "".join(lines).strip()
    require(result, "empty List section")
    return result


def main(root):
    try:
        info = root.lstat()
    except FileNotFoundError:
        return 0
    if redirected(root, info):
        raise ValueError("redirected Jobs folder")
    incomplete = False
    for job in sorted(root.iterdir()):
        info = job.lstat()
        if not redirected(job, info) and not stat.S_ISDIR(info.st_mode):
            continue
        print(f"## {job.name}")
        try:
            print(summary(job), end="\n\n")
        except (OSError, ValueError) as error:
            print(f"Inspect checkpoint manually ({error})\n")
            incomplete = True
    return int(incomplete)


if __name__ == "__main__":
    sys.exit(main(Path(__file__).resolve().parent / "Jobs"))
