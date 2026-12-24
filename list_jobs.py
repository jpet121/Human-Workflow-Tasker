"""List saved status without resuming jobs."""
import os
import re
import stat
import sys
from pathlib import Path


def local(info):
    if stat.S_ISLNK(info.st_mode) or getattr(info,'st_file_attributes',0) & 1024:
        raise ValueError('redirected path')
    return stat.S_ISDIR(info.st_mode)


def identity(s):
    if local(s) or not stat.S_ISREG(s.st_mode) or s.st_nlink!=1:
        raise ValueError('shared file')
    return s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns


def read_list(f):
    lines=[]
    for _ in range(64):
        data=f.readline(16385)
        if not data or re.match(rb' {0,3}#{1,6}(?:\s|$)',data):
            break
        line=data.decode().replace('\r\n','\n')
        if len(line)>4096 or '\r' in line:
            raise ValueError('bad line')
        lines.append(line)
    else:
        raise ValueError('long List')
    return lines


def summary(job):
    local(job.lstat())
    path=job/'WORK.md'
    saved=identity(path.lstat())
    with path.open('rb') as f:
        if identity(os.fstat(f.fileno()))!=saved:
            raise ValueError('changed')
        title=f.readline(4097).decode('utf-8-sig')
        if len(title)>4096 or not re.match(r' {0,3}#{1,6}[ \t]+List(?=\s|$)',title,re.I):
            raise ValueError('missing List')
        lines=read_list(f)
        if saved!=identity(os.fstat(f.fileno())) or saved!=identity(path.lstat()):
            raise ValueError('changed')
    body=''.join(lines).strip()
    if not body:
        raise ValueError('empty List')
    return body


def main(root):
    try:
        local(root.lstat())
        jobs=sorted(root.iterdir())
    except FileNotFoundError:
        return 0
    except (OSError,ValueError):
        print('Inspect Jobs directory')
        return 1
    failed=0
    for job in jobs:
        try:
            if not local(job.lstat()):
                continue
            status=summary(job)
        except (ValueError,OSError):
            failed=1
            status='Inspect checkpoint manually'
        print(f'## {job.name}\n{status}\n')
    return failed


if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(main(Path(__file__).resolve().with_name('Jobs')))
