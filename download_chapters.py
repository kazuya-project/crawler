# download_chapters.py
"""
Script to download HTML content from a list of URLs (chapter_links_new.txt),
extract plain <p> tags (no class or style attributes), and save their text
into separate files.
"""

import os
import requests
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
from bs4 import BeautifulSoup

# Constants
LINKS_FILE = "chapter_links_new.txt"
OUTPUT_DIR = "chapter_texts"

def ensure_output_dir():
    """Create the output directory if it doesn't exist."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)

def load_links():
    """Read URLs from the links file, ignoring empty lines and whitespace."""
    with open(LINKS_FILE, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

def fetch_html(url):
    """Fetch HTML content for a given URL.

    Returns the raw HTML text or raises an exception on failure.
    """
    response = requests.get(url, timeout=15, verify=False)
    response.raise_for_status()
    return response.text

def extract_plain_paragraphs(html):
    """Extract text from <p> tags that have no `class` or `style` attributes.

    Returns a list of strings, each representing the text of a qualifying <p>.
    """
    soup = BeautifulSoup(html, "html.parser")
    paragraphs = []
    for p in soup.find_all("p"):
        if p.get("class") or p.get("style"):
            continue
        text = p.get_text(strip=True)
        if text:
            paragraphs.append(text)
    return paragraphs

def save_paragraphs(paragraphs, filename):
    """Save a list of paragraph texts to a file, one per line."""
    with open(filename, "w", encoding="utf-8") as f:
        for para in paragraphs:
            f.write(para + "\n\n")

def main():
    ensure_output_dir()
    links = load_links()
    for idx, url in enumerate(links, start=1):
        try:
            html = fetch_html(url)
            paragraphs = extract_plain_paragraphs(html)
            if not paragraphs:
                print(f"[Warning] No plain <p> tags found for {url}")
                continue
            # Derive a safe filename from the URL (use index to guarantee uniqueness)
            safe_name = f"chapter_{idx}.txt"
            out_path = os.path.join(OUTPUT_DIR, safe_name)
            save_paragraphs(paragraphs, out_path)
            print(f"[Info] Saved {len(paragraphs)} paragraphs to {out_path}")
        except Exception as e:
            print(f"[Error] Failed to process {url}: {e}")

if __name__ == "__main__":
    main()

"""
Task Progress Checklist
- [ ] Analyze requirements
- [ ] Set up necessary files
- [ ] Implement main functionality
- [ ] Handle edge cases
- [ ] Test the implementation
- [ ] Verify results
"""

## Pre-Task Verification (Coding Task)
# - [ ] Task classified: code-generation / non-trivial / general
# - [ ] Tracking level determined: full
# - [ ] `tasks/.tracking-temp.md` created with start timestamp
