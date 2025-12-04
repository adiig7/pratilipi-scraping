import requests
import time
import json
import urllib.parse
import os
import sys

# Import the new multi-file checkpoint utilities
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.checkpoint_utils import (
    save_checkpoint_compat as save_checkpoint,
    load_checkpoint_compat as load_checkpoint,
    clear_checkpoint_compat as clear_checkpoint,
    get_file_id_from_script_name,
)

STORIES = [
    {
        "series_name": "The Legendary Man Novel",
        "chapter_links": [
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-1?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-2",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-3",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-4",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-5",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-6",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-7?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-8?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-9?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-10?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-11?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-12",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-13?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-14",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-15",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-16?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-17",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-18",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-19",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-20",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-21?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-22?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-23?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-24",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-25?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-26?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-27?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-28?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-29?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-30?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-31?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-32?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-33?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-34?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-35?subsite&#x3D;1",
        ],
    }
]

# Local Content Extractor API Configuration
LOCAL_API_URL = "http://localhost:5002/extract-body-content"
LOCAL_API_HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json",
}

# Multi-file checkpoint system is now handled by core.checkpoint_utils
# File ID is automatically determined from script name (2.py -> file_id="2")


def extract_chapter_text_local_api(chapter_url, timeout=30, max_retries=20):
    """Extract text using local content extractor API with retry logic"""
    for attempt in range(max_retries):
        try:
            payload = {"url": chapter_url}

            response = requests.post(
                LOCAL_API_URL,
                headers=LOCAL_API_HEADERS,
                json=payload,
                timeout=timeout,
            )

            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "success" and data.get("content"):
                    content = data["content"]
                    if content and content.strip():
                        if attempt > 0:
                            print(f"    ✓ Local API succeeded on attempt {attempt + 1}")
                        return content.strip()
                else:
                    error_msg = data.get("error", "Unknown error")
                    print(f"    Local API returned error: {error_msg}")
                    if attempt < max_retries - 1:
                        print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                        time.sleep(2)  # Wait 2 seconds before retry
                        continue
                    return ""
            else:
                print(
                    f"    Local API request failed with status {response.status_code}"
                )
                if attempt < max_retries - 1:
                    print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                    time.sleep(2)  # Wait 2 seconds before retry
                    continue
                return ""

        except requests.exceptions.ConnectionError:
            print(f"    Connection error - Local API not available at {LOCAL_API_URL}")
            print(
                f"    Make sure your local content extractor API is running on port 5000"
            )
            if attempt < max_retries - 1:
                print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                time.sleep(2)  # Wait 2 seconds before retry
                continue
            return ""
        except requests.exceptions.Timeout:
            print(f"    Local API request timed out for {chapter_url}")
            if attempt < max_retries - 1:
                print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                time.sleep(2)  # Wait 2 seconds before retry
                continue
            return ""
        except requests.exceptions.RequestException as e:
            print(f"    Local API request error for {chapter_url}: {str(e)}")
            if attempt < max_retries - 1:
                print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                time.sleep(2)  # Wait 2 seconds before retry
                continue
            return ""
        except Exception as e:
            print(
                f"    Unexpected error in local API extraction for {chapter_url}: {str(e)}"
            )
            if attempt < max_retries - 1:
                print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                time.sleep(2)  # Wait 2 seconds before retry
                continue
            return ""

    print(f"    All {max_retries} local API attempts failed for {chapter_url}")
    return ""


def extract_chapter_text(chapter_url, chapter_num):
    """Extract text from a chapter using local content extractor API"""
    print(f"  Trying local content extractor API for chapter {chapter_num}")

    # Try local API extraction
    api_text = extract_chapter_text_local_api(chapter_url)
    if api_text.strip():
        print(f"  ✓ Local API succeeded")
        return api_text, "Local API"

    print(f"  ✗ Extraction failed (local API)")
    return "", "Failed"


