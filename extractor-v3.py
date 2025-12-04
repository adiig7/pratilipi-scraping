#!/usr/bin/env python3
"""
Content Extractor API v2 - Improved version with better content extraction
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
from bs4 import BeautifulSoup
import re
import time
from urllib.parse import urljoin, urlparse
import logging

app = Flask(__name__)
CORS(app)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Request headers to mimic a real browser
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
    "Accept-Encoding": "gzip, deflate",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "none",
    "Cache-Control": "max-age=0",
}


def clean_text(text):
    """Clean and normalize text content"""
    if not text:
        return ""

    # Remove extra whitespace and normalize
    text = re.sub(r"\s+", " ", text)
    text = text.strip()

    # Remove common unwanted patterns
    text = re.sub(r"Advertisement.*?(?=\n|\.|$)", "", text, flags=re.IGNORECASE)
    text = re.sub(r"Click here.*?(?=\n|\.|$)", "", text, flags=re.IGNORECASE)
    text = re.sub(r"Read more.*?(?=\n|\.|$)", "", text, flags=re.IGNORECASE)
    text = re.sub(r"Find single.*?(?=\n|\.|$)", "", text, flags=re.IGNORECASE)
    text = re.sub(r"Browse photos.*?(?=\n|\.|$)", "", text, flags=re.IGNORECASE)

    return text


def extract_main_content(soup, url):
    """Extract main content from BeautifulSoup object - improved version"""

    # Remove unwanted elements
    for element in soup.find_all(
        ["script", "style", "nav", "header", "footer", "aside", "form", "iframe"]
    ):
        element.decompose()

    # Remove ad elements more selectively
    ad_selectors = [
        '[class*="ad"]',
        '[class*="advertisement"]',
        '[class*="banner"]',
        '[id*="ad"]',
        '[id*="advertisement"]',
        ".sidebar",
        ".navigation",
        ".menu",
        ".social",
        ".share",
        ".comment",
        ".related",
    ]

    for selector in ad_selectors:
        try:
            for element in soup.select(selector):
                # Be more careful - only remove if it's clearly an ad
                text = element.get_text(strip=True).lower()
                if any(
                    ad_word in text
                    for ad_word in [
                        "advertisement",
                        "click here",
                        "browse photos",
                        "find single",
                    ]
                ):
                    element.decompose()
        except:
            continue

    # Special handling for noveldrama.org
    if "noveldrama.org" in url:
        return extract_noveldrama_content(soup)

    # Generic extraction for other sites
    return extract_generic_content(soup)


def extract_noveldrama_content(soup):
    """Specialized extraction for noveldrama.org"""

    # Find the main content container
    main_container = None
    main_selectors = [
        "main",
        "article",
        "div.content",
        "div.post-content",
        "div.entry-content",
    ]

    for selector in main_selectors:
        try:
            element = soup.select_one(selector)
            if element:
                main_container = element
                break
        except:
            continue

    if not main_container:
        # Fallback to body
        main_container = soup.find("body")

    if not main_container:
        return ""

    # Extract content more intelligently
    content_parts = []

    # Look for all text-containing elements
    text_elements = main_container.find_all(["p", "div", "span"], recursive=True)

    for element in text_elements:
        # Skip elements that are clearly ads or navigation
        if element.get("class"):
            classes = " ".join(element.get("class", [])).lower()
            if any(
                unwanted in classes
                for unwanted in [
                    "ad",
                    "advertisement",
                    "navigation",
                    "menu",
                    "share",
                    "social",
                    "sidebar",
                ]
            ):
                continue

        # Get text from this element
        text = element.get_text(strip=True)

        # Only keep substantial text
        if text and len(text) > 15:
            # Skip obvious ad/navigation text
            text_lower = text.lower()
            if not any(
                skip in text_lower
                for skip in [
                    "advertisement",
                    "click here",
                    "read more",
                    "browse photos",
                    "find single",
                    "next chapter",
                    "previous chapter",
                    "home",
                    "menu",
                    "share",
                    "follow",
                    "subscribe",
                    "comment",
                    "report chapter",
                ]
            ):
                # Clean and add to content parts
                clean_text_part = clean_text(text)
                if clean_text_part and len(clean_text_part) > 15:
                    content_parts.append(clean_text_part)

    # Remove duplicates while preserving order
    seen = set()
    unique_parts = []
    for part in content_parts:
        if part not in seen:
            seen.add(part)
            unique_parts.append(part)

    # Join the content parts
    if unique_parts:
        # Join with spaces and clean up
        combined_text = " ".join(unique_parts)
        # Final cleaning
        combined_text = re.sub(r"\s+", " ", combined_text)
        combined_text = combined_text.strip()

        # Remove chapter navigation at the end
        combined_text = re.sub(
            r"Tip: You can use.*?chapters\.$", "", combined_text, flags=re.IGNORECASE
        )
        combined_text = re.sub(
            r"noveldrama Report chapter.*?$", "", combined_text, flags=re.IGNORECASE
        )

        return combined_text

    return ""


def extract_generic_content(soup):
    """Generic content extraction for other sites"""

    # Try common content containers
    selectors = [
        "article",
        "main",
        '[role="main"]',
        "div.content",
        "div.post-content",
        "div.entry-content",
        "div.article-content",
        "div.story-content",
        "div.chapter-content",
        "div#content",
        "div.main-content",
    ]

    for selector in selectors:
        try:
            element = soup.select_one(selector)
            if element:
                text = element.get_text(separator=" ", strip=True)
                return clean_text(text)
        except:
            continue

    # Fallback: return body text
    body = soup.find("body")
    if body:
        text = body.get_text(separator=" ", strip=True)
        return clean_text(text)

    return ""


@app.route("/health", methods=["GET"])
def health_check():
    """Health check endpoint"""
    return jsonify(
        {"status": "healthy", "message": "Content Extractor API v2 is running"}
    )


@app.route("/extract-body-content", methods=["POST"])
def extract_content():
    """Extract main content from a webpage"""
    try:
        # Get URL from request
        data = request.get_json()
        if not data or "url" not in data:
            return jsonify({"error": "URL parameter is required"}), 400

        url = data["url"]

        # Validate URL
        parsed_url = urlparse(url)
        if not parsed_url.scheme or not parsed_url.netloc:
            return jsonify({"error": "Invalid URL format"}), 400

        logger.info(f"Extracting content from: {url}")

        # Fetch webpage
        try:
            response = requests.get(url, headers=HEADERS, timeout=30)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to fetch URL {url}: {str(e)}")
            return jsonify({"error": f"Failed to fetch webpage: {str(e)}"}), 500

        # Parse HTML
        soup = BeautifulSoup(response.content, "html.parser")

        # Extract main content
        content = extract_main_content(soup, url)

        if not content.strip():
            return (
                jsonify({"error": "No content could be extracted from the webpage"}),
                404,
            )

        logger.info(f"Successfully extracted {len(content)} characters from {url}")

        return jsonify(
            {
                "content": content,
                "url": url,
                "length": len(content),
                "status": "success",
            }
        )

    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return jsonify({"error": f"Internal server error: {str(e)}"}), 500


@app.route("/extract", methods=["POST"])
def extract_content_alt():
    """Alternative endpoint for content extraction"""
    return extract_content()


@app.route("/", methods=["GET"])
def index():
    """Root endpoint with API information"""
    return jsonify(
        {
            "name": "Content Extractor API v2",
            "version": "2.0.0",
            "description": "Extract main content from webpages - improved version",
            "endpoints": {
                "/health": "Health check",
                "/extract-body-content": "Extract content from webpage (POST with JSON: {'url': 'https://example.com'})",
                "/extract": "Alternative extract endpoint",
            },
        }
    )


if __name__ == "__main__":
    print("🚀 Starting Content Extractor API v2")
    print("📡 API will be available at: http://localhost:5003")
    print("🔍 Health check: http://localhost:5003/health")
    print("📝 Extract content: POST to http://localhost:5003/extract-body-content")
    print(
        "   Example: curl -X POST http://localhost:5003/extract-body-content -H 'Content-Type: application/json' -d '{\"url\": \"https://example.com\"}'"
    )
    print("=" * 80)

    app.run(debug=True, host="0.0.0.0", port=5003)
