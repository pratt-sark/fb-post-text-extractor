"""
Extract post text from Facebook HTML export files.

Usage:
    Put this script in the SAME folder as all your .html files, then run:
        python extract_fb_text.py

Output:
    Creates a subfolder called "extracted_text" containing one .txt file
    per post, named 1.txt, 2.txt, 3.txt, ... (serial numbers).

    A file called "index.csv" is also created in that subfolder mapping
    each serial number back to the original .html filename, so you can
    always trace a .txt back to its source post.
"""

import os
import sys
import csv
from bs4 import BeautifulSoup

INPUT_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(INPUT_DIR, "extracted_text")


def extract_text_from_html(filepath):
    """
    Facebook's export puts the actual post text in a table row that looks like:
        <td class="_a6_q">Text</td><td class="_a6_r">... the actual text ...</td>
    (the label cell's text is literally "Text").

    We search generically for any <td> whose text is exactly "Text" and then
    take the very next <td> in that row as the value. This is more robust
    than relying on specific CSS class names, since Facebook's class names
    are auto-generated and can change between exports.
    """
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        soup = BeautifulSoup(f.read(), "html.parser")

    post_text = None

    for row in soup.find_all("tr"):
        cells = row.find_all("td", recursive=False)
        for i, cell in enumerate(cells):
            label = cell.get_text(strip=True)
            if label == "Text" and i + 1 < len(cells):
                value_cell = cells[i + 1]
                # get_text with a separator preserves line breaks reasonably well
                post_text = value_cell.get_text(separator="\n")
                break
        if post_text is not None:
            break

    return post_text


def main():
    html_files = sorted(
        f for f in os.listdir(INPUT_DIR)
        if f.lower().endswith((".html", ".htm"))
    )

    if not html_files:
        print("No .html files found in this folder. "
              "Make sure this script sits alongside your Facebook HTML files.")
        sys.exit(1)

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    index_rows = []
    skipped = []

    for serial, filename in enumerate(html_files, start=1):
        filepath = os.path.join(INPUT_DIR, filename)
        try:
            text = extract_text_from_html(filepath)
        except Exception as e:
            print(f"  ! Error reading {filename}: {e}")
            skipped.append(filename)
            continue

        if text is None or not text.strip():
            print(f"  ! No 'Text' field found in {filename} (post may be photo/video only) - skipping")
            skipped.append(filename)
            continue

        out_path = os.path.join(OUTPUT_DIR, f"{serial}.txt")
        with open(out_path, "w", encoding="utf-8") as out_f:
            out_f.write(text.strip())

        index_rows.append((serial, filename))
        print(f"  ✓ {filename}  ->  {serial}.txt")

    # write index so you can trace .txt files back to original html
    index_path = os.path.join(OUTPUT_DIR, "index.csv")
    with open(index_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["serial_number", "original_filename"])
        writer.writerows(index_rows)

    print(f"\nDone. Extracted {len(index_rows)} post(s) into: {OUTPUT_DIR}")
    if skipped:
        print(f"Skipped {len(skipped)} file(s) with no text content (see messages above).")


if __name__ == "__main__":
    main()