"""
Taxonomy Explorer: taxonomy_explorer.py

Author: Jared Cambridge
Date: November 24, 2025
Updated: February 22, 2026

Interactive command-line tool for exploring and comparing biological taxonomy
using NCBI's Entrez database.

Features:
    - Fetch complete taxonomic lineage (kingdom through species) for any organism
    - Compare taxonomic relationships between two species
    - Identify shared ancestry and points of evolutionary divergence
    - Export results to structured JSON files for further analysis

The program queries NCBI's taxonomy database via the Biopython Entrez interface,
parses the hierarchical lineage data, and presents it in a standardised format
across seven major taxonomic ranks.

Usage:
    python taxonomy_explorer.py

Version: 1.0.1
"""

from datetime import datetime

from cli_parser import parse_args, parse_species_names, get_user_input
from lineage import parse_lineage, compare_lineages

import config
import ncbi_api
import display
import export as exp

def handle_single_species(species_name: str, export: bool = True) -> None:
    """
    Handle workflow for a single species query.
    
    Fetches taxonomy data from NCBI, parses the lineage,
    displays results, and optionally exports to JSON.
    
    Args:
        species_name: Name of species to query
        export: Whether to export results to JSON file
    """
    # Fetch data from NCBI
    species_data = ncbi_api.get_species_data(species_name)
    if species_data is None:
        return
    
    # Parse the lineage
    lineage = parse_lineage(species_data["record"])
    if lineage is None:
        print(f"\nError: Could not parse taxonomy for '{species_name}'")
        return
    
    # Display results
    display.print_species_info(species_name, lineage)
    
    # Export to file
    if export:
        timestamp = datetime.now()
        filename = f"export_{species_name.replace(' ', '_')}_{timestamp.strftime(config.TIMESTAMP_FILE)}.json"
        output_file = config.EXPORT_PATH / filename

        exp.export_single_species(
            species_name=species_name,
            tax_id=species_data["tax_id"],
            lineage=lineage,
            output_file=output_file,
            timestamp=timestamp.strftime(config.TIMESTAMP_ISO)
        )

def handle_comparison(species1: str, species2: str, export: bool = True) -> None:
    """
    Handle workflow for comparing two species.
    
    Fetches taxonomy data for both species, parses their lineages,
    compares them, displays results, and optionally exports to JSON.
    
    Args:
        species1: First species name
        species2: Second species name
        export: Whether to export results to JSON file
    """
    # Fetch data for both species
    data1 = ncbi_api.get_species_data(species1)
    if data1 is None:
        return
    
    data2 = ncbi_api.get_species_data(species2)
    if data2 is None:
        return
    
    # Parse lineages
    lineage1 = parse_lineage(data1["record"])
    lineage2 = parse_lineage(data2["record"])
    
    if lineage1 is None or lineage2 is None:
        print("\nError: Could not parse taxonomy data")
        return
    
    # Display individual species
    display.print_species_info(species1, lineage1)
    display.print_species_info(species2, lineage2)

    # Compare and display
    comparison = compare_lineages(lineage1, lineage2, species1, species2)
    display.print_comparison(comparison, species1, species2)
    
    # Export to file
    if export:
        timestamp = datetime.now()
        filename = (
            f"export_{species1.replace(' ', '_')}_"
            f"{species2.replace(' ', '_')}_"
            f"{timestamp.strftime(config.TIMESTAMP_FILE)}.json"
        )
        output_file = config.EXPORT_PATH / filename
        
        species_data = {
            species1: {"tax_id": data1["tax_id"], "lineage": lineage1},
            species2: {"tax_id": data2["tax_id"], "lineage": lineage2}
        }

        exp.export_comparison(
            species_data=species_data,
            comparison=comparison,
            output_file=output_file,
            timestamp=timestamp.strftime(config.TIMESTAMP_ISO)
        )

def main() -> None:
    """
    Main program loop.
    
    Handles command-line arguments and interactive mode. Processes user input
    for single species lookups or species comparisons, displaying taxonomy
    information and exports results to JSON file unless disabled.
    """

    args = parse_args()

    if args.species:
        handle_single_species(args.species, export=args.export)
        print("Thank you for using Taxonomy Explorer...")
        return

    elif args.compare:
        species_list = parse_species_names(args.compare)
        handle_comparison(species_list[0], species_list[1], export=args.export)
        print("Thank you for using Taxonomy Explorer...")
        return

    else:
        print("\n" + "="*60)
        print("Taxonomy Explorer - NCBI Taxonomy Database Query Tool")
        print("="*60)

        export = input("Export results to JSON? (y/n): ").strip().lower() == "y"

        while True:
            user_input = get_user_input()
            
            if user_input.strip() == config.QUIT_COMMAND:
                print("\nExiting. Thanks for using Taxonomy Explorer...")
                break
            
            if not user_input.strip():
                print("Error: Please enter at least one species name\n")
                continue
            
            species_list = parse_species_names(user_input)
            
            if not species_list:
                print("Error: No valid species names provided\n")
                continue
            
            if len(species_list) == 1:
                handle_single_species(species_list[0], export=export)
                
            elif len(species_list) == 2:
                handle_comparison(species_list[0], species_list[1], export=export)
                
            else:
                print(f"Error: Please enter 1 or 2 species (you entered {len(species_list)})\n")

if __name__ == "__main__":
    main()