def process_single_story(
    chapter_links,
    series_name,
    start_chapter_index=0,
    all_stats=None,
    total_start_time=None,
    story_index=0,
):
    """Process a single story and return statistics (no Selenium)"""
    print(f"\n{'='*80}")
    print(f"📚 Starting extraction for: {series_name}")
    print(f"📖 Total chapters: {len(chapter_links)}")
    if start_chapter_index > 0:
        print(f"🔄 Resuming from chapter {start_chapter_index + 1}")
    print(f"{'='*80}")

    print(f"Processing {len(chapter_links)} chapter links")

    # Create output filename based on series name
    output_file = (
        f"{series_name.lower().replace(' ', '_').replace('-', '_')}_chapters.txt"
    )

    # Create the file if it doesn't exist or append if resuming
    if start_chapter_index == 0:
        # Starting fresh - create new file
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(f"# {series_name} - Extracted Chapters\n\n")

    # If resuming, we don't recreate the file - it should already exist

    successful_extractions = 0
    failed_extractions = 0
    api_successes = 0
    failed_chapter_links = []

    # Start from the checkpoint chapter index
    for i in range(start_chapter_index, len(chapter_links)):
        link = chapter_links[i]
        # Calculate chapter number (starting from 1)
        chapter_num = 1 + i
        print(
            f"\nProcessing chapter {chapter_num} ({i+1}/{len(chapter_links)}): {link}"
        )

        # Try extraction
        chapter_text, extraction_method = extract_chapter_text(link, chapter_num)

        with open(output_file, "a", encoding="utf-8") as f:
            f.write(f"\n\n{'='*50}\nCHAPTER {chapter_num}\n{'='*50}\n\n")
            if chapter_text.strip():
                f.write(chapter_text)
                successful_extractions += 1
                if extraction_method == "Local API":
                    api_successes += 1
            else:
                f.write(
                    f"[ERROR: Could not extract content from {link} using Local API]"
                )
                failed_extractions += 1
                failed_chapter_links.append(link)

        if chapter_text.strip():
            print(
                f"✓ Chapter {chapter_num} extracted successfully using {extraction_method}"
            )
        else:
            print(f"✗ Chapter {chapter_num} - extraction failed")

        # Save checkpoint after each chapter
        if all_stats is not None and total_start_time is not None:
            save_checkpoint(story_index, i + 1, all_stats, total_start_time)

        # Wait between chapters (only if not the last chapter)
        if i < len(chapter_links) - 1:
            time.sleep(1)  # Be nice to the servers

    # Return statistics for this story
    return {
        "series_name": series_name,
        "output_file": output_file,
        "total_chapters": len(chapter_links),
        "successful_extractions": successful_extractions,
        "failed_extractions": failed_extractions,
        "failed_chapter_links": failed_chapter_links,
        "api_successes": api_successes,
        "selenium_successes": 0,
        "success_rate": (
            (successful_extractions / len(chapter_links) * 100)
            if len(chapter_links) > 0
            else 0
        ),
        "local_api_efficiency": (
            (api_successes / successful_extractions * 100)
            if successful_extractions > 0
            else 0
        ),
    }


