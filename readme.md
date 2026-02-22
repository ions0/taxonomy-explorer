# Taxonomy Explorer

Interactive command-line tool for exploring and comparing biological taxonomy using NCBI's Entrez database.

**Author:** Jared Cambridge  
**Version:** 1.0.1  
**Last Updated:** February 22, 2026

## Description

Taxonomy Explorer allows you to query taxonomic lineages for individual species or compare the evolutionary relationships between two species. The program queries NCBI's taxonomy database via the Biopython Entrez interface, parses the hierarchical lineage data, and presents it in a standardised format across seven major taxonomic ranks (kingdom, phylum, class, order, family, genus, species).

## Features

- **Single Species Lookup**: Fetch complete taxonomic lineage for any organism
- **Species Comparison**: Compare taxonomic relationships between two species
- **Evolutionary Analysis**: Identify shared ancestry and points of evolutionary divergence
- **Data Export**: Export results to structured JSON files for further analysis
- **Interactive & CLI Modes**: Use interactive prompts or command-line arguments
- **Robust Error Handling**: Network retry logic and validation for reliable NCBI queries

## Installation

1. Clone this repository:
```bash
git clone https://github.com/ions0/taxonomy-explorer.git
cd taxonomy-explorer
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure your email (required by NCBI Entrez API):
   - Open `config.py`
   - Change `EMAIL = "your.email@example.com"` to your actual email address
   - NCBI requires a valid email for API access

## Usage

### Interactive Mode

Run the program without arguments:
```bash
python taxonomy_explorer.py
```

Then enter species names at the prompt:

**Single Species Query:**
```
Enter Species Name: Homo sapiens
```

**Compare Two Species:**
```
Enter Species Name: Homo sapiens, Pan troglodytes
```

**Exit Program:**
```
Enter Species Name: q
```

### Command-Line Mode

Query a single species:
```bash
python taxonomy_explorer.py -s "Homo sapiens"
```

Compare two species:
```bash
python taxonomy_explorer.py -c "Homo sapiens, Pan troglodytes"
```

Suppress JSON export:
```bash
python taxonomy_explorer.py -s "Homo sapiens" --no-export
```

View version:
```bash
python taxonomy_explorer.py -v
```

## Example Output

Single species query:
```
SPECIES: Homo Sapiens
=============================
Kingdom: Metazoa
Phylum: Chordata
Class: Mammalia
Order: Primates
Family: Hominidae
Genus: Homo
Species: sapiens
```

Species comparison:
```
SPECIES: Homo Sapiens
=============================
Kingdom: Metazoa
Phylum: Chordata
Class: Mammalia
Order: Primates
Family: Hominidae
Genus: Homo
Species: sapiens

SPECIES: Pan Troglodytes
=============================
Kingdom: Metazoa
Phylum: Chordata
Class: Mammalia
Order: Primates
Family: Hominidae
Genus: Pan
Species: troglodytes

COMPARISON: Homo Sapiens vs Pan Troglodytes
==================================================

Differences:
  Genus: Homo vs Pan
  Species: sapiens vs troglodytes

Shared Lineage: Kingdom (Metazoa) > Phylum (Chordata) > Class (Mammalia) > Order (Primates) > Family (Hominidae)
```

## Export Format

Results are automatically exported to the `exports/` directory as JSON files with ISO 8601 timestamps. Each export contains:

- **Metadata**: Query type, timestamp, species count
- **Species Data**: Taxonomy ID and lineage for each species
- **Comparison**: Shared ranks, divergence point, and differences (for comparison queries)

Example JSON structure:
```json
{
    "metadata": {
        "timestamp": "2025-12-09T15:30:45",
        "query_type": "comparison",
        "species_count": 2
    },
    "species_data": {
        "Homo Sapiens": {
            "tax_id": "9606",
            "taxonomy": {...}
        }
    },
    "comparison": {
        "shared_ranks": [...],
        "divergence_rank": "genus"
    }
}
```

## Requirements

- Python 3.8+
- Biopython 1.81+
- Active internet connection (for NCBI database access)

## Project Structure

```
taxonomy-explorer/
├── taxonomy_explorer.py    # Main program loop and workflow handlers
├── config.py               # Configuration settings and constants
├── ncbi_api.py             # NCBI Entrez database interaction
├── lineage.py              # Taxonomy data parsing and comparison logic
├── cli_parser.py           # CLI argument parsing and user input handling
├── display.py              # Console output formatting
├── export.py               # JSON export functionality
├── requirements.txt        # Python dependencies
└── exports/                # Directory for exported JSON files
```

## Contact

Jared Cambridge

Project Link: [https://github.com/ions0/taxonomy-explorer](https://github.com/ions0/taxonomy-explorer)
