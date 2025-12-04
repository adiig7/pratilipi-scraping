#!/usr/bin/env python3
"""
Chapter Length Checker Script v2

This script analyzes chapter content and identifies chapters with less than the configured character limit.
It works with the clean format where chapters start with "Chapter X" at the beginning of lines.

Usage:
    python3 chapter_length_checker_v2.py                          # Interactive mode
    python3 chapter_length_checker_v2.py <file_path> [min_length] # Analyze single file
    python3 chapter_length_checker_v2.py --all [min_length] [output_file] # Analyze all files in clean folder
    python3 chapter_length_checker_v2.py -a [min_length] [output_file]    # Same as --all

Examples:
    python3 chapter_length_checker_v2.py clean-noveldrama-male/novel.txt 150
    python3 chapter_length_checker_v2.py --all 200 my_report.txt
    python3 chapter_length_checker_v2.py -a
"""

import re
import sys
import os
from typing import List, Tuple, Dict
from datetime import datetime

# ===========================
# CONFIGURATION SETTINGS
# ===========================
# Set your preferred minimum character length here
#
# Common values:
#   200 - for detecting very short chapters
#   500 - for detecting moderately short chapters
#   2500 - for detecting chapters that need substantial content
#
# Simply change the number below and run the script:
MIN_CHARACTER_LENGTH = 2500  # Change this to 500 if you want longer chapter threshold
# ===========================


def parse_chapters_v2(content: str) -> List[Tuple[int, str]]:
    """
    Parse chapters from content based on the clean format where chapters start with "Chapter X".

    Args:
        content (str): The full text content containing chapters

    Returns:
        List[Tuple[int, str]]: List of tuples containing (chapter_number, chapter_content)
    """
    chapters = []

    # Split content by lines to find chapter starts
    lines = content.split("\n")

    current_chapter_num = None
    current_chapter_content = []

    for line in lines:
        # Check if line starts with "Chapter X" pattern
        chapter_match = re.match(r"^Chapter (\d+)\s+(.*)$", line.strip())

        if chapter_match:
            # Save previous chapter if exists
            if current_chapter_num is not None:
                chapter_text = " ".join(current_chapter_content).strip()
                if chapter_text:  # Only add if there's content
                    chapters.append((current_chapter_num, chapter_text))

            # Start new chapter
            current_chapter_num = int(chapter_match.group(1))
            # Include the rest of the line after "Chapter X" as content
            rest_of_line = chapter_match.group(2).strip()
            current_chapter_content = [rest_of_line] if rest_of_line else []

        elif line.strip():  # Non-empty line that's not a chapter start
            if current_chapter_num is not None:
                current_chapter_content.append(line.strip())

    # Don't forget the last chapter
    if current_chapter_num is not None:
        chapter_text = " ".join(current_chapter_content).strip()
        if chapter_text:  # Only add if there's content
            chapters.append((current_chapter_num, chapter_text))

    return chapters


def count_characters(text: str) -> int:
    """
    Count characters in text, excluding excessive whitespace.

    Args:
        text (str): The text to count characters for

    Returns:
        int: Character count
    """
    # Remove excessive whitespace and newlines for accurate counting
    cleaned_text = re.sub(r"\s+", " ", text.strip())
    return len(cleaned_text)


def check_chapter_lengths(
    chapters: List[Tuple[int, str]],
    min_length: int = MIN_CHARACTER_LENGTH,
    verbose: bool = True,
) -> List[int]:
    """
    Check chapter lengths and identify short chapters.

    Args:
        chapters (List[Tuple[int, str]]): List of chapter tuples
        min_length (int): Minimum character length threshold
        verbose (bool): Whether to print detailed output

    Returns:
        List[int]: List of chapter numbers that are too short
    """
    short_chapters = []

    if verbose:
        print(f"Checking chapters for minimum length of {min_length} characters...")
        print("-" * 60)

    for chapter_num, content in chapters:
        char_count = count_characters(content)

        if char_count < min_length:
            short_chapters.append(chapter_num)
            if verbose:
                print(f"⚠️  CHAPTER {chapter_num}: {char_count} characters (TOO SHORT)")
        else:
            if verbose:
                print(f"✅ CHAPTER {chapter_num}: {char_count} characters")

    return short_chapters


