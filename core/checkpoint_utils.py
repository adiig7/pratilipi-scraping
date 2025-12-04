#!/usr/bin/env python3
"""
Multi-File Checkpoint Utilities

This module provides checkpoint functionality that supports multiple files
running simultaneously with independent progress tracking.
"""

import json
import time
import os

# Multi-file checkpoint configuration
CHECKPOINT_DIR = "checkpoints"
CHECKPOINT_FILE_TEMPLATE = "extraction_checkpoint_{file_id}.json"


def get_checkpoint_file(file_id):
    """Get checkpoint file path for specific file ID"""
    if not os.path.exists(CHECKPOINT_DIR):
        os.makedirs(CHECKPOINT_DIR)
    return os.path.join(
        CHECKPOINT_DIR, CHECKPOINT_FILE_TEMPLATE.format(file_id=file_id)
    )


def save_checkpoint(file_id, story_index, chapter_index, all_stats, total_start_time):
    """Save current progress to file-specific checkpoint file"""
    checkpoint_file = get_checkpoint_file(file_id)
    checkpoint_data = {
        "file_id": file_id,
        "story_index": story_index,
        "chapter_index": chapter_index,  # Track chapter progress within current story
        "all_stats": all_stats,
        "total_start_time": total_start_time,
        "timestamp": time.time(),
    }

    try:
        with open(checkpoint_file, "w", encoding="utf-8") as f:
            json.dump(checkpoint_data, f, indent=2)
        print(
            f"💾 Checkpoint saved for file {file_id}: story {story_index+1}, chapter {chapter_index+1}"
        )
    except Exception as e:
        print(f"⚠️  Warning: Could not save checkpoint for file {file_id}: {str(e)}")


def load_checkpoint(file_id):
    """Load progress from file-specific checkpoint file"""
    checkpoint_file = get_checkpoint_file(file_id)
    if not os.path.exists(checkpoint_file):
        return None

    try:
        with open(checkpoint_file, "r", encoding="utf-8") as f:
            checkpoint_data = json.load(f)

        story_index = checkpoint_data.get("story_index", 0)
        chapter_index = checkpoint_data.get(
            "chapter_index", 0
        )  # Default to start of story
        all_stats = checkpoint_data.get("all_stats", [])
        total_start_time = checkpoint_data.get("total_start_time", time.time())
        timestamp = checkpoint_data.get("timestamp", 0)

        print(
            f"📂 Found checkpoint for file {file_id} from {time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(timestamp))}"
        )
        print(f"📖 Resume from: story {story_index+1}, chapter {chapter_index+1}")

        return {
            "story_index": story_index,
            "chapter_index": chapter_index,
            "all_stats": all_stats,
            "total_start_time": total_start_time,
        }
    except Exception as e:
        print(f"⚠️  Warning: Could not load checkpoint for file {file_id}: {str(e)}")
        return None


def clear_checkpoint(file_id):
    """Remove file-specific checkpoint file after successful completion"""
    checkpoint_file = get_checkpoint_file(file_id)
    try:
        if os.path.exists(checkpoint_file):
            os.remove(checkpoint_file)
            print(f"🗑️  Checkpoint file removed for file {file_id}")
    except Exception as e:
        print(
            f"⚠️  Warning: Could not remove checkpoint file for file {file_id}: {str(e)}"
        )


def list_all_checkpoints():
    """List all existing checkpoint files"""
    if not os.path.exists(CHECKPOINT_DIR):
        return []

    checkpoint_files = []
    for filename in os.listdir(CHECKPOINT_DIR):
        if filename.startswith("extraction_checkpoint_") and filename.endswith(".json"):
            file_id = filename.replace("extraction_checkpoint_", "").replace(
                ".json", ""
            )
            checkpoint_file = os.path.join(CHECKPOINT_DIR, filename)
            try:
                with open(checkpoint_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                checkpoint_files.append(
                    {
                        "file_id": file_id,
                        "timestamp": data.get("timestamp", 0),
                        "story_index": data.get("story_index", 0),
                        "chapter_index": data.get("chapter_index", 0),
                        "total_stats": len(data.get("all_stats", [])),
                    }
                )
            except Exception as e:
                print(f"⚠️  Could not read checkpoint for file {file_id}: {str(e)}")

    return checkpoint_files


def show_checkpoint_status():
    """Show status of all checkpoint files"""
    print("🔍 Multi-File Checkpoint Status")
    print("=" * 60)

    checkpoints = list_all_checkpoints()
    if not checkpoints:
        print("📭 No active checkpoints found")
        return

    for cp in checkpoints:
        file_id = cp["file_id"]
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(cp["timestamp"]))

        print(f"📁 File {file_id}:")
        print(f"   📊 Story progress: {cp['story_index']} stories completed")
        print(
            f"   📖 Chapter progress: story {cp['story_index']+1}, chapter {cp['chapter_index']+1}"
        )
        print(f"   📈 Statistics collected: {cp['total_stats']} stories")
        print(f"   🕒 Last updated: {timestamp}")
        print()


def clear_all_checkpoints():
    """Clear all checkpoint files"""
    if not os.path.exists(CHECKPOINT_DIR):
        print("📭 No checkpoint directory found")
        return

    cleared_count = 0
    for filename in os.listdir(CHECKPOINT_DIR):
        if filename.startswith("extraction_checkpoint_") and filename.endswith(".json"):
            file_id = filename.replace("extraction_checkpoint_", "").replace(
                ".json", ""
            )
            clear_checkpoint(file_id)
            cleared_count += 1

    if cleared_count == 0:
        print("📭 No checkpoint files found to clear")
    else:
        print(f"🗑️  Cleared {cleared_count} checkpoint files")


def get_file_id_from_script_name(script_path):
    """Extract file ID from script path (e.g., 'engine/1.py' -> '1')"""
    script_name = os.path.basename(script_path)
    if script_name.endswith(".py"):
        return script_name[:-3]  # Remove .py extension
    return script_name


# Backward compatibility functions (for easy migration)
def save_checkpoint_compat(
    story_index, chapter_index, all_stats, total_start_time, file_id=None
):
    """Backward compatible save_checkpoint function"""
    if file_id is None:
        import sys

        file_id = get_file_id_from_script_name(sys.argv[0])
    save_checkpoint(file_id, story_index, chapter_index, all_stats, total_start_time)


def load_checkpoint_compat(file_id=None):
    """Backward compatible load_checkpoint function"""
    if file_id is None:
        import sys

        file_id = get_file_id_from_script_name(sys.argv[0])
    return load_checkpoint(file_id)


def clear_checkpoint_compat(file_id=None):
    """Backward compatible clear_checkpoint function"""
    if file_id is None:
        import sys

        file_id = get_file_id_from_script_name(sys.argv[0])
    clear_checkpoint(file_id)
