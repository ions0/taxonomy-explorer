"""
Taxonomy Explorer: lineage.py

Functions for parsing taxonomy data.
"""

from typing import Any

import config

def parse_lineage(tax_record: list[dict[str, Any]]) -> dict[str, str] | None:
    """
    Extract taxonomic ranks from NCBI record.
    
    Takes the raw NCBI record and pulls out the ranks we care about
    (kingdom, phylum, class, etc.), filling in '-' for missing ranks.
    
    Args:
        tax_record: Raw record from NCBI Entrez.efetch()
        
    Returns:
        Dictionary with rank names as keys and taxonomic names as values,
        or None if parsing fails
    """
    if not tax_record or not isinstance(tax_record, list):
        print("\nError: Invalid taxonomy record format")
        return None
    
    try:
        temp_map = {}
        entry = tax_record[0]
        lineage_list = entry["LineageEx"]

        for item in lineage_list:
            rank = item["Rank"]
            name = item["ScientificName"]
            if rank in config.RANKS:
                temp_map[rank] = name

        current_rank = entry["Rank"]
        current_name = entry["ScientificName"]

        if current_rank in config.RANKS:
            # For species, extract just the species epithet (second word)
            # Example: "Homo sapiens" becomes "sapiens"
            # If only one word, use the full name
            name_parts = current_name.split(" ")
            temp_map[current_rank] = name_parts[1] if len(name_parts) > 1 else name_parts[0]

        # Build final taxonomy dict with all ranks (use '-' for missing)
        taxonomy = {}
        for rank in config.RANKS:
            taxonomy[rank] = temp_map.get(rank, "-")

        return taxonomy

    except (KeyError, IndexError, TypeError) as e:
        print(f"\nError parsing taxonomy data: {e}")
        return None


def compare_lineages(
    lineage1: dict[str, str], 
    lineage2: dict[str, str], 
    name1: str, 
    name2: str
) -> dict[str, Any]:
    """
    Compare two taxonomic lineages and find similarities/differences.
    
    Args:
        lineage1: First species' lineage dict
        lineage2: Second species' lineage dict
        name1: First species' name
        name2: Second species' name
        
    Returns:
        Dictionary with comparison results:
        - shared_ranks: List of ranks they have in common
        - last_common_rank: Most specific rank they share
        - divergence_rank: First rank where they differ
        - differences: List of all differences
    """
    shared_ranks = []
    differences = []
    last_common_rank = None
    divergence_rank = None
    
    for rank in config.RANKS:
        value1 = lineage1.get(rank, "-")
        value2 = lineage2.get(rank, "-")

        if value1 != value2:
            differences.append({
                "rank": rank,
                name1: value1,
                name2: value2
            })

            if divergence_rank is None:
                divergence_rank = rank

        elif value1 == value2 and value1 != "-":
            shared_ranks.append({"rank": rank, "value": value1})
            last_common_rank = rank

    return {
        "shared_ranks": shared_ranks,
        "last_common_rank": last_common_rank,
        "divergence_rank": divergence_rank,
        "differences": differences,
    }

