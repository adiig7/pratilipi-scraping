#!/usr/bin/env python3
"""
Text Cleaner Script for Novel Chapters

This script cleans up novel chapter files by:
1. Removing chapter headers with "Novel ... Chapter N Prev Chapter"
2. Removing navigation elements like "Tip: You can use left, right, A and D keyboard keys"
3. Removing excessive blank lines
4. Removing metadata lines
5. Preserving actual story content
6. Standardizing chapter formatting to "Chapter N"
"""

import os
import re
import argparse
from pathlib import Path


def extract_story_content(content):
    """
    Extract the actual story content by finding where it begins and ends.

    Args:
        content (str): Chapter content

    Returns:
        str: Just the story content
    """
    # Look for patterns that indicate story content vs navigation

    # First, try to find where the actual story starts
    # Story usually starts after chapter headers and navigation

    # Split into sentences or major chunks
    sentences = []
    current_sentence = ""

    for char in content:
        current_sentence += char
        if char in '.!?"' and len(current_sentence) > 30:
            sentences.append(current_sentence.strip())
            current_sentence = ""

    if current_sentence.strip():
        sentences.append(current_sentence.strip())

    story_sentences = []
    story_started = False

    for sentence in sentences:
        sentence_lower = sentence.lower()

        # Skip obvious navigation/website content
        if any(
            skip in sentence_lower
            for skip in [
                "show menu",
                "novel drama novel list",
                "latest release",
                "hot novel",
                "genre action",
                "options background",
                "font family",
                "font size",
                "line height",
                "full frame",
                "no line break",
                "login/signup",
                "prev chapter next chapter",
                "tip: you can use",
                "contact tos sitemap",
            ]
        ):
            continue

        # Look for sentences that seem like actual story content
        # Story content usually has dialogue, character names, actions
        if len(sentence) > 40 and (
            '"' in sentence  # Has dialogue
            or any(
                word in sentence_lower
                for word in [
                    "said",
                    "asked",
                    "replied",
                    "thought",
                    "looked",
                    "stepped",
                    "walked",
                    "stared",
                    "fell",
                    "pleaded",
                    "gazed",
                    "whirled",
                    "squat",
                    "picked",
                    "heard",
                    "defeated",
                    "fighting",
                    "howling",
                    "trembling",
                ]
            )
        ):  # Has action verbs
            story_started = True
            story_sentences.append(sentence)
        elif story_started and len(sentence) > 20:
            # Continue adding content if we've started the story
            # But stop if we hit obvious footer content
            if any(
                footer in sentence_lower
                for footer in [
                    "prev chapter next chapter",
                    "tip: you can use left, right",
                    "novel drama read light novel",
                    "contact tos sitemap donate",
                ]
            ):
                break
            story_sentences.append(sentence)

    return " ".join(story_sentences)


def remove_website_blocks(content):
    """
    Remove large blocks of website navigation and metadata content.

    Args:
        content (str): Raw content

    Returns:
        str: Content with website blocks removed
    """
    cleaned_content = content

    # Look for the specific pattern "Chapter X How Can This Happen" which marks the start of actual content
    chapter_content_pattern = r"Chapter \d+ How Can This Happen"
    match = re.search(chapter_content_pattern, cleaned_content, re.IGNORECASE)

    if match:
        # Start from this point
        cleaned_content = cleaned_content[match.start() :]
    else:
        # Fallback: Find "Prev Chapter Next Chapter" and remove everything before it
        prev_next_pattern = r"Prev Chapter Next Chapter"
        prev_match = re.search(prev_next_pattern, cleaned_content, re.IGNORECASE)

        if prev_match:
            # Get content after "Prev Chapter Next Chapter"
            content_after_nav = cleaned_content[prev_match.end() :]

            # Look for any chapter pattern
            chapter_pattern = r"Chapter \d+"
            chapter_match = re.search(chapter_pattern, content_after_nav)

            if chapter_match:
                cleaned_content = content_after_nav[chapter_match.start() :]
            else:
                cleaned_content = content_after_nav

    # Remove footer sections at the end
    end_patterns = [
        r"Prev Chapter Next Chapter.*$",
        r"Report chapter Comments.*$",
        r"Tip: You can use.*$",
        r"Novel Drama Read light novel.*$",
        r"Contact ToS Sitemap Donate.*$",
    ]

    for pattern in end_patterns:
        cleaned_content = re.sub(
            pattern, "", cleaned_content, flags=re.IGNORECASE | re.DOTALL
        )

    return cleaned_content.strip()