def main():
    file_id = get_file_id_from_script_name(__file__)
    print(f"🚀 Starting Multi-Story Extraction - File {file_id}")
    print(f"📚 Total stories to process: {len(STORIES)}")
    print(f"🔧 Primary method: Local Content Extractor API (fast & reliable)")
    print(f"🔧 Fallback method: None")
    print(f"🔧 Local API URL: {LOCAL_API_URL}")
    print(f"📁 Checkpoint file: checkpoints/extraction_checkpoint_{file_id}.json")
    print("=" * 80)

    # Load checkpoint if exists
    checkpoint = load_checkpoint()
    if checkpoint:
        start_story_index = checkpoint["story_index"]
        start_chapter_index = checkpoint["chapter_index"]
        all_stats = checkpoint["all_stats"]
        total_start_time = checkpoint["total_start_time"]

        print(f"🔄 Resuming from story {start_story_index + 1}/{len(STORIES)}")
        if start_chapter_index > 0:
            print(
                f"🔄 Resuming from chapter {start_chapter_index + 1} within current story"
            )
        print(f"⏭️  Already completed {len(all_stats)} stories")
        print("=" * 80)
    else:
        start_story_index = 0
        start_chapter_index = 0
        all_stats = []
        total_start_time = time.time()
        print(f"🆕 Starting fresh extraction")
        print("=" * 80)

    # Process each story starting from checkpoint
    for story_index in range(start_story_index, len(STORIES)):
        story = STORIES[story_index]
        series_name = story["series_name"]
        chapter_links = story["chapter_links"]

        # If we're resuming the same story, use the chapter index, otherwise start from 0
        current_chapter_index = (
            start_chapter_index if story_index == start_story_index else 0
        )

        story_start_time = time.time()

        try:
            print(
                f"\n📚 Processing story {story_index + 1}/{len(STORIES)}: {series_name}"
            )

            # Process the story (no Selenium)
            stats = process_single_story(
                chapter_links,
                series_name,
                start_chapter_index=current_chapter_index,
                all_stats=all_stats,
                total_start_time=total_start_time,
                story_index=story_index,
            )

            story_end_time = time.time()
            stats["processing_time"] = story_end_time - story_start_time

            # If we're resuming a story, update the existing stats, otherwise append new stats
            if story_index == start_story_index and start_chapter_index > 0:
                # Update existing stats for resumed story
                if len(all_stats) > story_index:
                    # Merge/update the stats for the current story
                    old_stats = all_stats[story_index]
                    stats["successful_extractions"] += old_stats.get(
                        "successful_extractions", 0
                    )
                    stats["failed_extractions"] += old_stats.get(
                        "failed_extractions", 0
                    )
                    stats["api_successes"] += old_stats.get("api_successes", 0)
                    stats["failed_chapter_links"].extend(
                        old_stats.get("failed_chapter_links", [])
                    )
                    stats["processing_time"] += old_stats.get("processing_time", 0)
                    all_stats[story_index] = stats
                else:
                    all_stats.append(stats)
            else:
                all_stats.append(stats)

            print(f"\n✅ Completed {series_name}")
            print(f"⏱️  Processing time: {stats['processing_time']:.1f}s")
            print(f"📊 Success rate: {stats['success_rate']:.1f}%")
            if stats["failed_chapter_links"]:
                failed_links_quoted = [
                    f'"{link}"' for link in stats["failed_chapter_links"]
                ]
                print(f"   ✗ Failed chapters: {', '.join(failed_links_quoted)}")

            # Save checkpoint after each completed story (start at chapter 0 for next story)
            save_checkpoint(story_index + 1, 0, all_stats, total_start_time)

            # Reset chapter index for subsequent stories
            start_chapter_index = 0

        except KeyboardInterrupt:
            print(f"\n⚠️  Extraction interrupted by user")
            print(f"💾 Progress saved. Resume by running the script again.")
            print(f"📍 Will resume from story {story_index + 1}: {series_name}")
            return
        except Exception as e:
            print(f"\n❌ Error processing {series_name}: {str(e)}")
            # Save checkpoint even on error to skip problematic story
            save_checkpoint(story_index + 1, 0, all_stats, total_start_time)
            continue

    total_end_time = time.time()
    total_processing_time = total_end_time - total_start_time

    # Clear checkpoint after successful completion
    clear_checkpoint()

    # Print final summary
    print("\n" + "=" * 80)
    print("📋 FINAL SUMMARY")
    print("=" * 80)

    total_chapters_processed = sum([s["total_chapters"] for s in all_stats])
    total_successful = sum([s["successful_extractions"] for s in all_stats])
    total_failed = sum([s["failed_extractions"] for s in all_stats])
    total_api_successes = sum([s["api_successes"] for s in all_stats])
    total_selenium_successes = 0

    for stats in all_stats:
        print(f"📚 {stats['series_name']}:")
        print(f"   📁 Output: {stats['output_file']}")
        print(
            f"   📊 {stats['successful_extractions']}/{stats['total_chapters']} chapters ({stats['success_rate']:.1f}%)"
        )
        if stats["failed_chapter_links"]:
            failed_links_quoted = [
                f'"{link}"' for link in stats["failed_chapter_links"]
            ]
            print(f"   ❌ Failed chapters: {', '.join(failed_links_quoted)}")
        print(f"   🚀 Local API: {stats['api_successes']}, 🌐 Selenium: 0")
        print(f"   ⏱️  Time: {stats['processing_time']:.1f}s")
        print()

    print(f"🎯 Overall Statistics:")
    print(f"   📖 Total chapters processed: {total_chapters_processed}")
    print(f"   ✅ Successful extractions: {total_successful}")
    print(f"   ❌ Failed extractions: {total_failed}")
    print(
        f"   📈 Overall success rate: {(total_successful/total_chapters_processed*100):.1f}%"
        if total_chapters_processed > 0
        else "Overall success rate: 0%"
    )
    print(f"   🚀 Local API successes: {total_api_successes}")
    print(f"   🌐 Selenium successes: 0")
    print(
        f"   ⚡ Local API efficiency: {(total_api_successes/total_successful*100):.1f}%"
        if total_successful > 0
        else "Local API efficiency: 0%"
    )
    print(f"   ⏱️  Total processing time: {total_processing_time:.1f}s")

    print(f"\n🎉 All stories completed successfully!")


if __name__ == "__main__":
    main()
