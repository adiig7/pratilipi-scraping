#!/usr/bin/env python3
"""
Multi-File Checkpoint System Demo

This script demonstrates how the checkpoint/resume functionality works
across multiple files in the novel scraper without actually running the full extraction process.
Each file gets its own checkpoint file for independent progress tracking.
"""

import json
import time
import os
import sys

# Multi-file checkpoint configuration
CHECKPOINT_DIR = "checkpoints"
CHECKPOINT_FILE_TEMPLATE = "extraction_checkpoint_{file_id}.json"

# Simulated stories for demonstration (different for each file)
DEMO_STORIES_BY_FILE = {
    "1": [
        {"series_name": "A man like none other", "chapters": 2},
        {"series_name": "Test Story File1-2", "chapters": 1},
    ],
    "2": [
        {"series_name": "Test Story File2-1", "chapters": 1},
        {"series_name": "Test Story File2-2", "chapters": 1},
        {"series_name": "Test Story File2-3", "chapters": 1},
    ],
    "demo": [
        {"series_name": "Demo Story 1", "chapters": 1},
        {"series_name": "Demo Story 2", "chapters": 1},
    ],
}


def get_checkpoint_file(file_id):
    """Get checkpoint file path for specific file ID"""
    if not os.path.exists(CHECKPOINT_DIR):
        os.makedirs(CHECKPOINT_DIR)
    return os.path.join(
        CHECKPOINT_DIR, CHECKPOINT_FILE_TEMPLATE.format(file_id=file_id)
    )


def save_checkpoint(file_id, story_index, all_stats, total_start_time):
    """Save current progress to file-specific checkpoint file"""
    checkpoint_file = get_checkpoint_file(file_id)
    checkpoint_data = {
        "file_id": file_id,
        "story_index": story_index,
        "all_stats": all_stats,
        "total_start_time": total_start_time,
        "timestamp": time.time(),
    }

    try:
        with open(checkpoint_file, "w", encoding="utf-8") as f:
            json.dump(checkpoint_data, f, indent=2)
        print(
            f"💾 Checkpoint saved for file {file_id}: completed {story_index} stories"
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
        all_stats = checkpoint_data.get("all_stats", [])
        total_start_time = checkpoint_data.get("total_start_time", time.time())
        timestamp = checkpoint_data.get("timestamp", 0)

        print(
            f"📂 Found checkpoint for file {file_id} from {time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(timestamp))}"
        )
        print(f"📖 Already completed: {story_index} stories")

        return {
            "story_index": story_index,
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
        print("📭 No checkpoint directory found")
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
                        "total_stories": len(DEMO_STORIES_BY_FILE.get(file_id, [])),
                    }
                )
            except Exception as e:
                print(f"⚠️  Could not read checkpoint for file {file_id}: {str(e)}")

    return checkpoint_files


def simulate_story_processing(story_name, chapters):
    """Simulate processing a story (with artificial delay)"""
    print(f"   🔄 Processing chapters...")
    time.sleep(1)  # Simulate processing time

    # Simulate statistics
    return {
        "series_name": story_name,
        "total_chapters": chapters,
        "successful_extractions": chapters,
        "failed_extractions": 0,
        "processing_time": 1.0,
    }


