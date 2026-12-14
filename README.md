# ML & Pandas Fieldbook

A book-style, static website built from the two Machine Learning course snippet collections.

## Read the book
Open [index.html](index.html) for the clickable table of contents. Each chapter has short notes, a code example, a chapter sidebar, and previous/next navigation.

## Chapters
1. Importing Pandas
2. Opening a local CSV file
3. Opening a CSV file from a URL
4. The sep parameter
5. The index_col parameter
6. The header parameter
7. The usecols parameter
8. The squeeze parameter (legacy syntax)
9. The nrows parameter
10. The encoding parameter
11. Skipping malformed lines
12. The dtype parameter
13. Parsing dates
14. Custom function: renaming a team value
15. The converters parameter
16. The na_values parameter
17. Loading a large dataset in chunks

## Repository layout
- `index.html` — clickable index
- `topic-XX.html` — individual chapter pages
- `style.css` — book styling
- `snippets/` — standalone Python examples

## Setup
The book is static HTML/CSS and requires no build step. For the Python snippets:

```bash
python -m pip install pandas requests
```

CSV datasets referenced by examples are not included. Put each dataset in your working directory or update the path in its snippet.

## Compatibility notes
- The legacy `squeeze=True` option is replaced by selecting the single column from the DataFrame.
- The legacy `error_bad_lines=False` option is replaced by `on_bad_lines="skip"`.
- Skipping malformed rows can silently discard records; validate the source file when possible.
