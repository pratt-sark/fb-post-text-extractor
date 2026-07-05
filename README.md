# Facebook Post Text Extractor

If you've exported your Facebook data, each post shows up as its own `.html` file. This little script goes through all those files and pulls out just the post text (works with any language, including regional scripts) and saves each one as a clean, separate `.txt` file.

No more opening each HTML file and copy-pasting text by hand.

## What you need

- Python 3
- One extra library called `beautifulsoup4`, which helps read HTML files. Install it by running:

```
pip install beautifulsoup4
```

## How to use it

1. Put `extract_fb_text.py` in the same folder as all your Facebook `.html` post files.
2. Open a terminal in that folder and run:

```
python extract_fb_text.py
```

3. That's it. A new folder called `extracted_text` will appear, containing:
   - `1.txt`, `2.txt`, `3.txt`, ... — one text file per post
   - `index.csv` — a small file that tells you which number matches which original `.html` file, in case you need to trace it back

## A couple of things to know

- If a post has no text (like a photo-only post with no caption), it'll be skipped, and the script will tell you which ones it skipped.
- The original `.html` files are never changed or deleted — the script only reads them.

## Why this exists

Facebook's exported HTML files are full of extra code (styling, layout, etc.) that has nothing to do with what you actually wrote. This script cuts through all that clutter and keeps just the words.

## More Context

If you are a creator who mainly focuses on writing (text) like long posts, stories, updates, thoughts you've put into words over the years, your Facebook account holds more of your work than you might realize.

Accounts get hacked. Platforms change their rules overnight. Sometimes you just decide to walk away and take a break, or leave for good. In any of these cases, Facebook lets you download all your data before you go. The good news is your writing is in there. The bad news is it's buried inside hundreds of clunky HTML files, each one wrapped in layers of code meant for a browser to render, not for a human to read.

So you end up with a folder full of files you can't really use and the words you wrote are trapped inside formatting you don't need.

This script exists to fix that one problem: pull your actual writing out of that mess and give it back to you as plain, readable text files. No styling, no clutter, no scrolling through code to find your own sentences. Just your words, saved the way they should have been in the first place, so you can keep them, back them up, move them somewhere else, or simply read them again without needing Facebook at all.
