#!/usr/bin/env python3
"""Refreshes the README's live graphics. Run by .github/workflows/readme-graphics.yml.

  assets/languages.svg     share of code by language across your repositories (GitHub API)
  assets/strip-photos.svg  up to three photos from assets/photos/ on a strip of film

README.md is rewritten only between the <!-- languages:... --> and <!-- photos:... --> markers.
Run locally with --sample to preview with made-up numbers (nothing is fetched or rewritten).
"""
import base64, datetime, glob, io, json, math, os, re, sys, urllib.request

# ---------------------------------------------------------------- settings
USER = os.environ.get("GH_USER", "AtharvVatsal")
TOP_N = 6                    # languages shown by name; the rest fold into "Other"
EXCLUDE_LANGS = set()        # e.g. {"Jupyter Notebook", "HTML"} if they drown out the rest
EXCLUDE_REPOS = {USER}       # this profile repository isn't counted
INCLUDE_FORKS = False
PHOTO_DIR = "assets/photos"  # drop up to three .jpg/.png/.webp files here (sorted by name)
PHOTO_ALT = "Three of my photographs on a strip of film."  # first line of assets/photos/alt.txt wins
LINK = "https://atharvvatsal.com"

# ---------------------------------------------------------------- palette (matches the other SVGs)
DUSK, BASE, FRAME, LINE = "#142036", "#0E1728", "#1A2A47", "#2C3E63"
HAZE, FROST = "#8C9BB5", "#E6ECF5"