def analyze_file(file_path: str, min_length: int = MIN_CHARACTER_LENGTH) -> None:
    """
    Analyze a file for chapter lengths.

    Args:
        file_path (str): Path to the file to analyze
        min_length (int): Minimum character length threshold
    """
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        print(f"Analyzing file: {file_path}")
        print("=" * 60)

        chapters = parse_chapters_v2(content)

        if not chapters:
            print("No chapters found in the file. Please check the format.")
            print(
                "Expected format: Lines starting with 'Chapter X' followed by content"
            )
            return

        print(f"Found {len(chapters)} chapters")
        print()

        short_chapters = check_chapter_lengths(chapters, min_length)

        print("\n" + "=" * 60)
        print("SUMMARY")
        print("=" * 60)

        if short_chapters:
            print(
                f"Found {len(short_chapters)} chapters with less than {min_length} characters:"
            )
            for chapter_num in short_chapters:
                print(f"  - Chapter {chapter_num}")
        else:
            print(f"All chapters have at least {min_length} characters.")

    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
    except Exception as e:
        print(f"Error reading file: {e}")


def analyze_content(content: str, min_length: int = MIN_CHARACTER_LENGTH) -> None:
    """
    Analyze content string for chapter lengths.

    Args:
        content (str): The content to analyze
        min_length (int): Minimum character length threshold
    """
    print("Analyzing provided content...")
    print("=" * 60)

    chapters = parse_chapters_v2(content)

    if not chapters:
        print("No chapters found in the content. Please check the format.")
        print("Expected format: Lines starting with 'Chapter X' followed by content")
        return

    print(f"Found {len(chapters)} chapters")
    print()

    short_chapters = check_chapter_lengths(chapters, min_length)

    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)

    if short_chapters:
        print(
            f"Found {len(short_chapters)} chapters with less than {min_length} characters:"
        )
        for chapter_num in short_chapters:
            print(f"  - Chapter {chapter_num}")
    else:
        print(f"All chapters have at least {min_length} characters.")


def analyze_all_files_in_clean_folder(
    min_length: int = MIN_CHARACTER_LENGTH,
    output_file: str = "clean_chapters_report_2500.txt",
) -> None:
    """
    Analyze all files in the 'clean-noveldrama-male' folder and log results to a file.

    Args:
        min_length (int): Minimum character length threshold
        output_file (str): Output file name for the report
    """
    clean_folder = "v2-noveldrama-male-cleanup"

    if not os.path.exists(clean_folder):
        print(f"Error: '{clean_folder}' folder not found.")
        return

    # Get all .txt files in the clean folder
    txt_files = [f for f in os.listdir(clean_folder) if f.endswith(".txt")]

    if not txt_files:
        print(f"No .txt files found in '{clean_folder}' folder.")
        return

    print(f"Found {len(txt_files)} files to analyze in '{clean_folder}' folder")
    print(f"Minimum character length threshold: {min_length}")
    print("=" * 80)

    results = {}
    total_files_processed = 0
    total_files_with_short_chapters = 0
    total_short_chapters = 0

    for filename in sorted(txt_files):
        file_path = os.path.join(clean_folder, filename)
        print(f"Processing: {filename}")

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                content = file.read()

            chapters = parse_chapters_v2(content)

            if not chapters:
                print(f"  ⚠️  No chapters found in {filename}")
                results[filename] = {"error": "No chapters found", "short_chapters": []}
                continue

            short_chapters = check_chapter_lengths(chapters, min_length, verbose=False)

            results[filename] = {
                "total_chapters": len(chapters),
                "short_chapters": short_chapters,
                "short_count": len(short_chapters),
            }

            total_files_processed += 1
            if short_chapters:
                total_files_with_short_chapters += 1
                total_short_chapters += len(short_chapters)
                print(
                    f"  ⚠️  Found {len(short_chapters)} short chapters out of {len(chapters)} total"
                )
            else:
                print(f"  ✅ All {len(chapters)} chapters are above threshold")

        except Exception as e:
            print(f"  ❌ Error processing {filename}: {e}")
            results[filename] = {"error": str(e), "short_chapters": []}

    # Write results to log file
    try:
        with open(output_file, "w", encoding="utf-8") as log_file:
            log_file.write(f"Clean Chapter Length Analysis Report (v2)\n")
            log_file.write(
                f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
            )
            log_file.write(f"Minimum character threshold: {min_length}\n")
            log_file.write(f"Total files processed: {total_files_processed}\n")
            log_file.write(
                f"Files with short chapters: {total_files_with_short_chapters}\n"
            )
            log_file.write(f"Total short chapters found: {total_short_chapters}\n")
            log_file.write("=" * 80 + "\n\n")

            # Write files with short chapters first
            log_file.write("FILES WITH SHORT CHAPTERS:\n")
            log_file.write("-" * 40 + "\n")

            files_with_issues = []
            for filename, data in results.items():
                if data.get("short_chapters") and len(data["short_chapters"]) > 0:
                    files_with_issues.append((filename, data))

            if files_with_issues:
                for filename, data in sorted(files_with_issues):
                    log_file.write(f"\nFile: {filename}\n")
                    log_file.write(f"Total chapters: {data['total_chapters']}\n")
                    log_file.write(
                        f"Short chapters ({len(data['short_chapters'])}): {', '.join(map(str, data['short_chapters']))}\n"
                    )
            else:
                log_file.write("No files with short chapters found.\n")

            # Write summary of all files
            log_file.write("\n" + "=" * 80 + "\n")
            log_file.write("ALL FILES SUMMARY:\n")
            log_file.write("-" * 20 + "\n")

            for filename, data in sorted(results.items()):
                if "error" in data:
                    log_file.write(f"{filename}: ERROR - {data['error']}\n")
                else:
                    status = (
                        "OK"
                        if not data["short_chapters"]
                        else f"{len(data['short_chapters'])} SHORT"
                    )
                    log_file.write(
                        f"{filename}: {data['total_chapters']} chapters, {status}\n"
                    )

        print(f"\n" + "=" * 80)
        print("ANALYSIS COMPLETE")
        print("=" * 80)
        print(f"Report saved to: {output_file}")
        print(f"Total files processed: {total_files_processed}")
        print(f"Files with short chapters: {total_files_with_short_chapters}")
        print(f"Total short chapters found: {total_short_chapters}")

    except Exception as e:
        print(f"Error writing report file: {e}")


