#!/usr/bin/env python3
"""
Chapter Mismatch Checker
Checks if chapter numbers in headings match the first chapter number in the content.

Usage:
    python3 chapter_mismatch_checker.py <file_path> [-o output_file]        # Analyze single file
    python3 chapter_mismatch_checker.py --folder <folder_name> [-o output_file] # Analyze all files in folder
    python3 chapter_mismatch_checker.py -f <folder_name> [-o output_file]       # Same as --folder

Examples:
    python3 chapter_mismatch_checker.py testing/testing.txt -o results.txt
    python3 chapter_mismatch_checker.py --folder done -o all_mismatches.txt
    python3 chapter_mismatch_checker.py -f testing
"""

import re
import sys
import argparse
import os
from datetime import datetime


def extract_chapter_number_from_heading(line):
    """Extract chapter number from heading like 'CHAPTER 1', 'Chapter 1', or standalone 'Chapter 1'"""
    # Handle both "CHAPTER X" and "Chapter X" formats
    match = re.search(r"(?:CHAPTER|Chapter)\s+(\d+)", line, re.IGNORECASE)
    return int(match.group(1)) if match else None


def extract_first_chapter_number_from_content(content):
    """Extract the first chapter number from content like 'Chapter 1. Chapter 1.' or 'Chapter 1 In Erudia...'"""
    # First, try to find the pattern "Prev Chapter Next Chapter Chapter X" which is common in misc folder files
    # This pattern indicates the actual start of chapter content after web interface text
    prev_next_match = re.search(
        r"Prev Chapter Next Chapter Chapter\s+(\d+)", content, re.IGNORECASE
    )
    if prev_next_match:
        return int(prev_next_match.group(1))

    # Fallback: Look for the first occurrence of "Chapter {number}" in the content
    match = re.search(r"Chapter\s+(\d+)", content, re.IGNORECASE)
    return int(match.group(1)) if match else None


def detect_multi_chapter_content(content):
    """
    Detect if content contains multi-chapter ranges like 'Chapter 31-35' or 'Chapter 1-5'
    Returns: tuple (is_multi_chapter, range_info)
    """
    # For misc folder files, look for patterns after "Prev Chapter Next Chapter" to avoid false positives
    # from web interface text
    prev_next_pattern = r"Prev Chapter Next Chapter(.+)"
    prev_next_match = re.search(prev_next_pattern, content, re.IGNORECASE | re.DOTALL)

    # If we found the "Prev Chapter Next Chapter" pattern, search within that content
    # Otherwise, search the entire content (for backwards compatibility)
    search_content = prev_next_match.group(1) if prev_next_match else content

    # Look for patterns like "Chapter 31-35", "Chapter 1-5", etc.
    range_patterns = [
        r"Chapter\s+(\d+)-(\d+)",  # Chapter 31-35
        r"Chapter\s+(\d+)\s*-\s*(\d+)",  # Chapter 31 - 35 (with spaces)
        r"Chapter\s+(\d+)\s+to\s+(\d+)",  # Chapter 31 to 35
        r"Chapter\s+(\d+)\s*~\s*(\d+)",  # Chapter 31 ~ 35
    ]

    for pattern in range_patterns:
        match = re.search(pattern, search_content, re.IGNORECASE)
        if match:
            start_chapter = int(match.group(1))
            end_chapter = int(match.group(2))
            return True, f"{start_chapter}-{end_chapter}"

    return False, None