# GNU Unifont glyphs (ASCII), as pixel runs: char -> (path, advance)
GLYPHS = {
    ' ': ('', 8),
    '!': ('M4 -10h1v1h-1zM4 -9h1v1h-1zM4 -8h1v1h-1zM4 -7h1v1h-1zM4 -6h1v1h-1zM4 -5h1v1h-1zM4 -4h1v1h-1zM4 -2h1v1h-1zM4 -1h1v1h-1z', 8),
    '"': ('M2 -12h1v1h-1zM6 -12h1v1h-1zM2 -11h1v1h-1zM6 -11h1v1h-1zM2 -10h1v1h-1zM6 -10h1v1h-1zM2 -9h1v1h-1zM6 -9h1v1h-1z', 8),
    '#': ('M3 -10h1v1h-1zM6 -10h1v1h-1zM3 -9h1v1h-1zM6 -9h1v1h-1zM3 -8h1v1h-1zM6 -8h1v1h-1zM1 -7h6v1h-6zM2 -6h1v1h-1zM5 -6h1v1h-1zM2 -5h1v1h-1zM5 -5h1v1h-1zM1 -4h6v1h-6zM1 -3h1v1h-1zM4 -3h1v1h-1zM1 -2h1v1h-1zM4 -2h1v1h-1zM1 -1h1v1h-1zM4 -1h1v1h-1z', 8),
    '$': ('M4 -10h1v1h-1zM2 -9h5v1h-5zM1 -8h1v1h-1zM4 -8h1v1h-1zM7 -8h1v1h-1zM1 -7h1v1h-1zM4 -7h1v1h-1zM2 -6h3v1h-3zM4 -5h3v1h-3zM4 -4h1v1h-1zM7 -4h1v1h-1zM1 -3h1v1h-1zM4 -3h1v1h-1zM7 -3h1v1h-1zM2 -2h5v1h-5zM4 -1h1v1h-1z', 8),
    '%': ('M2 -10h2v1h-2zM7 -10h1v1h-1zM1 -9h1v1h-1zM4 -9h1v1h-1zM6 -9h1v1h-1zM1 -8h1v1h-1zM4 -8h1v1h-1zM6 -8h1v1h-1zM2 -7h2v1h-2zM5 -7h1v1h-1zM4 -6h1v1h-1zM4 -5h1v1h-1zM3 -4h1v1h-1zM5 -4h2v1h-2zM2 -3h1v1h-1zM4 -3h1v1h-1zM7 -3h1v1h-1zM2 -2h1v1h-1zM4 -2h1v1h-1zM7 -2h1v1h-1zM1 -1h1v1h-1zM5 -1h2v1h-2z', 8),
    '&': ('M3 -10h3v1h-3zM2 -9h1v1h-1zM6 -9h1v1h-1zM2 -8h1v1h-1zM6 -8h1v1h-1zM3 -7h1v1h-1zM5 -7h1v1h-1zM3 -6h2v1h-2zM2 -5h1v1h-1zM4 -5h1v1h-1zM7 -5h1v1h-1zM1 -4h1v1h-1zM5 -4h1v1h-1zM7 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM5 -2h2v1h-2zM2 -1h3v1h-3zM7 -1h1v1h-1z', 8),
    "'": ('M4 -12h1v1h-1zM4 -11h1v1h-1zM4 -10h1v1h-1zM4 -9h1v1h-1z', 8),
    '(': ('M5 -11h1v1h-1zM4 -10h1v1h-1zM4 -9h1v1h-1zM3 -8h1v1h-1zM3 -7h1v1h-1zM3 -6h1v1h-1zM3 -5h1v1h-1zM3 -4h1v1h-1zM3 -3h1v1h-1zM4 -2h1v1h-1zM4 -1h1v1h-1zM5 0h1v1h-1z', 8),
    ')': ('M2 -11h1v1h-1zM3 -10h1v1h-1zM3 -9h1v1h-1zM4 -8h1v1h-1zM4 -7h1v1h-1zM4 -6h1v1h-1zM4 -5h1v1h-1zM4 -4h1v1h-1zM4 -3h1v1h-1zM3 -2h1v1h-1zM3 -1h1v1h-1zM2 0h1v1h-1z', 8),
    '*': ('M4 -8h1v1h-1zM1 -7h1v1h-1zM4 -7h1v1h-1zM7 -7h1v1h-1zM2 -6h1v1h-1zM4 -6h1v1h-1zM6 -6h1v1h-1zM3 -5h3v1h-3zM2 -4h1v1h-1zM4 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM4 -3h1v1h-1zM7 -3h1v1h-1zM4 -2h1v1h-1z', 8),
    '+': ('M4 -8h1v1h-1zM4 -7h1v1h-1zM4 -6h1v1h-1zM1 -5h7v1h-7zM4 -4h1v1h-1zM4 -3h1v1h-1zM4 -2h1v1h-1z', 8),
    ',': ('M3 -2h2v1h-2zM4 -1h1v1h-1zM4 0h1v1h-1zM3 1h1v1h-1z', 8),
    '-': ('M2 -5h4v1h-4z', 8),
    '.': ('M3 -2h2v1h-2zM3 -1h2v1h-2z', 8),
    '/': ('M6 -10h1v1h-1zM6 -9h1v1h-1zM5 -8h1v1h-1zM4 -7h1v1h-1zM4 -6h1v1h-1zM3 -5h1v1h-1zM3 -4h1v1h-1zM2 -3h1v1h-1zM1 -2h1v1h-1zM1 -1h1v1h-1z', 8),
    '0': ('M3 -10h2v1h-2zM2 -9h1v1h-1zM5 -9h1v1h-1zM1 -8h1v1h-1zM6 -8h1v1h-1zM1 -7h1v1h-1zM5 -7h2v1h-2zM1 -6h1v1h-1zM4 -6h1v1h-1zM6 -6h1v1h-1zM1 -5h1v1h-1zM3 -5h1v1h-1zM6 -5h1v1h-1zM1 -4h2v1h-2zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM2 -2h1v1h-1zM5 -2h1v1h-1zM3 -1h2v1h-2z', 8),
    '1': ('M4 -10h1v1h-1zM3 -9h2v1h-2zM2 -8h1v1h-1zM4 -8h1v1h-1zM4 -7h1v1h-1zM4 -6h1v1h-1zM4 -5h1v1h-1zM4 -4h1v1h-1zM4 -3h1v1h-1zM4 -2h1v1h-1zM2 -1h5v1h-5z', 8),
    '2': ('M2 -10h4v1h-4zM1 -9h1v1h-1zM6 -9h1v1h-1zM1 -8h1v1h-1zM6 -8h1v1h-1zM6 -7h1v1h-1zM4 -6h2v1h-2zM3 -5h1v1h-1zM2 -4h1v1h-1zM1 -3h1v1h-1zM1 -2h1v1h-1zM1 -1h6v1h-6z', 8),
    '3': ('M2 -10h4v1h-4zM1 -9h1v1h-1zM6 -9h1v1h-1zM1 -8h1v1h-1zM6 -8h1v1h-1zM6 -7h1v1h-1zM3 -6h3v1h-3zM6 -5h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM6 -2h1v1h-1zM2 -1h4v1h-4z', 8),
    '4': ('M5 -10h1v1h-1zM4 -9h2v1h-2zM3 -8h1v1h-1zM5 -8h1v1h-1zM2 -7h1v1h-1zM5 -7h1v1h-1zM1 -6h1v1h-1zM5 -6h1v1h-1zM1 -5h1v1h-1zM5 -5h1v1h-1zM1 -4h6v1h-6zM5 -3h1v1h-1zM5 -2h1v1h-1zM5 -1h1v1h-1z', 8),
    '5': ('M1 -10h6v1h-6zM1 -9h1v1h-1zM1 -8h1v1h-1zM1 -7h1v1h-1zM1 -6h5v1h-5zM6 -5h1v1h-1zM6 -4h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM6 -2h1v1h-1zM2 -1h4v1h-4z', 8),
    '6': ('M3 -10h3v1h-3zM2 -9h1v1h-1zM1 -8h1v1h-1zM1 -7h1v1h-1zM1 -6h5v1h-5zM1 -5h1v1h-1zM6 -5h1v1h-1zM1 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM6 -2h1v1h-1zM2 -1h4v1h-4z', 8),
    '7': ('M1 -10h6v1h-6zM6 -9h1v1h-1zM6 -8h1v1h-1zM5 -7h1v1h-1zM5 -6h1v1h-1zM5 -5h1v1h-1zM4 -4h1v1h-1zM4 -3h1v1h-1zM4 -2h1v1h-1zM4 -1h1v1h-1z', 8),
    '8': ('M2 -10h4v1h-4zM1 -9h1v1h-1zM6 -9h1v1h-1zM1 -8h1v1h-1zM6 -8h1v1h-1zM1 -7h1v1h-1zM6 -7h1v1h-1zM2 -6h4v1h-4zM1 -5h1v1h-1zM6 -5h1v1h-1zM1 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM6 -2h1v1h-1zM2 -1h4v1h-4z', 8),
    '9': ('M2 -10h4v1h-4zM1 -9h1v1h-1zM6 -9h1v1h-1zM1 -8h1v1h-1zM6 -8h1v1h-1zM1 -7h1v1h-1zM6 -7h1v1h-1zM2 -6h5v1h-5zM6 -5h1v1h-1zM6 -4h1v1h-1zM6 -3h1v1h-1zM5 -2h1v1h-1zM2 -1h3v1h-3z', 8),
    ':': ('M3 -8h2v1h-2zM3 -7h2v1h-2zM3 -3h2v1h-2zM3 -2h2v1h-2z', 8),
    ';': ('M3 -8h2v1h-2zM3 -7h2v1h-2zM3 -3h2v1h-2zM4 -2h1v1h-1zM4 -1h1v1h-1zM3 0h1v1h-1z', 8),
    '<': ('M6 -9h1v1h-1zM5 -8h1v1h-1zM4 -7h1v1h-1zM3 -6h1v1h-1zM2 -5h1v1h-1zM3 -4h1v1h-1zM4 -3h1v1h-1zM5 -2h1v1h-1zM6 -1h1v1h-1z', 8),
    '=': ('M1 -7h6v1h-6zM1 -3h6v1h-6z', 8),
    '>': ('M1 -9h1v1h-1zM2 -8h1v1h-1zM3 -7h1v1h-1zM4 -6h1v1h-1zM5 -5h1v1h-1zM4 -4h1v1h-1zM3 -3h1v1h-1zM2 -2h1v1h-1zM1 -1h1v1h-1z', 8),
    '?': ('M2 -10h4v1h-4zM1 -9h1v1h-1zM6 -9h1v1h-1zM1 -8h1v1h-1zM6 -8h1v1h-1zM6 -7h1v1h-1zM5 -6h1v1h-1zM4 -5h1v1h-1zM4 -4h1v1h-1zM4 -2h1v1h-1zM4 -1h1v1h-1z', 8),
    '@': ('M3 -10h3v1h-3zM2 -9h1v1h-1zM6 -9h1v1h-1zM1 -8h1v1h-1zM4 -8h1v1h-1zM6 -8h1v1h-1zM1 -7h1v1h-1zM3 -7h1v1h-1zM5 -7h2v1h-2zM1 -6h1v1h-1zM3 -6h1v1h-1zM6 -6h1v1h-1zM1 -5h1v1h-1zM3 -5h1v1h-1zM6 -5h1v1h-1zM1 -4h1v1h-1zM3 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM4 -3h3v1h-3zM2 -2h1v1h-1zM3 -1h4v1h-4z', 8),
    'A': ('M3 -10h2v1h-2zM2 -9h1v1h-1zM5 -9h1v1h-1zM2 -8h1v1h-1zM5 -8h1v1h-1zM1 -7h1v1h-1zM6 -7h1v1h-1zM1 -6h1v1h-1zM6 -6h1v1h-1zM1 -5h6v1h-6zM1 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM6 -2h1v1h-1zM1 -1h1v1h-1zM6 -1h1v1h-1z', 8),
    'B': ('M1 -10h5v1h-5zM1 -9h1v1h-1zM6 -9h1v1h-1zM1 -8h1v1h-1zM6 -8h1v1h-1zM1 -7h1v1h-1zM6 -7h1v1h-1zM1 -6h5v1h-5zM1 -5h1v1h-1zM6 -5h1v1h-1zM1 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM6 -2h1v1h-1zM1 -1h5v1h-5z', 8),
    'C': ('M2 -10h4v1h-4zM1 -9h1v1h-1zM6 -9h1v1h-1zM1 -8h1v1h-1zM6 -8h1v1h-1zM1 -7h1v1h-1zM1 -6h1v1h-1zM1 -5h1v1h-1zM1 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM6 -2h1v1h-1zM2 -1h4v1h-4z', 8),
    'D': ('M1 -10h4v1h-4zM1 -9h1v1h-1zM5 -9h1v1h-1zM1 -8h1v1h-1zM6 -8h1v1h-1zM1 -7h1v1h-1zM6 -7h1v1h-1zM1 -6h1v1h-1zM6 -6h1v1h-1zM1 -5h1v1h-1zM6 -5h1v1h-1zM1 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM5 -2h1v1h-1zM1 -1h4v1h-4z', 8),
    'E': ('M1 -10h6v1h-6zM1 -9h1v1h-1zM1 -8h1v1h-1zM1 -7h1v1h-1zM1 -6h5v1h-5zM1 -5h1v1h-1zM1 -4h1v1h-1zM1 -3h1v1h-1zM1 -2h1v1h-1zM1 -1h6v1h-6z', 8),
    'F': ('M1 -10h6v1h-6zM1 -9h1v1h-1zM1 -8h1v1h-1zM1 -7h1v1h-1zM1 -6h5v1h-5zM1 -5h1v1h-1zM1 -4h1v1h-1zM1 -3h1v1h-1zM1 -2h1v1h-1zM1 -1h1v1h-1z', 8),
    'G': ('M2 -10h4v1h-4zM1 -9h1v1h-1zM6 -9h1v1h-1zM1 -8h1v1h-1zM6 -8h1v1h-1zM1 -7h1v1h-1zM1 -6h1v1h-1zM1 -5h1v1h-1zM4 -5h3v1h-3zM1 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM5 -2h2v1h-2zM2 -1h3v1h-3zM6 -1h1v1h-1z', 8),
    'H': ('M1 -10h1v1h-1zM6 -10h1v1h-1zM1 -9h1v1h-1zM6 -9h1v1h-1zM1 -8h1v1h-1zM6 -8h1v1h-1zM1 -7h1v1h-1zM6 -7h1v1h-1zM1 -6h6v1h-6zM1 -5h1v1h-1zM6 -5h1v1h-1zM1 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM6 -2h1v1h-1zM1 -1h1v1h-1zM6 -1h1v1h-1z', 8),
    'I': ('M2 -10h5v1h-5zM4 -9h1v1h-1zM4 -8h1v1h-1zM4 -7h1v1h-1zM4 -6h1v1h-1zM4 -5h1v1h-1zM4 -4h1v1h-1zM4 -3h1v1h-1zM4 -2h1v1h-1zM2 -1h5v1h-5z', 8),
    'J': ('M3 -10h5v1h-5zM5 -9h1v1h-1zM5 -8h1v1h-1zM5 -7h1v1h-1zM5 -6h1v1h-1zM5 -5h1v1h-1zM5 -4h1v1h-1zM1 -3h1v1h-1zM5 -3h1v1h-1zM1 -2h1v1h-1zM5 -2h1v1h-1zM2 -1h3v1h-3z', 8),
    'K': ('M1 -10h1v1h-1zM6 -10h1v1h-1zM1 -9h1v1h-1zM5 -9h1v1h-1zM1 -8h1v1h-1zM4 -8h1v1h-1zM1 -7h1v1h-1zM3 -7h1v1h-1zM1 -6h2v1h-2zM1 -5h2v1h-2zM1 -4h1v1h-1zM3 -4h1v1h-1zM1 -3h1v1h-1zM4 -3h1v1h-1zM1 -2h1v1h-1zM5 -2h1v1h-1zM1 -1h1v1h-1zM6 -1h1v1h-1z', 8),
    'L': ('M1 -10h1v1h-1zM1 -9h1v1h-1zM1 -8h1v1h-1zM1 -7h1v1h-1zM1 -6h1v1h-1zM1 -5h1v1h-1zM1 -4h1v1h-1zM1 -3h1v1h-1zM1 -2h1v1h-1zM1 -1h6v1h-6z', 8),
    'M': ('M1 -10h1v1h-1zM6 -10h1v1h-1zM1 -9h1v1h-1zM6 -9h1v1h-1zM1 -8h2v1h-2zM5 -8h2v1h-2zM1 -7h2v1h-2zM5 -7h2v1h-2zM1 -6h1v1h-1zM3 -6h2v1h-2zM6 -6h1v1h-1zM1 -5h1v1h-1zM3 -5h2v1h-2zM6 -5h1v1h-1zM1 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM6 -2h1v1h-1zM1 -1h1v1h-1zM6 -1h1v1h-1z', 8),
    'N': ('M1 -10h1v1h-1zM6 -10h1v1h-1zM1 -9h2v1h-2zM6 -9h1v1h-1zM1 -8h2v1h-2zM6 -8h1v1h-1zM1 -7h1v1h-1zM3 -7h1v1h-1zM6 -7h1v1h-1zM1 -6h1v1h-1zM3 -6h1v1h-1zM6 -6h1v1h-1zM1 -5h1v1h-1zM4 -5h1v1h-1zM6 -5h1v1h-1zM1 -4h1v1h-1zM4 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM5 -3h2v1h-2zM1 -2h1v1h-1zM5 -2h2v1h-2zM1 -1h1v1h-1zM6 -1h1v1h-1z', 8),
    'O': ('M2 -10h4v1h-4zM1 -9h1v1h-1zM6 -9h1v1h-1zM1 -8h1v1h-1zM6 -8h1v1h-1zM1 -7h1v1h-1zM6 -7h1v1h-1zM1 -6h1v1h-1zM6 -6h1v1h-1zM1 -5h1v1h-1zM6 -5h1v1h-1zM1 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM6 -2h1v1h-1zM2 -1h4v1h-4z', 8),
    'P': ('M1 -10h5v1h-5zM1 -9h1v1h-1zM6 -9h1v1h-1zM1 -8h1v1h-1zM6 -8h1v1h-1zM1 -7h1v1h-1zM6 -7h1v1h-1zM1 -6h5v1h-5zM1 -5h1v1h-1zM1 -4h1v1h-1zM1 -3h1v1h-1zM1 -2h1v1h-1zM1 -1h1v1h-1z', 8),
    'Q': ('M2 -10h4v1h-4zM1 -9h1v1h-1zM6 -9h1v1h-1zM1 -8h1v1h-1zM6 -8h1v1h-1zM1 -7h1v1h-1zM6 -7h1v1h-1zM1 -6h1v1h-1zM6 -6h1v1h-1zM1 -5h1v1h-1zM6 -5h1v1h-1zM1 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM3 -3h2v1h-2zM6 -3h1v1h-1zM1 -2h2v1h-2zM5 -2h2v1h-2zM2 -1h4v1h-4zM6 0h2v1h-2z', 8),
    'R': ('M1 -10h5v1h-5zM1 -9h1v1h-1zM6 -9h1v1h-1zM1 -8h1v1h-1zM6 -8h1v1h-1zM1 -7h1v1h-1zM6 -7h1v1h-1zM1 -6h5v1h-5zM1 -5h1v1h-1zM4 -5h1v1h-1zM1 -4h1v1h-1zM5 -4h1v1h-1zM1 -3h1v1h-1zM5 -3h1v1h-1zM1 -2h1v1h-1zM6 -2h1v1h-1zM1 -1h1v1h-1zM6 -1h1v1h-1z', 8),
    'S': ('M2 -10h4v1h-4zM1 -9h1v1h-1zM6 -9h1v1h-1zM1 -8h1v1h-1zM6 -8h1v1h-1zM1 -7h1v1h-1zM2 -6h2v1h-2zM4 -5h2v1h-2zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM6 -2h1v1h-1zM2 -1h4v1h-4z', 8),
    'T': ('M1 -10h7v1h-7zM4 -9h1v1h-1zM4 -8h1v1h-1zM4 -7h1v1h-1zM4 -6h1v1h-1zM4 -5h1v1h-1zM4 -4h1v1h-1zM4 -3h1v1h-1zM4 -2h1v1h-1zM4 -1h1v1h-1z', 8),
    'U': ('M1 -10h1v1h-1zM6 -10h1v1h-1zM1 -9h1v1h-1zM6 -9h1v1h-1zM1 -8h1v1h-1zM6 -8h1v1h-1zM1 -7h1v1h-1zM6 -7h1v1h-1zM1 -6h1v1h-1zM6 -6h1v1h-1zM1 -5h1v1h-1zM6 -5h1v1h-1zM1 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM6 -2h1v1h-1zM2 -1h4v1h-4z', 8),
    'V': ('M1 -10h1v1h-1zM7 -10h1v1h-1zM1 -9h1v1h-1zM7 -9h1v1h-1zM1 -8h1v1h-1zM7 -8h1v1h-1zM2 -7h1v1h-1zM6 -7h1v1h-1zM2 -6h1v1h-1zM6 -6h1v1h-1zM2 -5h1v1h-1zM6 -5h1v1h-1zM3 -4h1v1h-1zM5 -4h1v1h-1zM3 -3h1v1h-1zM5 -3h1v1h-1zM4 -2h1v1h-1zM4 -1h1v1h-1z', 8),
    'W': ('M1 -10h1v1h-1zM6 -10h1v1h-1zM1 -9h1v1h-1zM6 -9h1v1h-1zM1 -8h1v1h-1zM6 -8h1v1h-1zM1 -7h1v1h-1zM6 -7h1v1h-1zM1 -6h1v1h-1zM3 -6h2v1h-2zM6 -6h1v1h-1zM1 -5h1v1h-1zM3 -5h2v1h-2zM6 -5h1v1h-1zM1 -4h2v1h-2zM5 -4h2v1h-2zM1 -3h2v1h-2zM5 -3h2v1h-2zM1 -2h1v1h-1zM6 -2h1v1h-1zM1 -1h1v1h-1zM6 -1h1v1h-1z', 8),
    'X': ('M1 -10h1v1h-1zM6 -10h1v1h-1zM1 -9h1v1h-1zM6 -9h1v1h-1zM2 -8h1v1h-1zM5 -8h1v1h-1zM2 -7h1v1h-1zM5 -7h1v1h-1zM3 -6h2v1h-2zM3 -5h2v1h-2zM2 -4h1v1h-1zM5 -4h1v1h-1zM2 -3h1v1h-1zM5 -3h1v1h-1zM1 -2h1v1h-1zM6 -2h1v1h-1zM1 -1h1v1h-1zM6 -1h1v1h-1z', 8),
    'Y': ('M1 -10h1v1h-1zM7 -10h1v1h-1zM1 -9h1v1h-1zM7 -9h1v1h-1zM2 -8h1v1h-1zM6 -8h1v1h-1zM2 -7h1v1h-1zM6 -7h1v1h-1zM3 -6h1v1h-1zM5 -6h1v1h-1zM4 -5h1v1h-1zM4 -4h1v1h-1zM4 -3h1v1h-1zM4 -2h1v1h-1zM4 -1h1v1h-1z', 8),
    'Z': ('M1 -10h6v1h-6zM6 -9h1v1h-1zM6 -8h1v1h-1zM5 -7h1v1h-1zM4 -6h1v1h-1zM3 -5h1v1h-1zM2 -4h1v1h-1zM1 -3h1v1h-1zM1 -2h1v1h-1zM1 -1h6v1h-6z', 8),
    '[': ('M4 -11h3v1h-3zM4 -10h1v1h-1zM4 -9h1v1h-1zM4 -8h1v1h-1zM4 -7h1v1h-1zM4 -6h1v1h-1zM4 -5h1v1h-1zM4 -4h1v1h-1zM4 -3h1v1h-1zM4 -2h1v1h-1zM4 -1h1v1h-1zM4 0h3v1h-3z', 8),
    '\\': ('M1 -10h1v1h-1zM1 -9h1v1h-1zM2 -8h1v1h-1zM3 -7h1v1h-1zM3 -6h1v1h-1zM4 -5h1v1h-1zM4 -4h1v1h-1zM5 -3h1v1h-1zM6 -2h1v1h-1zM6 -1h1v1h-1z', 8),
    ']': ('M1 -11h3v1h-3zM3 -10h1v1h-1zM3 -9h1v1h-1zM3 -8h1v1h-1zM3 -7h1v1h-1zM3 -6h1v1h-1zM3 -5h1v1h-1zM3 -4h1v1h-1zM3 -3h1v1h-1zM3 -2h1v1h-1zM3 -1h1v1h-1zM1 0h3v1h-3z', 8),
    '^': ('M3 -12h2v1h-2zM2 -11h1v1h-1zM5 -11h1v1h-1zM1 -10h1v1h-1zM6 -10h1v1h-1z', 8),
    '_': ('M1 0h7v1h-7z', 8),
    '`': ('M2 -13h1v1h-1zM3 -12h1v1h-1zM4 -11h1v1h-1z', 8),
    'a': ('M2 -8h4v1h-4zM1 -7h1v1h-1zM6 -7h1v1h-1zM6 -6h1v1h-1zM2 -5h5v1h-5zM1 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM5 -2h2v1h-2zM2 -1h3v1h-3zM6 -1h1v1h-1z', 8),
    'b': ('M1 -11h1v1h-1zM1 -10h1v1h-1zM1 -9h1v1h-1zM1 -8h1v1h-1zM3 -8h3v1h-3zM1 -7h2v1h-2zM6 -7h1v1h-1zM1 -6h1v1h-1zM6 -6h1v1h-1zM1 -5h1v1h-1zM6 -5h1v1h-1zM1 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h2v1h-2zM6 -2h1v1h-1zM1 -1h1v1h-1zM3 -1h3v1h-3z', 8),
    'c': ('M2 -8h4v1h-4zM1 -7h1v1h-1zM6 -7h1v1h-1zM1 -6h1v1h-1zM1 -5h1v1h-1zM1 -4h1v1h-1zM1 -3h1v1h-1zM1 -2h1v1h-1zM6 -2h1v1h-1zM2 -1h4v1h-4z', 8),
    'd': ('M6 -11h1v1h-1zM6 -10h1v1h-1zM6 -9h1v1h-1zM2 -8h3v1h-3zM6 -8h1v1h-1zM1 -7h1v1h-1zM5 -7h2v1h-2zM1 -6h1v1h-1zM6 -6h1v1h-1zM1 -5h1v1h-1zM6 -5h1v1h-1zM1 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM5 -2h2v1h-2zM2 -1h3v1h-3zM6 -1h1v1h-1z', 8),
    'e': ('M2 -8h4v1h-4zM1 -7h1v1h-1zM6 -7h1v1h-1zM1 -6h1v1h-1zM6 -6h1v1h-1zM1 -5h6v1h-6zM1 -4h1v1h-1zM1 -3h1v1h-1zM1 -2h1v1h-1zM6 -2h1v1h-1zM2 -1h4v1h-4z', 8),
    'f': ('M4 -11h2v1h-2zM3 -10h1v1h-1zM3 -9h1v1h-1zM3 -8h1v1h-1zM1 -7h5v1h-5zM3 -6h1v1h-1zM3 -5h1v1h-1zM3 -4h1v1h-1zM3 -3h1v1h-1zM3 -2h1v1h-1zM3 -1h1v1h-1z', 8),
    'g': ('M6 -9h1v1h-1zM2 -8h3v1h-3zM6 -8h1v1h-1zM1 -7h1v1h-1zM5 -7h1v1h-1zM1 -6h1v1h-1zM5 -6h1v1h-1zM1 -5h1v1h-1zM5 -5h1v1h-1zM2 -4h3v1h-3zM2 -3h1v1h-1zM2 -2h4v1h-4zM1 -1h1v1h-1zM6 -1h1v1h-1zM1 0h1v1h-1zM6 0h1v1h-1zM2 1h4v1h-4z', 8),
    'h': ('M1 -11h1v1h-1zM1 -10h1v1h-1zM1 -9h1v1h-1zM1 -8h1v1h-1zM3 -8h3v1h-3zM1 -7h2v1h-2zM6 -7h1v1h-1zM1 -6h1v1h-1zM6 -6h1v1h-1zM1 -5h1v1h-1zM6 -5h1v1h-1zM1 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM6 -2h1v1h-1zM1 -1h1v1h-1zM6 -1h1v1h-1z', 8),
    'i': ('M4 -11h1v1h-1zM4 -10h1v1h-1zM3 -8h2v1h-2zM4 -7h1v1h-1zM4 -6h1v1h-1zM4 -5h1v1h-1zM4 -4h1v1h-1zM4 -3h1v1h-1zM4 -2h1v1h-1zM2 -1h5v1h-5z', 8),
    'j': ('M5 -11h1v1h-1zM5 -10h1v1h-1zM4 -8h2v1h-2zM5 -7h1v1h-1zM5 -6h1v1h-1zM5 -5h1v1h-1zM5 -4h1v1h-1zM5 -3h1v1h-1zM5 -2h1v1h-1zM5 -1h1v1h-1zM1 0h1v1h-1zM4 0h1v1h-1zM2 1h2v1h-2z', 8),
    'k': ('M1 -11h1v1h-1zM1 -10h1v1h-1zM1 -9h1v1h-1zM1 -8h1v1h-1zM5 -8h1v1h-1zM1 -7h1v1h-1zM4 -7h1v1h-1zM1 -6h1v1h-1zM3 -6h1v1h-1zM1 -5h2v1h-2zM1 -4h1v1h-1zM3 -4h1v1h-1zM1 -3h1v1h-1zM4 -3h1v1h-1zM1 -2h1v1h-1zM5 -2h1v1h-1zM1 -1h1v1h-1zM6 -1h1v1h-1z', 8),
    'l': ('M3 -11h2v1h-2zM4 -10h1v1h-1zM4 -9h1v1h-1zM4 -8h1v1h-1zM4 -7h1v1h-1zM4 -6h1v1h-1zM4 -5h1v1h-1zM4 -4h1v1h-1zM4 -3h1v1h-1zM4 -2h1v1h-1zM2 -1h5v1h-5z', 8),
    'm': ('M1 -8h3v1h-3zM5 -8h2v1h-2zM1 -7h1v1h-1zM4 -7h1v1h-1zM7 -7h1v1h-1zM1 -6h1v1h-1zM4 -6h1v1h-1zM7 -6h1v1h-1zM1 -5h1v1h-1zM4 -5h1v1h-1zM7 -5h1v1h-1zM1 -4h1v1h-1zM4 -4h1v1h-1zM7 -4h1v1h-1zM1 -3h1v1h-1zM4 -3h1v1h-1zM7 -3h1v1h-1zM1 -2h1v1h-1zM4 -2h1v1h-1zM7 -2h1v1h-1zM1 -1h1v1h-1zM4 -1h1v1h-1zM7 -1h1v1h-1z', 8),
    'n': ('M1 -8h1v1h-1zM3 -8h3v1h-3zM1 -7h2v1h-2zM6 -7h1v1h-1zM1 -6h1v1h-1zM6 -6h1v1h-1zM1 -5h1v1h-1zM6 -5h1v1h-1zM1 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM6 -2h1v1h-1zM1 -1h1v1h-1zM6 -1h1v1h-1z', 8),
    'o': ('M2 -8h4v1h-4zM1 -7h1v1h-1zM6 -7h1v1h-1zM1 -6h1v1h-1zM6 -6h1v1h-1zM1 -5h1v1h-1zM6 -5h1v1h-1zM1 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM6 -2h1v1h-1zM2 -1h4v1h-4z', 8),
    'p': ('M1 -8h1v1h-1zM3 -8h3v1h-3zM1 -7h2v1h-2zM6 -7h1v1h-1zM1 -6h1v1h-1zM6 -6h1v1h-1zM1 -5h1v1h-1zM6 -5h1v1h-1zM1 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h2v1h-2zM6 -2h1v1h-1zM1 -1h1v1h-1zM3 -1h3v1h-3zM1 0h1v1h-1zM1 1h1v1h-1z', 8),
    'q': ('M2 -8h3v1h-3zM6 -8h1v1h-1zM1 -7h1v1h-1zM5 -7h2v1h-2zM1 -6h1v1h-1zM6 -6h1v1h-1zM1 -5h1v1h-1zM6 -5h1v1h-1zM1 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM5 -2h2v1h-2zM2 -1h3v1h-3zM6 -1h1v1h-1zM6 0h1v1h-1zM6 1h1v1h-1z', 8),
    'r': ('M1 -8h1v1h-1zM3 -8h3v1h-3zM1 -7h2v1h-2zM6 -7h1v1h-1zM1 -6h1v1h-1zM6 -6h1v1h-1zM1 -5h1v1h-1zM1 -4h1v1h-1zM1 -3h1v1h-1zM1 -2h1v1h-1zM1 -1h1v1h-1z', 8),
    's': ('M2 -8h4v1h-4zM1 -7h1v1h-1zM6 -7h1v1h-1zM1 -6h1v1h-1zM2 -5h2v1h-2zM4 -4h2v1h-2zM6 -3h1v1h-1zM1 -2h1v1h-1zM6 -2h1v1h-1zM2 -1h4v1h-4z', 8),
    't': ('M3 -10h1v1h-1zM3 -9h1v1h-1zM3 -8h1v1h-1zM1 -7h5v1h-5zM3 -6h1v1h-1zM3 -5h1v1h-1zM3 -4h1v1h-1zM3 -3h1v1h-1zM3 -2h1v1h-1zM4 -1h2v1h-2z', 8),
    'u': ('M1 -8h1v1h-1zM6 -8h1v1h-1zM1 -7h1v1h-1zM6 -7h1v1h-1zM1 -6h1v1h-1zM6 -6h1v1h-1zM1 -5h1v1h-1zM6 -5h1v1h-1zM1 -4h1v1h-1zM6 -4h1v1h-1zM1 -3h1v1h-1zM6 -3h1v1h-1zM1 -2h1v1h-1zM5 -2h2v1h-2zM2 -1h3v1h-3zM6 -1h1v1h-1z', 8),
    'v': ('M1 -8h1v1h-1zM6 -8h1v1h-1zM1 -7h1v1h-1zM6 -7h1v1h-1zM1 -6h1v1h-1zM6 -6h1v1h-1zM2 -5h1v1h-1zM5 -5h1v1h-1zM2 -4h1v1h-1zM5 -4h1v1h-1zM2 -3h1v1h-1zM5 -3h1v1h-1zM3 -2h2v1h-2zM3 -1h2v1h-2z', 8),
    'w': ('M1 -8h1v1h-1zM7 -8h1v1h-1zM1 -7h1v1h-1zM4 -7h1v1h-1zM7 -7h1v1h-1zM1 -6h1v1h-1zM4 -6h1v1h-1zM7 -6h1v1h-1zM1 -5h1v1h-1zM4 -5h1v1h-1zM7 -5h1v1h-1zM1 -4h1v1h-1zM4 -4h1v1h-1zM7 -4h1v1h-1zM1 -3h1v1h-1zM4 -3h1v1h-1zM7 -3h1v1h-1zM1 -2h1v1h-1zM4 -2h1v1h-1zM7 -2h1v1h-1zM2 -1h2v1h-2zM5 -1h2v1h-2z', 8),
    'x': ('M1 -8h1v1h-1zM6 -8h1v1h-1zM1 -7h1v1h-1zM6 -7h1v1h-1zM2 -6h1v1h-1zM5 -6h1v1h-1zM3 -5h2v1h-2zM3 -4h2v1h-2zM2 -3h1v1h-1zM5 -3h1v1h-1zM1 -2h1v1h-1zM6 -2h1v1h-1zM1 -1h1v1h-1zM6 -1h1v1h-1z', 8),
    'y': ('M1 -8h1v1h-1zM6 -8h1v1h-1zM1 -7h1v1h-1zM6 -7h1v1h-1zM1 -6h1v1h-1zM6 -6h1v1h-1zM1 -5h1v1h-1zM6 -5h1v1h-1zM1 -4h1v1h-1zM6 -4h1v1h-1zM2 -3h1v1h-1zM5 -3h2v1h-2zM3 -2h2v1h-2zM6 -2h1v1h-1zM6 -1h1v1h-1zM6 0h1v1h-1zM2 1h4v1h-4z', 8),
    'z': ('M1 -8h6v1h-6zM6 -7h1v1h-1zM5 -6h1v1h-1zM4 -5h1v1h-1zM3 -4h1v1h-1zM2 -3h1v1h-1zM1 -2h1v1h-1zM1 -1h6v1h-6z', 8),
    '{': ('M4 -11h2v1h-2zM3 -10h1v1h-1zM3 -9h1v1h-1zM4 -8h1v1h-1zM4 -7h1v1h-1zM3 -6h1v1h-1zM2 -5h1v1h-1zM3 -4h1v1h-1zM4 -3h1v1h-1zM4 -2h1v1h-1zM3 -1h1v1h-1zM3 0h1v1h-1zM4 1h2v1h-2z', 8),
    '|': ('M4 -12h1v1h-1zM4 -11h1v1h-1zM4 -10h1v1h-1zM4 -9h1v1h-1zM4 -8h1v1h-1zM4 -7h1v1h-1zM4 -6h1v1h-1zM4 -5h1v1h-1zM4 -4h1v1h-1zM4 -3h1v1h-1zM4 -2h1v1h-1zM4 -1h1v1h-1zM4 0h1v1h-1zM4 1h1v1h-1z', 8),
    '}': ('M2 -11h2v1h-2zM4 -10h1v1h-1zM4 -9h1v1h-1zM3 -8h1v1h-1zM3 -7h1v1h-1zM4 -6h1v1h-1zM5 -5h1v1h-1zM4 -4h1v1h-1zM3 -3h1v1h-1zM3 -2h1v1h-1zM4 -1h1v1h-1zM4 0h1v1h-1zM2 1h2v1h-2z', 8),
    '~': ('M2 -11h2v1h-2zM7 -11h1v1h-1zM1 -10h1v1h-1zM4 -10h1v1h-1zM7 -10h1v1h-1zM1 -9h1v1h-1zM5 -9h2v1h-2z', 8),
    '▸': ('M2 -7h2v1h-2zM2 -6h4v1h-4zM2 -5h4v1h-4zM2 -4h2v1h-2z', 8),
}
# "Code by language" in Cardo Italic, outlined
TITLE_DEFS = '<path id="t-0" d="M1299 -20 1216 -32Q1149 -32 1074 -10Q934 30 863 30Q792 30 704 18Q617 5 532 -24Q447 -54 370 -103Q294 -152 236 -225Q110 -384 110 -629Q110 -864 257 -1062Q391 -1242 615 -1348Q832 -1452 1060 -1452Q1187 -1452 1300 -1431Q1413 -1410 1464 -1393Q1581 -1354 1581 -1298Q1581 -1225 1550 -1131Q1520 -1037 1510 -1015Q1500 -993 1489 -993Q1469 -993 1466 -1010Q1463 -1061 1460 -1112Q1456 -1162 1434 -1205Q1412 -1248 1376 -1282Q1340 -1315 1296 -1339Q1202 -1390 1102 -1390Q1003 -1390 902 -1362Q801 -1333 711 -1281Q621 -1229 545 -1157Q469 -1085 414 -998Q296 -812 296 -605Q296 -360 444 -198Q598 -31 845 -31Q1004 -31 1146 -136Q1270 -228 1317 -351Q1324 -370 1332 -382Q1341 -395 1358 -395Q1393 -395 1393 -378Q1392 -376 1392 -372Q1391 -367 1389 -355Q1387 -343 1382 -320Q1378 -298 1370 -260Q1361 -222 1348 -166Q1336 -109 1326 -66Q1317 -23 1312 -22Q1306 -20 1299 -20Z"/><path id="t-1" d="M741 -900Q800 -900 854 -796Q911 -688 911 -580Q911 -471 886 -396Q861 -322 818 -258Q776 -194 718 -142Q660 -89 594 -52Q457 27 321 27Q267 27 211 -78Q155 -185 155 -277Q155 -369 180 -450Q204 -530 246 -598Q289 -667 346 -723Q403 -779 468 -818Q605 -900 741 -900ZM339 -136Q382 -47 457 -47Q593 -47 682 -221Q761 -376 761 -560Q761 -683 706 -770Q670 -826 620 -826Q570 -826 528 -802Q485 -778 450 -738Q416 -697 388 -643Q361 -589 342 -530Q324 -470 314 -408Q305 -345 305 -301Q305 -257 313 -216Q321 -174 339 -136Z"/><path id="t-2" d="M733 -1492Q1015 -1645 1034 -1645Q1054 -1645 1054 -1612Q1054 -1601 1052 -1581L747 -180Q746 -172 745 -164Q743 -150 743 -138Q743 -125 751 -113Q759 -101 768 -101Q778 -101 792 -112Q807 -124 822 -138Q864 -174 874 -174Q890 -174 890 -156Q890 -137 782 -54Q673 31 645 31Q614 31 602 -10Q596 -32 596 -60Q596 -87 599 -110Q602 -133 606 -152Q610 -170 614 -186Q618 -203 619 -220Q620 -237 612 -237Q601 -237 563 -204Q525 -170 493 -142Q461 -114 426 -84Q390 -54 356 -30Q279 27 243 27Q207 27 184 -3Q162 -33 150 -74Q130 -144 130 -216Q130 -287 148 -360Q167 -432 200 -506Q234 -581 280 -652Q327 -722 384 -777Q510 -899 641 -899Q675 -899 694 -884Q730 -857 743 -857Q756 -857 758 -868L882 -1457Q886 -1473 886 -1483Q886 -1508 864 -1508Q845 -1508 814 -1493Q782 -1478 746 -1461ZM361 -599Q253 -364 266 -191Q271 -130 295 -107Q319 -84 350 -84Q422 -121 506 -196Q589 -271 638 -315L723 -700Q726 -716 726 -728Q726 -741 718 -760Q709 -779 693 -796Q654 -837 597 -837Q541 -837 500 -800Q421 -729 361 -599Z"/><path id="t-3" d="M432 -54Q527 -54 664 -138L678 -113Q573 -32 440 9Q382 27 322 27Q261 27 219 2Q177 -24 150 -67Q100 -149 100 -279Q120 -501 260 -690Q355 -818 488 -872Q556 -900 610 -900Q665 -900 695 -890Q725 -881 748 -862Q799 -821 799 -758Q799 -696 772 -651Q746 -606 703 -573Q660 -540 605 -516Q550 -492 494 -474Q437 -456 382 -442Q328 -427 287 -412Q255 -337 255 -259Q255 -119 350 -71Q384 -54 432 -54ZM301 -472Q301 -455 328 -455Q479 -499 544 -544Q609 -590 642 -640Q676 -690 676 -760Q676 -831 632 -853Q617 -861 584 -861Q552 -861 515 -842Q478 -822 448 -790Q418 -757 394 -716Q370 -675 352 -632Q322 -560 301 -472Z"/><path id="t-4" d="M241 -1492Q523 -1645 544 -1645Q566 -1645 566 -1622Q566 -1598 550 -1528Q535 -1458 514 -1347Q492 -1236 471 -1130Q423 -886 397 -788Q371 -690 371 -686Q371 -670 387 -670Q399 -670 435 -703Q471 -736 502 -763Q532 -790 566 -818Q600 -847 632 -871Q704 -925 741 -925Q778 -925 802 -895Q825 -865 838 -824Q860 -753 860 -670Q860 -586 846 -502Q831 -419 802 -342Q774 -264 732 -197Q690 -130 636 -80Q519 27 366 27Q298 27 248 0Q197 -26 175 -49Q125 -101 125 -177Q125 -200 131 -227L392 -1457Q394 -1465 394 -1472V-1483Q394 -1508 372 -1508Q353 -1508 322 -1493Q290 -1478 254 -1461ZM712 -560Q719 -613 720 -646Q721 -680 719 -707Q717 -734 708 -758Q689 -814 635 -814Q562 -777 480 -702Q399 -626 350 -583L261 -168Q257 -152 257 -134Q257 -116 262 -95Q268 -74 282 -56Q313 -14 379 -14Q437 -14 481 -53Q564 -125 629 -253Q687 -369 712 -560Z"/><path id="t-5" d="M312 180Q397 -32 397 -141Q397 -348 382 -430Q336 -675 320 -712Q303 -750 291 -766Q279 -781 263 -783Q244 -780 208 -732Q139 -640 126 -640Q120 -640 114 -645Q108 -650 108 -664Q108 -678 129 -708Q150 -738 178 -768Q205 -799 231 -824Q257 -850 263 -858Q269 -865 278 -872Q286 -878 297 -884Q323 -900 340 -900Q376 -900 386 -881Q531 -632 531 -186Q531 -150 550 -137L628 -274Q745 -473 796 -621Q815 -676 815 -702Q815 -729 810 -742Q805 -754 798 -764Q782 -791 782 -808Q782 -824 788 -840Q794 -857 806 -870Q832 -900 866 -900Q899 -900 918 -890Q937 -881 948 -864Q968 -833 968 -784Q968 -735 944 -681Q919 -627 880 -562Q842 -496 794 -424Q746 -351 699 -280Q580 -100 545 -33Q510 46 467 156Q424 265 362 402L324 486Q322 490 320 497Q318 504 316 512Q310 528 310 544Q310 559 317 570Q330 589 386 588Q395 587 412 587Q428 587 456 588L449 620H-20L-13 588Q58 588 84 578Q109 568 134 543Q159 518 206 416Q254 315 274 270Q294 225 312 180Z"/><path id="t-6" d="M278 -93Q278 -71 303 -71Q343 -71 444 -177Q455 -188 460 -193L479 -174Q459 -135 366 -59Q259 27 205 27Q175 27 152 4Q130 -20 130 -46Q130 -71 133 -85L427 -1457Q431 -1473 431 -1483Q431 -1508 409 -1508Q390 -1508 358 -1493Q327 -1478 291 -1461L278 -1492Q560 -1645 580 -1645Q599 -1645 599 -1622Q599 -1598 568 -1454Q536 -1309 492 -1100Q447 -891 414 -736Q380 -581 357 -473Q334 -365 319 -294Q304 -223 296 -184Q287 -144 284 -125Q280 -106 278 -97Z"/><path id="t-7" d="M582 -237Q571 -237 533 -204Q495 -170 463 -142Q431 -114 396 -84Q360 -54 326 -30Q249 27 213 27Q177 27 154 -3Q132 -33 120 -74Q100 -144 100 -209Q100 -417 258 -608Q409 -788 629 -863Q738 -900 851 -900Q868 -900 868 -872L717 -180Q716 -172 715 -164Q713 -150 713 -138Q713 -125 721 -113Q729 -101 738 -101Q748 -101 762 -112Q777 -124 792 -138Q834 -174 844 -174Q860 -174 860 -156Q860 -137 752 -54Q643 31 615 31Q584 31 572 -10Q566 -32 566 -60Q566 -87 569 -110Q572 -133 576 -152Q580 -170 584 -186Q588 -203 589 -220Q590 -237 582 -237ZM707 -770Q707 -786 669 -786Q631 -786 580 -772Q529 -759 482 -734Q309 -643 260 -426Q239 -332 236 -275Q234 -218 236 -191Q238 -164 246 -140Q266 -84 320 -84Q392 -121 476 -196Q559 -271 608 -315Z"/><path id="t-8" d="M424 -900Q460 -900 460 -833Q460 -803 456 -787Q453 -771 448 -744Q442 -717 431 -664Q420 -610 400 -511Q400 -500 408 -500Q417 -500 424 -508Q432 -517 448 -535Q464 -553 498 -592Q531 -630 570 -672Q608 -713 650 -754Q691 -795 732 -828Q825 -900 886 -900Q916 -900 938 -876Q961 -853 961 -827Q961 -801 958 -788L780 -96V-92Q780 -70 805 -70Q845 -70 946 -176Q957 -187 962 -192L981 -173Q961 -134 868 -58Q761 28 707 28Q677 28 654 4Q632 -19 632 -44Q632 -70 635 -84L813 -776V-780Q813 -789 804 -796Q796 -802 782 -802Q769 -801 738 -778Q706 -754 668 -717Q630 -680 588 -635Q547 -590 509 -546Q405 -426 388 -400Q370 -373 364 -344L292 -11Q223 29 186 29Q149 29 149 0Q149 -13 154 -34Q163 -74 165 -85L299 -719V-723Q299 -751 276 -751Q261 -751 226 -716Q191 -680 134 -622L110 -647Q132 -692 270 -808Q380 -900 424 -900Z"/><path id="t-9" d="M899 -821Q899 -806 881 -806H763Q767 -789 774 -768Q780 -748 786 -722Q800 -663 800 -596Q800 -528 780 -469Q759 -410 725 -360Q669 -278 555 -185Q516 -153 438 -119Q361 -85 335 -69Q309 -53 309 -24Q309 4 339 39Q369 74 414 108Q460 142 512 177Q565 212 610 250Q716 338 716 421Q716 566 468 620Q379 640 287 640Q195 640 113 633Q31 626 -30 606Q-165 564 -165 458Q-165 376 -39 289Q29 242 86 211Q143 180 162 168Q218 134 227 125Q222 106 214 86Q206 67 206 46Q206 25 213 9Q220 -7 232 -21Q243 -35 258 -50Q295 -85 295 -91Q295 -97 284 -108Q274 -120 260 -134Q230 -160 210 -182Q191 -203 176 -233Q160 -263 150 -297Q132 -363 132 -426Q132 -490 154 -546Q176 -602 214 -654Q252 -706 302 -751Q351 -796 407 -829Q527 -900 636 -900Q856 -900 893 -878Q899 -875 899 -867ZM54 578Q132 611 307 611Q452 611 548 553Q611 515 611 457Q611 391 480 302Q444 277 406 252L258 152Q242 164 214 180Q185 196 152 216Q119 237 84 261Q50 285 22 312Q-6 340 -24 370Q-41 401 -41 445Q-41 489 -16 524Q8 558 54 578ZM670 -644Q670 -851 535 -851Q461 -851 396 -770Q311 -660 282 -474Q273 -419 273 -378Q273 -338 280 -300Q286 -263 302 -232Q339 -158 412 -158Q459 -158 510 -210Q562 -263 590 -312Q617 -361 635 -415Q670 -520 670 -644Z"/><path id="t-a" d="M988 -876V-870Q988 -867 835 -151Q835 -119 858 -119Q873 -119 907 -154Q941 -190 998 -248L1022 -223Q1009 -197 944 -137Q767 27 708 27Q671 27 671 -36Q671 -66 679 -103L752 -439Q752 -450 744 -450Q735 -450 728 -442Q720 -433 704 -416Q689 -398 662 -370Q636 -341 609 -311Q533 -227 514 -204Q495 -182 476 -160Q456 -137 433 -112Q410 -87 384 -62Q359 -37 334 -18Q277 27 244 27Q210 27 191 0Q172 -26 172 -46V-70Q172 -76 174 -82L321 -774V-778Q321 -800 296 -800Q253 -800 166 -705Q147 -685 139 -678L120 -697Q140 -736 234 -812Q340 -898 394 -898Q424 -898 446 -874Q469 -851 469 -824Q469 -798 328 -133V-129Q328 -107 353 -107Q386 -107 477 -215Q500 -242 526 -272Q552 -302 578 -332Q634 -398 678 -451Q779 -574 798 -661L841 -860Q848 -900 873 -900H964Q988 -900 988 -876Z"/>'
TITLE_G = '<g fill="#E6ECF5"><use xlink:href="#t-0" transform="translate(0 0) scale(0.02148)"/><use xlink:href="#t-1" transform="translate(30.85 0) scale(0.02148)"/><use xlink:href="#t-2" transform="translate(51.33 0) scale(0.02148)"/><use xlink:href="#t-3" transform="translate(72.47 0) scale(0.02148)"/><use xlink:href="#t-4" transform="translate(101.77 0) scale(0.02148)"/><use xlink:href="#t-5" transform="translate(121 0) scale(0.02148)"/><use xlink:href="#t-6" transform="translate(154.69 0) scale(0.02148)"/><use xlink:href="#t-7" transform="translate(166.7 0) scale(0.02148)"/><use xlink:href="#t-8" transform="translate(186.42 0) scale(0.02148)"/><use xlink:href="#t-9" transform="translate(207.82 0) scale(0.02148)"/><use xlink:href="#t-a" transform="translate(226.36 0) scale(0.02148)"/><use xlink:href="#t-7" transform="translate(248.96 0) scale(0.02148)"/><use xlink:href="#t-9" transform="translate(268.68 0) scale(0.02148)"/><use xlink:href="#t-3" transform="translate(286.67 0) scale(0.02148)"/></g>'