def clean_chapter_text(content):
    """
    Clean a single chapter's text content.

    Args:
        content (str): Raw chapter content

    Returns:
        str: Cleaned chapter content
    """
    # Skip the smart story extraction and go directly to website block removal
    # since the story extraction is not working reliably

    # Remove website blocks first
    content = remove_website_blocks(content)

    # Split into lines and clean line by line
    lines = content.split("\n")
    cleaned_lines = []

    for line in lines:
        line = line.strip()
        if not line:
            continue

        line_lower = line.lower()

        # Skip obvious navigation/metadata lines
        if any(
            skip in line_lower
            for skip in [
                "show menu",
                "novel drama novel list",
                "latest release",
                "hot novel",
                "genre action",
                "options background",
                "font family",
                "font size",
                "line height",
                "full frame",
                "no line break",
                "login/signup",
                "prev chapter next chapter",
                "tip: you can use",
                "contact tos sitemap",
                "report chapter comments",
                "read light novel",
                "daily updated",
                "free light novel online",
                "browse between chapters",
            ]
        ):
            continue

        # Skip very short lines that are likely navigation
        if len(line) < 15:
            continue

        # Skip lines that are just chapter titles without content
        if re.match(r"^(Chapter \d+|Son-In-Law Gets an Upgrade Chapter \d+)$", line):
            continue

        # Keep lines that seem like story content
        cleaned_lines.append(line)

    # Join with spaces instead of newlines for cleaner reading
    return " ".join(cleaned_lines)


def extract_and_clean_chapters(content):
    """
    Extract chapters from content and clean each one.

    Args:
        content (str): Full file content

    Returns:
        str: Cleaned content with properly formatted chapters
    """
    # Split content by chapter markers
    chapter_pattern = r"={40,}\s*CHAPTER\s+(\d+)\s*={40,}"
    chapters = re.split(chapter_pattern, content, flags=re.IGNORECASE)

    if len(chapters) < 3:  # No proper chapter divisions found
        # Try alternative chapter detection
        return clean_single_content(content)

    cleaned_content = []

    # Process chapters (skip first element which is content before first chapter)
    for i in range(1, len(chapters), 2):
        if i + 1 < len(chapters):
            chapter_num = chapters[i]
            chapter_content = chapters[i + 1]

            # Clean the chapter content
            cleaned_chapter = clean_chapter_text(chapter_content)

            if cleaned_chapter.strip():  # Only add non-empty chapters
                cleaned_content.append(f"Chapter {chapter_num} {cleaned_chapter}")

    return "\n\n".join(cleaned_content)


def clean_single_content(content):
    """
    Clean content that doesn't have clear chapter divisions.

    Args:
        content (str): Content to clean

    Returns:
        str: Cleaned content
    """
    # Remove title line if it starts with "# "
    lines = content.split("\n")
    start_idx = 0

    for i, line in enumerate(lines):
        if line.strip().startswith("#") and "Extracted Chapters" in line:
            start_idx = i + 1
            break

    # Join remaining content and clean it
    remaining_content = "\n".join(lines[start_idx:])
    return clean_chapter_text(remaining_content)


