"""
Taxonomy Explorer: display.py

Functions for displaying taxonomy information to the console.
"""

from typing import Any

def print_species_info(species_name: str, lineage: dict[str, str]) -> None:
    """
    Print formatted taxonomy information for a species.
    
    Args:
        species_name: Name of the species
        lineage: Dictionary of taxonomic ranks
    """
    print()
    print(f"SPECIES: {species_name}")
    print("=" * 30)
    for rank, value in lineage.items():
        print(f"{rank.capitalize()}: {value}")
    print()

def print_differences(differences: list[dict[str, str]], name1: str, name2: str) -> None:
    """
    Helper to print rank differences between species.
    
    Args:
        differences: List of rank differences
        name1: First species name
        name2: Second species name
    """
    print("\nDifferences:")
    for diff in differences:
        rank = diff["rank"]
        val1 = diff[name1]
        val2 = diff[name2]
        print(f"  {rank.capitalize()}: {val1} vs {val2}")

def print_comparison(comparison: dict[str, Any], name1: str, name2: str) -> None:
    """
    Print comparison results between two species.
    
    Args:
        comparison: Comparison dict from compare_lineages()
        name1: First species name
        name2: Second species name
    """
    # Print comparison header
    print()
    print(f"COMPARISON: {name1} vs {name2}")
    print("=" * 50)
    # Print differences
    print_differences(comparison["differences"], name1, name2)

    # Print shared lineage
    if comparison["shared_ranks"]:
        formatted = [
            f"{item['rank'].capitalize()} ({item['value']})" 
            for item in comparison["shared_ranks"]
        ]
        result = " > ".join(formatted)
        print(f"\nShared Lineage: {result}\n")