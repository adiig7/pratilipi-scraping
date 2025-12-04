import requests
import time
import json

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
    "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-35?subsite&#x3D;1"
  ]
}
]




# Thruuu API Configuration
THRUUU_API_URL = "https://thruuu-free-tools-server.herokuapp.com/extract-body-content"
THRUUU_HEADERS = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'en-US,en;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Content-Type': 'application/json',
    'DNT': '1',
    'Origin': 'https://thruuu.com',
    'Pragma': 'no-cache',
    'Referer': 'https://thruuu.com/',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'cross-site',
    'User-Agent': 'Mozilla/5.0 (Linux; Android 8.0.0; SM-G955U Build/R16NW) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Mobile Safari/537.36',
    'sec-ch-ua': '"Chromium";v="136", "Google Chrome";v="136", "Not.A/Brand";v="99"',
    'sec-ch-ua-mobile': '?1',
    'sec-ch-ua-platform': '"Android"'
}

def extract_chapter_text_api(chapter_url, timeout=30, max_retries=20):
    """Extract text using Thruuu API directly with requests and retry logic"""
    for attempt in range(max_retries):
        try:
            payload = {"url": chapter_url}
            
            response = requests.post(
                THRUUU_API_URL,
                headers=THRUUU_HEADERS,
                json=payload,
                timeout=timeout
            )
            
            if response.status_code == 200:
                data = response.json()
                content = data.get('content', '')
                if content and content.strip():
                    if attempt > 0:
                        print(f"    ✓ API succeeded on attempt {attempt + 1}")
                    return content.strip()
                else:
                    print(f"    API returned empty content for {chapter_url}")
                    if attempt < max_retries - 1:
                        print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                        time.sleep(2)  # Wait 2 seconds before retry
                        continue
                    return ""
            else:
                print(f"    API request failed with status {response.status_code}: {response.text[:100]}")
                if attempt < max_retries - 1:
                    print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                    time.sleep(2)  # Wait 2 seconds before retry
                    continue
                return ""
                
        except requests.exceptions.Timeout:
            print(f"    API request timed out for {chapter_url}")
            if attempt < max_retries - 1:
                print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                time.sleep(2)  # Wait 2 seconds before retry
                continue
            return ""
        except requests.exceptions.RequestException as e:
            print(f"    API request error for {chapter_url}: {str(e)}")
            if attempt < max_retries - 1:
                print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                time.sleep(2)  # Wait 2 seconds before retry
                continue
            return ""
        except json.JSONDecodeError as e:
            print(f"    Failed to parse API response for {chapter_url}: {str(e)}")
            if attempt < max_retries - 1:
                print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                time.sleep(2)  # Wait 2 seconds before retry
                continue
            return ""
        except Exception as e:
            print(f"    Unexpected error in API extraction for {chapter_url}: {str(e)}")
            if attempt < max_retries - 1:
                print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                time.sleep(2)  # Wait 2 seconds before retry
                continue
            return ""
    
    print(f"    All {max_retries} API attempts failed for {chapter_url}")
    return ""

def extract_chapter_text(chapter_url, chapter_num):
    """Extract text from a chapter using API only (no fallback)"""
    print(f"  Trying Thruuu API for chapter {chapter_num}")
    
    # Try API extraction only
    api_text = extract_chapter_text_api(chapter_url)
    if api_text.strip():
        print(f"  ✓ Thruuu API succeeded")
        return api_text, "API"
    
    print(f"  ✗ Extraction failed (API only, no fallback)")
    return "", "Failed"

