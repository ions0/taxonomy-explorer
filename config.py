"""
Taxonomy Explorer: config.py

Configuration settings for taxonomy explorer.
"""

from pathlib import Path

# Paths
SCRIPT_PATH = Path(__file__).resolve().parent
EXPORT_PATH = SCRIPT_PATH / "exports"
EXPORT_PATH.mkdir(parents=True, exist_ok=True)

# NCBI settings - User must set email before running
EMAIL = "your.email@example.com"
DB_NAME = "taxonomy"

# Taxonomy ranks (ordered from broadest to most specific)
RANKS = ["kingdom", "phylum", "class", "order", "family", "genus", "species"]

# User interface
SPECIES_SEP = ","
QUIT_COMMAND = "q"

# Export formats
TIMESTAMP_FILE = "%Y_%m_%d_%H%M%S"
TIMESTAMP_ISO = "%Y-%m-%dT%H:%M:%S"