def fmt(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return s if s not in ("-0", "") else "0"


class Pixel:
    def __init__(self, prefix):
        self.used, self.prefix = {}, prefix

    def width(self, text, s):
        return sum(GLYPHS.get(c, GLYPHS["?"])[1] for c in text) * s

    def text(self, text, x, y, s, fill, anchor="start", cls="", extra=""):
        w = self.width(text, s)
        x -= w / 2 if anchor == "middle" else (w if anchor == "end" else 0)
        out = []
        for c in text:
            d, adv = GLYPHS.get(c, GLYPHS["?"])
            if d:
                gid = self.used.setdefault(c, f"{self.prefix}-{len(self.used):x}")
                out.append(f'<use xlink:href="#{gid}" transform="translate({fmt(x)} {fmt(y)}) scale({fmt(s)})"/>')
            x += adv * s
        c_ = f' class="{cls}"' if cls else ""
        return f'<g fill="{fill}"{c_}{extra}>{"".join(out)}</g>'

    def defs(self):
        return "".join(f'<path id="{g}" d="{GLYPHS[c][0]}"/>' for c, g in self.used.items())


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def doc(w, h, defs, body, title, desc, style=""):
    rm = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t d">'
            f'<title id="t">{esc(title)}</title><desc id="d">{esc(desc)}</desc>'
            f'<style>{style}{rm}</style><defs>{defs}</defs>{body}</svg>')