def main():
    """Main function to run the chapter length checker v2."""
    print("Chapter Length Checker v2 (Clean Format)")
    print("=" * 60)

    if len(sys.argv) > 1:
        # Check for special command line arguments
        if sys.argv[1] == "--all" or sys.argv[1] == "-a":
            # Analyze all files in clean folder
            min_length = int(sys.argv[2]) if len(sys.argv) > 2 else MIN_CHARACTER_LENGTH
            output_file = (
                sys.argv[3] if len(sys.argv) > 3 else "clean_chapters_report.txt"
            )
            analyze_all_files_in_clean_folder(min_length, output_file)
        else:
            # File path provided as argument
            file_path = sys.argv[1]
            min_length = int(sys.argv[2]) if len(sys.argv) > 2 else MIN_CHARACTER_LENGTH
            analyze_file(file_path, min_length)
    else:
        # Interactive mode
        print("Choose an option:")
        print("1. Analyze a single file")
        print("2. Analyze content directly")
        print("3. Analyze all files in 'clean-noveldrama-male' folder")

        choice = input("\nEnter your choice (1, 2, or 3): ").strip()

        if choice == "1":
            file_path = input("Enter file path: ").strip()
            min_length_input = input(
                f"Enter minimum character length (default {MIN_CHARACTER_LENGTH}): "
            ).strip()
            min_length = (
                int(min_length_input) if min_length_input else MIN_CHARACTER_LENGTH
            )
            analyze_file(file_path, min_length)

        elif choice == "2":
            print(
                "\nPaste your content below (press Ctrl+D on Unix/Ctrl+Z on Windows when done):"
            )
            try:
                content = sys.stdin.read()
                min_length_input = input(
                    f"Enter minimum character length (default {MIN_CHARACTER_LENGTH}): "
                ).strip()
                min_length = (
                    int(min_length_input) if min_length_input else MIN_CHARACTER_LENGTH
                )
                analyze_content(content, min_length)
            except KeyboardInterrupt:
                print("\nOperation cancelled.")

        elif choice == "3":
            min_length_input = input(
                f"Enter minimum character length (default {MIN_CHARACTER_LENGTH}): "
            ).strip()
            min_length = (
                int(min_length_input) if min_length_input else MIN_CHARACTER_LENGTH
            )

            output_file_input = input(
                "Enter output file name (default 'clean_chapters_report.txt'): "
            ).strip()
            output_file = (
                output_file_input if output_file_input else "clean_chapters_report.txt"
            )

            analyze_all_files_in_clean_folder(min_length, output_file)

        else:
            print("Invalid choice. Please run the script again.")


if __name__ == "__main__":
    main()