def demo_checkpoint_system(file_id="demo"):
    """Demonstrate the checkpoint system for a specific file"""
    stories = DEMO_STORIES_BY_FILE.get(file_id, [])

    print(f"🚀 Multi-File Checkpoint System Demo - File {file_id}")
    print(f"📚 Total stories to process: {len(stories)}")
    print(f"📁 Checkpoint file: {get_checkpoint_file(file_id)}")
    print("=" * 60)

    # Load checkpoint if exists
    checkpoint = load_checkpoint(file_id)
    if checkpoint:
        start_story_index = checkpoint["story_index"]
        all_stats = checkpoint["all_stats"]
        total_start_time = checkpoint["total_start_time"]

        print(f"🔄 Resuming from story {start_story_index + 1}/{len(stories)}")
        print(f"⏭️  Skipping {start_story_index} completed stories")
    else:
        start_story_index = 0
        all_stats = []
        total_start_time = time.time()
        print(f"🆕 Starting fresh processing for file {file_id}")

    print("=" * 60)

    # Process each story starting from checkpoint
    for story_index in range(start_story_index, len(stories)):
        story = stories[story_index]
        series_name = story["series_name"]
        chapters = story["chapters"]

        try:
            print(
                f"\n📚 Processing story {story_index + 1}/{len(stories)}: {series_name} (File {file_id})"
            )

            # Simulate story processing
            stats = simulate_story_processing(series_name, chapters)
            all_stats.append(stats)

            print(f"✅ Completed {series_name}")

            # Save checkpoint after each completed story
            save_checkpoint(file_id, story_index + 1, all_stats, total_start_time)

            # Ask user if they want to continue or simulate interruption
            if story_index < len(stories) - 1:
                user_input = (
                    input(
                        f"\n⏸️  Continue to next story? (y/n/ctrl+c to simulate interruption): "
                    )
                    .strip()
                    .lower()
                )
                if user_input == "n":
                    print(f"⚠️  Processing interrupted by user")
                    print(f"💾 Progress saved. Run the script again to resume.")
                    print(f"📍 Will resume from story {story_index + 2}")
                    return
                elif user_input == "ctrl+c":
                    # Simulate Ctrl+C interruption
                    raise KeyboardInterrupt()

        except KeyboardInterrupt:
            print(f"\n⚠️  Processing interrupted (simulated Ctrl+C)")
            print(f"💾 Progress saved. Run the script again to resume.")
            print(f"📍 Will resume from story {story_index + 1}: {series_name}")
            return
        except Exception as e:
            print(f"\n❌ Error processing {series_name}: {str(e)}")
            save_checkpoint(file_id, story_index + 1, all_stats, total_start_time)
            continue

    # Clear checkpoint after successful completion
    clear_checkpoint(file_id)

    print("\n" + "=" * 60)
    print(f"📋 FINAL SUMMARY - File {file_id}")
    print("=" * 60)

    for stats in all_stats:
        print(
            f"📚 {stats['series_name']}: {stats['successful_extractions']}/{stats['total_chapters']} chapters"
        )

    print(f"\n🎉 All {len(stories)} stories completed successfully for file {file_id}!")
    print(f"⏱️  Total processing time: {time.time() - total_start_time:.1f}s")


def show_status():
    """Show status of all checkpoint files"""
    print("🔍 Multi-File Checkpoint Status")
    print("=" * 60)

    checkpoints = list_all_checkpoints()
    if not checkpoints:
        print("📭 No active checkpoints found")
        return

    for cp in checkpoints:
        file_id = cp["file_id"]
        progress = f"{cp['story_index']}/{cp['total_stories']}"
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(cp["timestamp"]))
        status = (
            "✅ Complete"
            if cp["story_index"] >= cp["total_stories"]
            else "🔄 In Progress"
        )

        print(f"📁 File {file_id}:")
        print(f"   📊 Progress: {progress} stories")
        print(f"   🕒 Last updated: {timestamp}")
        print(f"   {status}")
        print()


if __name__ == "__main__":
    try:
        if len(sys.argv) > 1:
            command = sys.argv[1]
            if command == "status":
                show_status()
            elif command == "clear":
                file_id = sys.argv[2] if len(sys.argv) > 2 else "demo"
                clear_checkpoint(file_id)
                print(f"Cleared checkpoint for file {file_id}")
            else:
                # Use command as file_id
                file_id = command
                if file_id not in DEMO_STORIES_BY_FILE:
                    print(f"❌ Unknown file ID: {file_id}")
                    print(
                        f"Available file IDs: {', '.join(DEMO_STORIES_BY_FILE.keys())}"
                    )
                    sys.exit(1)
                demo_checkpoint_system(file_id)
        else:
            # Default demo
            print("Usage:")
            print("  python checkpoint_demo.py [file_id]  - Run demo for specific file")
            print("  python checkpoint_demo.py status     - Show all checkpoint status")
            print(
                "  python checkpoint_demo.py clear [file_id] - Clear checkpoint for file"
            )
            print(f"\nAvailable file IDs: {', '.join(DEMO_STORIES_BY_FILE.keys())}")
            print("\nRunning default demo...")
            demo_checkpoint_system()
    except KeyboardInterrupt:
        print(f"\n\n⚠️  Demo interrupted. Run again to see resume functionality!")