def parse_chapters(file_path):
    """Parse the file and extract chapters - handles both separator-based and direct chapter formats"""
    chapters = []
    current_chapter = None
    current_content = []

    with open(file_path, "r", encoding="utf-8") as file:
        lines = file.readlines()

    i = 0
    while i < len(lines):
        line = lines[i].strip()

        # Check if this line starts with "Chapter X" (direct format)
        if line.startswith("Chapter ") and re.match(r"Chapter\s+\d+", line):
            # If we were processing a previous chapter, save it
            if current_chapter is not None:
                chapters.append(
                    {
                        "heading": current_chapter,
                        "content": "".join(current_content).strip(),
                    }
                )

            # Start new chapter - use the line as heading and start collecting content
            current_chapter = line
            current_content = [lines[i]]  # Include the chapter line in content
            i += 1
            continue

        # Check if this line is a separator line (====) - for old format compatibility
        elif line and all(c == "=" for c in line):
            # Check if the next line is a chapter heading
            if i + 1 < len(lines):
                next_line = lines[i + 1].strip()
                if "CHAPTER" in next_line.upper():
                    # If we were processing a previous chapter, save it
                    if current_chapter is not None:
                        chapters.append(
                            {
                                "heading": current_chapter,
                                "content": "".join(current_content).strip(),
                            }
                        )

                    # Start new chapter
                    current_chapter = next_line
                    current_content = []

                    # Skip the current separator line, chapter heading, and next separator line
                    i += 1  # Skip to chapter heading
                    i += 1  # Skip to next line (should be separator)
                    if i < len(lines) and all(c == "=" for c in lines[i].strip()):
                        i += 1  # Skip the closing separator line
                    continue

        # Add content to current chapter
        if current_chapter is not None:
            current_content.append(lines[i])

        i += 1

    # Don't forget the last chapter
    if current_chapter is not None:
        chapters.append(
            {"heading": current_chapter, "content": "".join(current_content).strip()}
        )

    return chapters


def check_chapter_mismatches(file_path, output_file=None):
    """Main function to check for chapter mismatches"""

    def output(text):
        if output_file:
            output_file.write(text + "\n")
        else:
            print(text)

    output(f"Checking chapter mismatches in: {file_path}")
    output("=" * 60)

    try:
        chapters = parse_chapters(file_path)
        mismatches = []
        multi_chapters = []

        for chapter in chapters:
            heading_number = extract_chapter_number_from_heading(chapter["heading"])
            content_number = extract_first_chapter_number_from_content(
                chapter["content"]
            )

            # Check for multi-chapter content
            is_multi, range_info = detect_multi_chapter_content(chapter["content"])

            output(f"Chapter heading: {chapter['heading'].strip()}")
            output(f"  - Heading number: {heading_number}")

            if is_multi:
                output(
                    f"  - Content contains multi-chapter range: Chapter {range_info}"
                )
                output(f"  - 📚 MULTI-CHAPTER SECTION!")
                multi_chapters.append(
                    {
                        "heading": f"CHAPTER {heading_number}",
                        "range": range_info,
                        "heading_line": chapter["heading"].strip(),
                    }
                )
            else:
                output(f"  - Content starts with chapter: {content_number}")

                if heading_number != content_number:
                    mismatches.append(
                        {
                            "heading": f"CHAPTER {heading_number}",
                            "content_chapter": content_number,
                            "heading_line": chapter["heading"].strip(),
                        }
                    )
                    output(f"  - ❌ MISMATCH!")
                else:
                    output(f"  - ✅ Match")
            output("")

        # Report mismatches
        output("=" * 60)
        output("MISMATCH REPORT")
        output("=" * 60)

        if mismatches:
            output(f"Found {len(mismatches)} mismatch(es):")
            output("")
            for mismatch in mismatches:
                output(f"Chapter heading: {mismatch['heading']}")
                output(f"Content starts with: Chapter {mismatch['content_chapter']}")
                output("")
        else:
            output("✅ No mismatches found! All chapters are correctly numbered.")

        # Report multi-chapter sections
        if multi_chapters:
            output("=" * 60)
            output("MULTI-CHAPTER SECTIONS")
            output("=" * 60)
            output(f"Found {len(multi_chapters)} multi-chapter section(s):")
            output("")
            for multi in multi_chapters:
                output(f"Chapter heading: {multi['heading']}")
                output(f"Contains range: Chapter {multi['range']}")
                output("")

        return mismatches, multi_chapters

    except FileNotFoundError:
        output(f"Error: File '{file_path}' not found.")
        return None, None
    except Exception as e:
        output(f"Error: {str(e)}")
        return None, None


