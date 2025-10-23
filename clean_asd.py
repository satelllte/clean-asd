#!/usr/bin/env python3
"""
cleanup_asd.py — Recursively scan a directory and remove all Ableton .asd files.

Usage:
    cleanup_asd --dir=/path/to/scan
Options:
    --dir       Root directory to start scanning
    --dry-run   Show what would be deleted without removing files
"""

import os
import argparse
import sys

def remove_asd_files(root_dir, dry_run=False):
    """Recursively remove all .asd files from root_dir."""
    if not os.path.exists(root_dir):
        print(f"Error: Directory does not exist: {root_dir}")
        sys.exit(1)

    deleted_count = 0
    for folder, _, files in os.walk(root_dir):
        for file in files:
            if file.lower().endswith(".asd"):
                file_path = os.path.join(folder, file)
                if dry_run:
                    print(f"[DRY RUN] Would delete: {file_path}")
                else:
                    try:
                        os.remove(file_path)
                        print(f"Deleted: {file_path}")
                        deleted_count += 1
                    except Exception as e:
                        print(f"Failed to delete {file_path}: {e}")

    if not dry_run:
        print(f"\n✅ Done. Total .asd files deleted: {deleted_count}")
    else:
        print("\n💡 Dry run complete. No files were deleted.")


def main():
    parser = argparse.ArgumentParser(description="Remove all Ableton .asd files recursively.")
    parser.add_argument("--dir", required=True, help="Root directory to start scanning")
    parser.add_argument("--dry-run", action="store_true", help="Preview what would be deleted")
    args = parser.parse_args()

    remove_asd_files(args.dir, args.dry_run)

if __name__ == "__main__":
    main()
