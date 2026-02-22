"""
Taxonomy Explorer: export.py

Functions for exporting taxonomy data to files.
"""

import json

from pathlib import Path
from typing import Any

def export_single_species(species_name: str, tax_id: str, lineage: dict[str, str], output_file: Path, timestamp: str) -> None:
    """
    Export single species data to JSON file.
    
    Args:
        species_name: Name of the species
        tax_id: NCBI taxonomy ID
        lineage: Parsed lineage dictionary
        output_file: Path object for output file
        timestamp: ISO format timestamp string
    """
    if not species_name or not tax_id or not lineage:
        print("\nError: Invalid species data - cannot export")
        return

    export_data = {
        "metadata": {
            "timestamp": timestamp,
            "query_type": "single",
            "species_count": 1
        },
        "species_data": {
            species_name: {
                "tax_id": tax_id,
                "taxonomy": lineage
            }
        }
    }

    print(f"\nExporting taxonomy data for: {species_name}")
    write_json(export_data, output_file)

def export_comparison(
    species_data: dict[str, dict[str, Any]], 
    comparison: dict[str, Any], 
    output_file: Path, 
    timestamp: str
) -> None:
    """
    Export species comparison to JSON file.
    
    Args:
        species_data: Dict mapping species names to their lineage and tax_id
        comparison: Comparison results from compare_lineages()
        output_file: Path object for output file
        timestamp: ISO format timestamp string
    """
    if not species_data or not comparison:
        print("\nError: Invalid species data - cannot export")
        return

    # Format species data
    formatted_species = {}
    for name, data in species_data.items():
        formatted_species[name] = {
            "tax_id": data["tax_id"],
            "taxonomy": data["lineage"]
        }
    
    export_data = {
        "metadata": {
            "timestamp": timestamp,
            "query_type": "comparison",
            "species_count": len(species_data)
        },
        "species_data": formatted_species,
        "comparison": comparison
    }
    
    species_list = ", ".join(species_data.keys())
    print(f"\nExporting comparison data for: {species_list}")
    write_json(export_data, output_file)

def write_json(data: dict[str, Any], output_file: Path) -> None:
    """
    Write data to JSON file.
    
    Args:
        data: Data to write
        output_file: Path object for output file
    """
    try:
        with open(output_file, "w") as f:
            json.dump(data, f, indent=4)
        print(f"Results exported to: {output_file}")

    except (IOError, OSError) as e:
        print(f"\nError: Could not write to file: {e}")
    except Exception as e:
        print(f"\nUnexpected error exporting data: {e}")