def analyze_all_files_in_folder(folder_path, output_file=None):
    """
    Analyze all text files in a folder for chapter mismatches.

    Args:
        folder_path (str): Path to the folder containing text files
        output_file (file object): Optional output file to write results to
    """

    def output(text):
        if output_file:
            output_file.write(text + "\n")
        else:
            print(text)

    if not os.path.exists(folder_path):
        output(f"Error: Folder '{folder_path}' not found.")
        return None

    # Get all .txt files in the folder
    txt_files = [f for f in os.listdir(folder_path) if f.endswith(".txt")]

    if not txt_files:
        output(f"No .txt files found in '{folder_path}' folder.")
        return None

    output(f"Chapter Mismatch Analysis Report")
    output(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    output(f"Analyzing {len(txt_files)} files in '{folder_path}' folder")
    output("=" * 80)

    all_results = {}
    total_files_processed = 0
    total_files_with_mismatches = 0
    total_files_with_multi_chapters = 0
    total_mismatches = 0
    total_multi_chapters = 0

    for filename in sorted(txt_files):
        file_path = os.path.join(folder_path, filename)
        output(f"\nProcessing: {filename}")
        output("-" * 60)

        try:
            chapters = parse_chapters(file_path)
            if not chapters:
                output(f"  ⚠️  No chapters found in {filename}")
                all_results[filename] = {
                    "error": "No chapters found",
                    "mismatches": [],
                    "multi_chapters": [],
                }
                continue

            mismatches = []
            multi_chapters = []

            # Process each chapter with detailed output
            for chapter in chapters:
                heading_number = extract_chapter_number_from_heading(chapter["heading"])
                content_number = extract_first_chapter_number_from_content(
                    chapter["content"]
                )

                # Check for multi-chapter content
                is_multi, range_info = detect_multi_chapter_content(chapter["content"])

                output(f"Chapter heading: {chapter['heading'].strip()}")
                output(f"  - Heading number: {heading_number}")

                if is_multi:
                    output(
                        f"  - Content contains multi-chapter range: Chapter {range_info}"
                    )
                    output(f"  - 📚 MULTI-CHAPTER SECTION!")
                    multi_chapters.append(
                        {
                            "heading": f"CHAPTER {heading_number}",
                            "range": range_info,
                            "heading_line": chapter["heading"].strip(),
                        }
                    )
                else:
                    output(f"  - Content starts with chapter: {content_number}")

                    if heading_number != content_number:
                        mismatches.append(
                            {
                                "heading": f"CHAPTER {heading_number}",
                                "content_chapter": content_number,
                                "heading_line": chapter["heading"].strip(),
                            }
                        )
                        output(f"  - ❌ MISMATCH!")
                    else:
                        output(f"  - ✅ Match")
                output("")

            all_results[filename] = {
                "total_chapters": len(chapters),
                "mismatches": mismatches,
                "multi_chapters": multi_chapters,
                "mismatch_count": len(mismatches),
                "multi_chapter_count": len(multi_chapters),
            }

            total_files_processed += 1
            if mismatches:
                total_files_with_mismatches += 1
                total_mismatches += len(mismatches)
            if multi_chapters:
                total_files_with_multi_chapters += 1
                total_multi_chapters += len(multi_chapters)

            # Story summary
            output(f"📖 STORY SUMMARY: {filename}")
            if mismatches and multi_chapters:
                output(
                    f"  ⚠️  Found {len(mismatches)} mismatches and {len(multi_chapters)} multi-chapter sections out of {len(chapters)} total chapters"
                )
            elif mismatches:
                output(
                    f"  ⚠️  Found {len(mismatches)} mismatches out of {len(chapters)} total chapters"
                )
            elif multi_chapters:
                output(
                    f"  📚 Found {len(multi_chapters)} multi-chapter sections out of {len(chapters)} total chapters"
                )
            else:
                output(
                    f"  ✅ All {len(chapters)} chapters match correctly - NO ISSUES!"
                )

        except Exception as e:
            output(f"  ❌ Error processing {filename}: {e}")
            all_results[filename] = {
                "error": str(e),
                "mismatches": [],
                "multi_chapters": [],
            }

        # Add some space between files for readability
        output("")

    # Write summary
    output("=" * 80)
    output("MISMATCH REPORT")
    output("=" * 80)

    files_with_mismatches = [
        (filename, data)
        for filename, data in all_results.items()
        if data.get("mismatches") and len(data["mismatches"]) > 0
    ]

    if files_with_mismatches:
        output(f"Found {len(files_with_mismatches)} file(s) with mismatches:")
        output("")
        for filename, data in sorted(files_with_mismatches):
            output(f"File: {filename}")
            output(f"  Total chapters: {data['total_chapters']}")
            output(f"  Mismatches found: {len(data['mismatches'])}")
            output("")
    else:
        output("✅ No files with chapter mismatches found!")

    # Write multi-chapter summary
    output("=" * 80)
    output("MULTI-CHAPTER SECTIONS REPORT")
    output("=" * 80)

    files_with_multi_chapters = [
        (filename, data)
        for filename, data in all_results.items()
        if data.get("multi_chapters") and len(data["multi_chapters"]) > 0
    ]

    if files_with_multi_chapters:
        output(
            f"Found {len(files_with_multi_chapters)} file(s) with multi-chapter sections:"
        )
        output("")
        for filename, data in sorted(files_with_multi_chapters):
            output(f"File: {filename}")
            output(f"  Total chapters: {data['total_chapters']}")
            output(f"  Multi-chapter sections: {len(data['multi_chapters'])}")
            output(f"  Ranges found:")
            for multi in data["multi_chapters"]:
                output(f"    - {multi['heading']} contains Chapter {multi['range']}")
            output("")
    else:
        output("✅ No files with multi-chapter sections found!")

    # Write final summary
    output("\n" + "=" * 80)
    output("FINAL SUMMARY")
    output("=" * 80)
    output(f"Total files processed: {total_files_processed}")
    output(f"Files with mismatches: {total_files_with_mismatches}")
    output(f"Files with multi-chapter sections: {total_files_with_multi_chapters}")
    output(f"Total mismatches found: {total_mismatches}")
    output(f"Total multi-chapter sections found: {total_multi_chapters}")

    if files_with_mismatches:
        output(f"\nFiles needing attention (mismatches):")
        for filename, data in sorted(files_with_mismatches):
            output(f"  - {filename}: {data['mismatch_count']} mismatches")

    if files_with_multi_chapters:
        output(f"\nFiles with combined chapters:")
        for filename, data in sorted(files_with_multi_chapters):
            output(
                f"  - {filename}: {data['multi_chapter_count']} multi-chapter sections"
            )

    return all_results


def main():
    parser = argparse.ArgumentParser(
        description="Check for chapter number mismatches in text files"
    )

    # Add arguments for file and folder analysis
    parser.add_argument("file_path", nargs="?", help="Path to the text file to check")
    parser.add_argument(
        "-f", "--folder", help="Path to folder containing text files to analyze"
    )

    parser.add_argument(
        "-o", "--output", help="Output file to save results to (optional)"
    )

    args = parser.parse_args()

    # Validate arguments
    if not args.file_path and not args.folder:
        parser.error("Either provide a file path or use --folder option")

    output_file = None
    if args.output:
        output_file = open(args.output, "w", encoding="utf-8")

    try:
        if args.folder:
            # Analyze all files in folder
            results = analyze_all_files_in_folder(args.folder, output_file)
            if results is not None:
                # Count total mismatches across all files
                total_mismatches = sum(
                    len(data.get("mismatches", [])) for data in results.values()
                )
                total_multi_chapters = sum(
                    len(data.get("multi_chapters", [])) for data in results.values()
                )
                sys.exit(
                    0 if total_mismatches == 0 and total_multi_chapters == 0 else 1
                )
            else:
                sys.exit(1)
        else:
            # Analyze single file
            mismatches, multi_chapters = check_chapter_mismatches(
                args.file_path, output_file
            )
            if mismatches is not None:
                sys.exit(
                    0 if len(mismatches) == 0 and len(multi_chapters or []) == 0 else 1
                )
            else:
                sys.exit(1)
    finally:
        if output_file:
            output_file.close()


if __name__ == "__main__":
    main()