def process_single_story(chapter_links, series_name):
    """Process a single story and return statistics (no Selenium)"""
    print(f"\n{'='*80}")
    print(f"📚 Starting extraction for: {series_name}")
    print(f"📖 Total chapters: {len(chapter_links)}")
    print(f"{'='*80}")
    
    print(f"Processing {len(chapter_links)} chapter links")
    
    # Create output filename based on series name
    output_file = f"{series_name.lower().replace(' ', '_').replace('-', '_')}_chapters.txt"
    
    # Create the file if it doesn't exist or clear it if it does
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(f"# {series_name} - Extracted Chapters\n\n")
    
    successful_extractions = 0
    failed_extractions = 0
    api_successes = 0
    failed_chapter_links = []
    
    for i, link in enumerate(chapter_links):
        # Calculate chapter number (starting from 1)
        chapter_num = 1 + i
        print(f"\nProcessing chapter {chapter_num} ({i+1}/{len(chapter_links)}): {link}")
        
        # Try extraction
        chapter_text, extraction_method = extract_chapter_text(link, chapter_num)
        
        with open(output_file, "a", encoding="utf-8") as f:
            f.write(f"\n\n{'='*50}\nCHAPTER {chapter_num}\n{'='*50}\n\n")
            if chapter_text.strip():
                f.write(chapter_text)
                successful_extractions += 1
                if extraction_method == "API":
                    api_successes += 1
            else:
                f.write(f"[ERROR: Could not extract content from {link} using API]")
                failed_extractions += 1
                failed_chapter_links.append(link)
        
        if chapter_text.strip():
            print(f"✓ Chapter {chapter_num} extracted successfully using {extraction_method}")
        else:
            print(f"✗ Chapter {chapter_num} - extraction failed")
        
        # Wait between chapters (only if not the last chapter)
        if i < len(chapter_links) - 1:
            time.sleep(1)  # Be nice to the servers
    
    # Return statistics for this story
    return {
        'series_name': series_name,
        'output_file': output_file,
        'total_chapters': len(chapter_links),
        'successful_extractions': successful_extractions,
        'failed_extractions': failed_extractions,
        'failed_chapter_links': failed_chapter_links,
        'api_successes': api_successes,
        'selenium_successes': 0,
        'success_rate': (successful_extractions/len(chapter_links)*100) if len(chapter_links) > 0 else 0,
        'api_efficiency': (api_successes/successful_extractions*100) if successful_extractions > 0 else 0
    }

def main():
    print(f"🚀 Starting Multi-Story Extraction")
    print(f"📚 Total stories to process: {len(STORIES)}")
    print(f"🔧 Primary method: Thruuu API (fast)")
    print(f"🔧 Fallback method: None (Selenium removed)")
    print("=" * 80)
    
    # No Selenium driver initialization
    
    # Process each story
    all_stats = []
    total_start_time = time.time()
    
    for story_index, story in enumerate(STORIES):
        series_name = story["series_name"]
        chapter_links = story["chapter_links"]
        
        story_start_time = time.time()
        
        try:
            # Process the story (no Selenium)
            stats = process_single_story(chapter_links, series_name)
            
            story_end_time = time.time()
            stats['processing_time'] = story_end_time - story_start_time
            all_stats.append(stats)
            
            print(f"\n✅ Completed {series_name}")
            print(f"⏱️  Processing time: {stats['processing_time']:.1f}s")
            print(f"📊 Success rate: {stats['success_rate']:.1f}%")
            if stats['failed_chapter_links']:
                failed_links_quoted = [f'"{link}"' for link in stats['failed_chapter_links']]
                print(f"   ✗ Failed chapters: {', '.join(failed_links_quoted)}")
            
        except Exception as e:
            print(f"\n❌ Error processing {series_name}: {str(e)}")
            continue
    
    total_end_time = time.time()
    total_processing_time = total_end_time - total_start_time
    
    # Print final summary
    print("\n" + "="*80)
    print("📋 FINAL SUMMARY")
    print("="*80)
    
    total_chapters_processed = sum([s['total_chapters'] for s in all_stats])
    total_successful = sum([s['successful_extractions'] for s in all_stats])
    total_failed = sum([s['failed_extractions'] for s in all_stats])
    total_api_successes = sum([s['api_successes'] for s in all_stats])
    total_selenium_successes = 0
    
    for stats in all_stats:
        print(f"📚 {stats['series_name']}:")
        print(f"   📁 Output: {stats['output_file']}")
        print(f"   📊 {stats['successful_extractions']}/{stats['total_chapters']} chapters ({stats['success_rate']:.1f}%)")
        if stats['failed_chapter_links']:
            failed_links_quoted = [f'"{link}"' for link in stats['failed_chapter_links']]
            print(f"   ❌ Failed chapters: {', '.join(failed_links_quoted)}")
        print(f"   🚀 API: {stats['api_successes']}, 🌐 Selenium: 0")
        print(f"   ⏱️  Time: {stats['processing_time']:.1f}s")
        print()
    
    print(f"🎯 Overall Statistics:")
    print(f"   📖 Total chapters processed: {total_chapters_processed}")
    print(f"   ✅ Successful extractions: {total_successful}")
    print(f"   ❌ Failed extractions: {total_failed}")
    print(f"   📈 Overall success rate: {(total_successful/total_chapters_processed*100):.1f}%")
    print(f"   🚀 API successes: {total_api_successes}")
    print(f"   🌐 Selenium successes: 0")
    print(f"   ⚡ API efficiency: {(total_api_successes/total_successful*100):.1f}%" if total_successful > 0 else "API efficiency: 0%")
    print(f"   ⏱️  Total processing time: {total_processing_time:.1f}s")

if __name__ == "__main__":
    main()