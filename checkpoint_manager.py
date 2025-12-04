#!/usr/bin/env python3
"""
Checkpoint Manager

A utility script to manage checkpoint files for the multi-file novel scraper.
Allows viewing status, clearing individual files, or clearing all checkpoints.
"""

import sys
import argparse
from core.checkpoint_utils import (
    show_checkpoint_status,
    clear_checkpoint,
    clear_all_checkpoints,
    list_all_checkpoints,
)


def main():
    parser = argparse.ArgumentParser(
        description="Manage checkpoint files for the multi-file novel scraper",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python checkpoint_manager.py status                 # Show all checkpoint status
  python checkpoint_manager.py clear 1               # Clear checkpoint for engine/1.py
  python checkpoint_manager.py clear-all             # Clear all checkpoints
  python checkpoint_manager.py list                  # List checkpoint files (raw data)
        """,
    )

    parser.add_argument(
        "command",
        choices=["status", "clear", "clear-all", "list"],
        help="Command to execute",
    )

    parser.add_argument(
        "file_id", nargs="?", help="File ID to clear (required for clear command)"
    )

    # Parse arguments
    if len(sys.argv) == 1:
        parser.print_help()
        return

    args = parser.parse_args()

    # Execute commands
    if args.command == "status":
        show_checkpoint_status()

    elif args.command == "clear":
        if not args.file_id:
            print("❌ Error: file_id is required for clear command")
            print("Usage: python checkpoint_manager.py clear <file_id>")
            print("Example: python checkpoint_manager.py clear 1")
            return

        print(f"🗑️  Clearing checkpoint for file {args.file_id}...")
        clear_checkpoint(args.file_id)

    elif args.command == "clear-all":
        print("🗑️  Clearing all checkpoint files...")
        clear_all_checkpoints()

    elif args.command == "list":
        checkpoints = list_all_checkpoints()
        if not checkpoints:
            print("📭 No checkpoint files found")
        else:
            print("📋 Checkpoint Files (Raw Data):")
            print("=" * 50)
            for cp in checkpoints:
                print(f"File ID: {cp['file_id']}")
                print(f"  Story Index: {cp['story_index']}")
                print(f"  Chapter Index: {cp['chapter_index']}")
                print(f"  Total Stats: {cp['total_stats']}")
                print(f"  Timestamp: {cp['timestamp']}")
                print()


if __name__ == "__main__":
    main()