# ---------------------------------------------------------------- GitHub API
def api(path):
    token = os.environ.get("LANG_TOKEN") or os.environ.get("GITHUB_TOKEN")
    req = urllib.request.Request("https://api.github.com" + path, headers={
        "Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "readme-graphics"})
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def language_totals():
    private = bool(os.environ.get("LANG_TOKEN"))
    repos, page = [], 1
    while True:
        path = (f"/user/repos?affiliation=owner&visibility=all&per_page=100&page={page}" if private
                else f"/users/{USER}/repos?type=owner&per_page=100&page={page}")
        batch = api(path)
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    repos = [r for r in repos if (INCLUDE_FORKS or not r["fork"]) and r["name"] not in EXCLUDE_REPOS]
    totals = {}
    for r in repos:
        for lang, n in api(f"/repos/{r['full_name']}/languages").items():
            if lang not in EXCLUDE_LANGS:
                totals[lang] = totals.get(lang, 0) + n
    return totals, len(repos), private


def shares(totals):
    total = sum(totals.values()) or 1
    rows = sorted(totals.items(), key=lambda kv: -kv[1])
    top, rest = rows[:TOP_N], rows[TOP_N:]
    out = [(k, 100 * v / total) for k, v in top]
    if rest:
        out.append(("Other", 100 * sum(v for _, v in rest) / total))
    return out


def pct(p):
    return "<0.1%" if 0 < p < 0.1 else f"{p:.1f}%"


# ---------------------------------------------------------------- languages.svg
def languages_svg(rows, repo_count, private, today, sample=False):
    P = Pixel("lg")
    W, x0, L, y0, pitch = 1000, 300, 540, 150, 46
    b = []
    n = len(rows)
    H = y0 + max(n, 1) * pitch + 46
    b.append(f'<rect width="{W}" height="{H}" rx="18" fill="{DUSK}"/>')
    b.append(f'<g transform="translate(56 86)">{TITLE_G}</g>')
    if sample:
        top1, top2 = "sample data", "not your repositories"
    elif not rows:
        top1, top2 = "not measured yet", ""
    else:
        noun = "repository" if repo_count == 1 else "repositories"
        top1 = f"{repo_count} {noun if private else 'public ' + noun}"
        top2 = f"updated {today:%d %b %Y}"
    b.append(P.text(top1, 944, 62, 1.5, HAZE, anchor="end"))
    if top2:
        b.append(P.text(top2, 944, 92, 1.5, HAZE, anchor="end"))
    style = []
    if rows:
        b.append(f'<path d="M{x0} {y0 - 22}V{y0 + n * pitch - 22}" stroke="{LINE}"/>')
        mx = max(p for _, p in rows) or 1
        for i, (lang, p) in enumerate(rows):
            cy = y0 + i * pitch
            other = lang == "Other"
            name = lang if P.width(lang, 1.5) <= x0 - 80 else lang[: int((x0 - 80) / 12) - 1] + "."
            b.append(P.text(name, 56, cy + 7, 1.5, HAZE if other else FROST))
            w = max(L * p / mx, 3)
            r = min(4, w)
            d = f"M{x0} {cy - 6}H{fmt(x0 + w - r)}a{r} {r} 0 0 1 {r} {r}v{12 - 2 * r}a{r} {r} 0 0 1 -{r} {r}H{x0}Z"
            delay = f"{0.15 + i * 0.08:.2f}s"
            b.append(f'<path class="b" d="{d}" fill="{HAZE if other else FROST}" style="animation-delay:{delay}"/>')
            b.append(P.text(pct(p), x0 + w + 14, cy + 7, 1.5, FROST, cls="v",
                            extra=f' style="animation-delay:{0.15 + i * 0.08 + 0.5:.2f}s"'))
        style.append(f".b{{transform-origin:{x0}px 0;animation:grow 1s cubic-bezier(.2,.8,.2,1) both}}"
                     "@keyframes grow{from{transform:scaleX(0)}to{transform:none}}"
                     ".v{animation:fade .4s ease-out both}@keyframes fade{from{opacity:0}to{opacity:1}}")
    else:
        b.append(P.text("measuring", 500, y0 + 10, 2, FROST, anchor="middle"))
    note = ("share of bytes of code, forks excluded" if rows
            else "the README's GitHub Action fills this in on its first run")
    b.append(P.text(note, 56, H - 26, 1.25, HAZE))
    if rows:
        listing = ", ".join(f"{k} {pct(p)}" for k, p in rows)
        desc = (f"Share of code by language across {repo_count} {'repository' if repo_count == 1 else 'repositories'}: {listing}."
                if not sample else f"Sample data: {listing}.")
    else:
        listing, desc = "", "Language share, waiting for its first update."
    return doc(W, H, P.defs() + TITLE_DEFS, "".join(b), "Code by language", desc, "".join(style)), listing


# ---------------------------------------------------------------- strip-photos.svg
def photo_files():
    exts = (".jpg", ".jpeg", ".png", ".webp")
    return sorted(f for f in glob.glob(os.path.join(PHOTO_DIR, "*")) if f.lower().endswith(exts))[:3]


def encode(path, w=750, h=500):
    from PIL import Image, ImageOps
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    im = ImageOps.fit(im, (w, h), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=78, optimize=True, progressive=True)
    return base64.b64encode(buf.getvalue()).decode()


def photos_svg(files, sample=False):
    P = Pixel("ph")
    W, H, FY, FW, FH = 1000, 310, 52, 300, 200
    FX = (28, 350, 672)
    holes = "".join(f'<rect x="{fmt(6.6 + i * 31.25)}" y="{y}" width="18" height="13" rx="2.5"/>'
                    for i in range(32) for y in (26.5, 270.5))
    defs = [f'<mask id="phm"><rect width="{W}" height="{H}" fill="#fff"/><g fill="#000">{holes}</g></mask>']
    b = [f'<rect width="{W}" height="{H}" rx="4" fill="{BASE}" mask="url(#phm)"/>',
         P.text("AV 400", 40, 18, 1.25, HAZE), P.text("selects", 140, 18, 1.25, HAZE),
         P.text("AV 400", 700, 18, 1.25, HAZE)]
    for i, fx in enumerate(FX):
        defs.append(f'<clipPath id="phc{i}"><rect width="{FW}" height="{FH}" rx="3"/></clipPath>')
        if i < len(files) and not sample:
            data = encode(files[i])
            art = (f'<image xlink:href="data:image/jpeg;base64,{data}" width="{FW}" height="{FH}" '
                   f'preserveAspectRatio="xMidYMid slice"/>')
        elif sample:
            art = (f'<rect width="{FW}" height="{FH}" fill="{FRAME}"/>'
                   f'<path d="M60 150l60-56 40 34 34-26 46 48z" fill="none" stroke="{HAZE}" stroke-opacity=".5" stroke-width="1.5"/>'
                   f'<circle cx="214" cy="62" r="13" fill="none" stroke="{HAZE}" stroke-opacity=".5" stroke-width="1.5"/>'
                   + P.text(f"{PHOTO_DIR}/0{i + 1}.jpg", FW / 2, 184, 1.25, HAZE, anchor="middle"))
        else:
            art = f'<rect width="{FW}" height="{FH}" fill="#121D33"/>'
        b.append(f'<g transform="translate({fx} {FY})"><g clip-path="url(#phc{i})">{art}</g></g>')
        n = 10 + i
        b.append(P.text(str(n), fx + 70, 302, 1.25, HAZE))
        b.append(P.text(f"▸{n}A", fx + 210, 302, 1.25, HAZE))
    return doc(W, H, P.defs() + "".join(defs), "".join(b), "Selects",
               "Photographs by Atharv Vatsal on a strip of film, frames 10 to 12 of the same roll.")


# ---------------------------------------------------------------- README markers
def put(readme, name, content):
    pat = re.compile(rf"(<!-- {name}:start -->)(.*?)(<!-- {name}:end -->)", re.S)
    if not pat.search(readme):
        print(f"warning: no <!-- {name}:start --> marker in README.md", file=sys.stderr)
    body = f"\n{content}\n" if content else "\n"
    return pat.sub(lambda m: m.group(1) + body + m.group(3), readme)


def main():
    sample = "--sample" in sys.argv
    placeholder = "--placeholder" in sys.argv
    out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else "assets"
    os.makedirs(out, exist_ok=True)
    today = datetime.datetime.now(datetime.timezone.utc).date()

    if sample:
        rows = shares({"Python": 46, "Jupyter Notebook": 21, "JavaScript": 12, "Rust": 9,
                       "TypeScript": 6, "C++": 3, "HTML": 2, "CSS": 1})
        svg, _ = languages_svg(rows, 0, False, today, sample=True)
        open(os.path.join(out, "languages.svg"), "w").write(svg)
        open(os.path.join(out, "strip-photos.svg"), "w").write(photos_svg([], sample=True))
        return
    if placeholder:
        svg, _ = languages_svg([], 0, False, today)
        open(os.path.join(out, "languages.svg"), "w").write(svg)
        return

    totals, count, private = language_totals()
    rows = shares(totals)
    svg, listing = languages_svg(rows, count, private, today)
    open(os.path.join(out, "languages.svg"), "w").write(svg)
    lang_img = (f'<img src="assets/languages.svg" width="100%" alt="Share of code by language across my '
                f'repositories: {esc(listing)}.">')

    files = photo_files()
    photo_img = ""
    if files:
        open(os.path.join(out, "strip-photos.svg"), "w").write(photos_svg(files))
        alt = PHOTO_ALT
        alt_file = os.path.join(PHOTO_DIR, "alt.txt")
        if os.path.exists(alt_file):
            alt = open(alt_file).read().strip().splitlines()[0] or PHOTO_ALT
        photo_img = f'<a href="{LINK}"><img src="assets/strip-photos.svg" width="100%" alt="{esc(alt)}"></a>'
    elif os.path.exists(os.path.join(out, "strip-photos.svg")):
        os.remove(os.path.join(out, "strip-photos.svg"))

    readme = open("README.md").read()
    readme = put(readme, "languages", lang_img)
    readme = put(readme, "photos", photo_img)
    open("README.md", "w").write(readme)
    print(f"{count} repo(s); {listing}; {len(files)} photo(s)")


if __name__ == "__main__":
    main()
