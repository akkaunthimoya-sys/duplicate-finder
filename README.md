# Duplicate Finder

Find duplicate files by size and SHA-256 without deleting or changing anything. Requires Python 3.9+ and no additional packages.

```bash
python duplicates.py /path/to/folder
```

Symbolic links are skipped. Inspect results before deciding what to remove. Read errors are reported and skipped.
