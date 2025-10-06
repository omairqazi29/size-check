#!/usr/bin/env python3
import os
import sys
import argparse
from pathlib import Path


def format_bytes(bytes):
    """Format bytes to human-readable size."""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes < 1024.0:
            return f"{bytes:3.1f} {unit}"
        bytes /= 1024.0
    return f"{bytes:.1f} PB"


def get_dir_size(path):
    """Calculate total size of directory."""
    total = 0
    try:
        for entry in os.scandir(path):
            if entry.is_file(follow_symlinks=False):
                total += entry.stat().st_size
            elif entry.is_dir(follow_symlinks=False):
                total += get_dir_size(entry.path)
    except PermissionError:
        pass
    return total


def analyze_directory(path, limit=10, show_files=False):
    """Analyze directory and show largest items."""
    items = []

    try:
        for entry in os.scandir(path):
            try:
                if entry.is_file(follow_symlinks=False):
                    if show_files:
                        size = entry.stat().st_size
                        items.append((entry.name, size, 'file'))
                elif entry.is_dir(follow_symlinks=False):
                    size = get_dir_size(entry.path)
                    items.append((entry.name, size, 'dir'))
            except (PermissionError, OSError):
                continue
    except PermissionError:
        print(f"Error: Permission denied for {path}", file=sys.stderr)
        return

    # Sort by size
    items.sort(key=lambda x: x[1], reverse=True)

    # Display results
    if not items:
        print("No items found.")
        return

    total_size = sum(item[1] for item in items)
    print(f"\nTotal size: {format_bytes(total_size)}")
    print(f"\nTop {min(limit, len(items))} items:\n")
    print(f"{'Size':<12} {'Type':<6} {'Name'}")
    print("-" * 60)

    for name, size, item_type in items[:limit]:
        size_str = format_bytes(size)
        percentage = (size / total_size * 100) if total_size > 0 else 0
        print(f"{size_str:<12} {item_type:<6} {name} ({percentage:.1f}%)")


def main():
    parser = argparse.ArgumentParser(
        description='Analyze directory sizes and find largest items'
    )
    parser.add_argument(
        'path',
        nargs='?',
        default='.',
        help='Directory to analyze (default: current directory)'
    )
    parser.add_argument(
        '-n', '--limit',
        type=int,
        default=10,
        help='Number of items to display (default: 10)'
    )
    parser.add_argument(
        '-f', '--files',
        action='store_true',
        help='Include individual files in analysis'
    )

    args = parser.parse_args()

    path = os.path.abspath(args.path)

    if not os.path.exists(path):
        print(f"Error: Path '{path}' does not exist", file=sys.stderr)
        sys.exit(1)

    if not os.path.isdir(path):
        # Single file
        size = os.path.getsize(path)
        print(f"{path}: {format_bytes(size)}")
        sys.exit(0)

    print(f"Analyzing: {path}")
    analyze_directory(path, args.limit, args.files)


if __name__ == '__main__':
    main()
