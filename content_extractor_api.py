#!/usr/bin/env python3
"""
Content Extractor API v2.2 - Ultra-inclusive version that captures ALL content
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


def basic_clean_text(text):
    """Very basic text cleaning - only normalize whitespace"""
    if not text:
        return ""

    # Only normalize whitespace - don't remove any content
    text = re.sub(r"\s+", " ", text)
    text = text.strip()

    return text


def extract_main_content(soup, url):
    """Extract ALL content from BeautifulSoup object - ultra-inclusive"""

    # Only remove scripts, styles, and hidden elements - keep everything else
    for element in soup.find_all(["script", "style"]):
        element.decompose()

    # Remove hidden elements
    for element in soup.find_all(
        attrs={"style": re.compile(r"display\s*:\s*none", re.I)}
    ):
        element.decompose()

    # Special handling for noveldrama.org
    if "noveldrama.org" in url:
        return extract_noveldrama_content_ultra_inclusive(soup)

    # Generic extraction for other sites
    return extract_generic_content_ultra_inclusive(soup)


def extract_noveldrama_content_ultra_inclusive(soup):
    """Ultra-inclusive extraction for noveldrama.org - capture EVERYTHING"""

    # Strategy: Get ALL visible text from the page and let the user filter later

    # Find the main content container (but don't be restrictive)
    main_content = soup.find("body")
    if not main_content:
        main_content = soup

    # Get ALL text content, preserving order
    all_text_parts = []

    # Walk through all elements and collect their text
    for element in main_content.find_all(text=True):
        text = element.strip()
        if (
            text and len(text) > 1
        ):  # Only skip completely empty or single character texts
            # Don't filter anything - just clean whitespace
            cleaned_text = basic_clean_text(text)
            if cleaned_text:
                all_text_parts.append(cleaned_text)

    # Join all text parts
    if all_text_parts:
        combined_text = " ".join(all_text_parts)

        # Only very basic cleanup - normalize whitespace
        combined_text = re.sub(r"\s+", " ", combined_text)
        combined_text = combined_text.strip()

        return combined_text

    return ""


def extract_generic_content_ultra_inclusive(soup):
    """Ultra-inclusive generic content extraction"""

    # Find body or fall back to the entire document
    main_content = soup.find("body")
    if not main_content:
        main_content = soup

    # Get ALL text content
    all_text = main_content.get_text(separator=" ", strip=True)

    return basic_clean_text(all_text)


def extract_noveldrama_content_structured(soup):
    """Alternative method: Extract content in a more structured way for noveldrama"""

    content_parts = []

    # Method 1: Try to find main content containers
    main_containers = [
        soup.find("main"),
        soup.find("article"),
        soup.find(class_=re.compile(r"content", re.I)),
        soup.find(class_=re.compile(r"post", re.I)),
        soup.find(class_=re.compile(r"entry", re.I)),
        soup.find(class_=re.compile(r"chapter", re.I)),
        soup.find(id=re.compile(r"content", re.I)),
        soup.find("body"),
    ]

    for container in main_containers:
        if container:
            # Get all paragraphs and divs within this container
            text_elements = container.find_all(
                ["p", "div", "span", "h1", "h2", "h3", "h4", "h5", "h6"], recursive=True
            )

            for element in text_elements:
                text = element.get_text(strip=True)
                if text and len(text) > 5:  # Very low threshold
                    content_parts.append(basic_clean_text(text))

            break  # Use the first container we find

    # If no structured content found, fall back to getting all text
    if not content_parts:
        body = soup.find("body")
        if body:
            all_text = body.get_text(separator=" ", strip=True)
            return basic_clean_text(all_text)

    # Join all parts
    if content_parts:
        # Remove duplicates while preserving order
        seen = set()
        unique_parts = []
        for part in content_parts:
            if part not in seen and len(part) > 5:
                seen.add(part)
                unique_parts.append(part)

        combined_text = " ".join(unique_parts)
        return basic_clean_text(combined_text)

    return ""


@app.route("/health", methods=["GET"])
def health_check():
    """Health check endpoint"""
    return jsonify(
        {"status": "healthy", "message": "Content Extractor API v2.2 is running"}
    )


@app.route("/extract-body-content", methods=["POST"])
def extract_content():
    """Extract ALL content from a webpage - ultra-inclusive"""
    try:
        # Get URL from request
        data = request.get_json()
        if not data or "url" not in data:
            return jsonify({"error": "URL parameter is required"}), 400

        url = data["url"]

        # Get extraction method preference (default to ultra-inclusive)
        method = data.get("method", "ultra_inclusive")  # or "structured"

        # Validate URL
        parsed_url = urlparse(url)
        if not parsed_url.scheme or not parsed_url.netloc:
            return jsonify({"error": "Invalid URL format"}), 400

        logger.info(f"Extracting content from: {url} using method: {method}")

        # Fetch webpage
        try:
            response = requests.get(url, headers=HEADERS, timeout=30)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to fetch URL {url}: {str(e)}")
            return jsonify({"error": f"Failed to fetch webpage: {str(e)}"}), 500

        # Parse HTML
        soup = BeautifulSoup(response.content, "html.parser")

        # Extract content based on method
        if method == "structured" and "noveldrama.org" in url:
            content = extract_noveldrama_content_structured(soup)
        else:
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
                "method": method,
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


@app.route("/extract-structured", methods=["POST"])
def extract_content_structured_endpoint():
    """Extract content using structured method"""
    try:
        data = request.get_json()
        if data:
            data["method"] = "structured"
        return extract_content()
    except:
        return extract_content()


@app.route("/", methods=["GET"])
def index():
    """Root endpoint with API information"""
    return jsonify(
        {
            "name": "Content Extractor API v2.2",
            "version": "2.2.0",
            "description": "Extract ALL content from webpages - ultra-inclusive version",
            "endpoints": {
                "/health": "Health check",
                "/extract-body-content": "Extract content from webpage (POST with JSON: {'url': 'https://example.com', 'method': 'ultra_inclusive|structured'})",
                "/extract": "Alternative extract endpoint",
                "/extract-structured": "Extract using structured method",
            },
            "methods": {
                "ultra_inclusive": "Captures ALL visible text from the page (default)",
                "structured": "Attempts to extract content in a more organized way",
            },
        }
    )


if __name__ == "__main__":
    import os

    port = int(os.environ.get("PORT", 5002))

    print("🚀 Starting Content Extractor API v2.2 - ULTRA INCLUSIVE")
    print(f"📡 API will be available at: http://localhost:{port}")
    print(f"🔍 Health check: http://localhost:{port}/health")
    print(f"📝 Extract content: POST to http://localhost:{port}/extract-body-content")
    print(f"📝 Extract structured: POST to http://localhost:{port}/extract-structured")
    print("🎯 This version captures ALL content - filter later as needed!")
    print(
        f"   Example: curl -X POST http://localhost:{port}/extract-body-content -H 'Content-Type: application/json' -d '{{\"url\": \"https://example.com\"}}'"
    )
    print("=" * 80)

    app.run(debug=False, host="0.0.0.0", port=port)