def clean_file(input_file_path, output_file_path=None):
    """
    Clean a single file.

    Args:
        input_file_path (str): Path to input file
        output_file_path (str): Path to output file (optional, defaults to v2-noveldrama-male-cleanup folder)

    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # Read the input file
        with open(input_file_path, "r", encoding="utf-8") as f:
            content = f.read()

        # Clean the content
        cleaned_content = extract_and_clean_chapters(content)

        # Determine output file path
        if output_file_path is None:
            # Default to v2-noveldrama-male-cleanup folder
            output_dir = Path("v2-noveldrama-male-cleanup")
            output_dir.mkdir(exist_ok=True)
            input_path = Path(input_file_path)
            output_file_path = output_dir / input_path.name

        # Write the cleaned content
        with open(output_file_path, "w", encoding="utf-8") as f:
            f.write(cleaned_content)

        print(f"✓ Cleaned: {input_file_path} -> {output_file_path}")
        return True

    except Exception as e:
        print(f"✗ Error cleaning {input_file_path}: {str(e)}")
        return False


def clean_directory(input_dir, output_dir=None):
    """
    Clean all .txt files in a directory.

    Args:
        input_dir (str): Input directory path
        output_dir (str): Output directory path (optional, defaults to 'v2-noveldrama-male-cleanup')

    Returns:
        int: Number of files successfully cleaned
    """
    input_path = Path(input_dir)

    if not input_path.exists():
        print(f"Error: Input directory '{input_dir}' does not exist.")
        return 0

    # Set up output directory - default to v2-noveldrama-male-cleanup
    if output_dir is None:
        output_path = Path("v2-noveldrama-male-cleanup")
    else:
        output_path = Path(output_dir)

    # Create output directory if it doesn't exist
    output_path.mkdir(exist_ok=True)

    # Find all .txt files
    txt_files = list(input_path.glob("*.txt"))

    if not txt_files:
        print(f"No .txt files found in '{input_dir}'")
        return 0

    print(f"Found {len(txt_files)} .txt files to clean")
    print(f"Output directory: {output_path}")
    print("=" * 60)

    successful_count = 0

    for txt_file in txt_files:
        # Use original filename without _clean suffix for cleaner output
        output_file = output_path / txt_file.name

        if clean_file(txt_file, output_file):
            successful_count += 1

    print("=" * 60)
    print(f"Successfully cleaned {successful_count}/{len(txt_files)} files")

    return successful_count


def main():
    """Main function to handle command line arguments."""
    parser = argparse.ArgumentParser(
        description="Clean novel chapter text files by removing metadata and navigation elements",
        epilog="Examples:\n"
        "  %(prog)s file.txt                    # Clean single file to v2-noveldrama-male-cleanup/\n"
        "  %(prog)s folder/                     # Clean all .txt files in folder to v2-noveldrama-male-cleanup/\n"
        "  %(prog)s file.txt -o clean.txt       # Clean single file to specific output\n"
        "  %(prog)s folder/ -o output_folder/   # Clean folder to specific output directory",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "input", help="Input file or directory path containing .txt files to clean"
    )

    parser.add_argument(
        "-o",
        "--output",
        help="Output file or directory path (optional, defaults to 'v2-noveldrama-male-cleanup' folder)",
    )

    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite input files instead of creating new ones",
    )

    args = parser.parse_args()

    input_path = Path(args.input)

    if not input_path.exists():
        print(f"Error: '{args.input}' does not exist.")
        return 1

    if input_path.is_file():
        # Clean single file
        if not input_path.name.endswith(".txt"):
            print(f"Error: '{args.input}' is not a .txt file.")
            return 1

        if args.overwrite:
            output_file = args.input
        else:
            output_file = args.output

        success = clean_file(args.input, output_file)
        return 0 if success else 1

    elif input_path.is_dir():
        # Clean directory
        if args.overwrite:
            print(
                "Warning: --overwrite flag ignored for directory input. Files will be saved to output directory."
            )

        output_dir = args.output
        successful_count = clean_directory(args.input, output_dir)
        return 0 if successful_count > 0 else 1

    else:
        print(f"Error: '{args.input}' is neither a file nor a directory.")
        return 1


if __name__ == "__main__":
    exit(main())
