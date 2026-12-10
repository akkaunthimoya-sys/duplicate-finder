#!/usr/bin/env python3
"""Find duplicate files using size and SHA-256. Never deletes files."""
import argparse
import hashlib
import os
from collections import defaultdict
from pathlib import Path


def digest(path):
    checksum = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            checksum.update(block)
    return checksum.hexdigest()


def find_duplicates(root):
    sizes = defaultdict(list)
    for directory, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = [name for name in dirs if not (Path(directory) / name).is_symlink()]
        for name in files:
            path = Path(directory) / name
            try:
                if path.is_file() and not path.is_symlink():
                    sizes[path.stat().st_size].append(path)
            except OSError as exc:
                print(f'Skipped {path}: {exc}', file=__import__('sys').stderr)
    groups = defaultdict(list)
    for size, paths in sizes.items():
        if len(paths) < 2:
            continue
        for path in paths:
            try:
                groups[(size, digest(path))].append(path)
            except OSError as exc:
                print(f'Skipped {path}: {exc}', file=__import__('sys').stderr)
    return [group for group in groups.values() if len(group) > 1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    args = parser.parse_args()
    if not args.directory.is_dir():
        parser.error('directory must exist')
    groups = find_duplicates(args.directory)
    for group in groups:
        print('\n'.join(str(path) for path in group), end='\n\n')
    print(f'{len(groups)} duplicate group(s) found')


if __name__ == '__main__':
    main()
