"""
Taxonomy Explorer: cli_parser.py

Functions for parsing taxonomy data.
"""

import argparse
from typing import Any

import config

def get_user_input() -> str:
    """Get species name(s) from user."""
    prompt = f"\nEnter Species Name (Separate with '{config.SPECIES_SEP}' or '{config.QUIT_COMMAND}' to quit): "
    return input(prompt)


def parse_species_names(input_string: str) -> list[str]:
    """
    Parse comma-separated species names.
    
    Args:
        input_string: Raw input from user
        
    Returns:
        List of cleaned species names
    """
    species = input_string.split(config.SPECIES_SEP)
    cleaned = [s.strip() for s in species if s.strip()]
    return [s.title() for s in cleaned]

def validate_comparison(value: str) -> str:
    """
    Validate that exactly 2 species are provided for comparison.
    
    The comparison feature requires exactly two species to analyse their
    taxonomic relationship and find shared ancestry and divergence points.
    
    Args:
        value: Comma-separated species names from command line
        
    Returns:
        The validated input string
        
    Raises:
        argparse.ArgumentTypeError if not exactly 2 species provided
    """
    species = [s.strip() for s in value.split(",") if s.strip()]
    if len(species) != 2:
        raise argparse.ArgumentTypeError(
            "Please provide exactly 2 species separated by comma. "
            "Example: python main.py -c \"cat, dog\" "
            "or python main.py --compare \"polar bear, panda bear\""
        )
    return value

def parse_args() -> argparse.Namespace:
    """
    Parse command-line arguments.
    
    Returns:
        Namespace object with parsed arguments
    """
    parser = argparse.ArgumentParser(
        description="Explore and compare biological taxonomy"
    )

    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "-s",
        "--species",
        type=str,
        help="Name of a single species to lookup."
    )
    group.add_argument(
        "-c",
        "--compare",
        type=validate_comparison,
        metavar="SPECIES1,SPECIES2",
        help="Compare two species (Quote enclosed, comma-separated) (e.g., -c \"cat, dog\")."
    )
    parser.add_argument(
        "--no-export",
        action="store_false",
        dest="export",
        help="Do not export results to json file."
    )
    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version="Taxonomy Explorer 1.0.1, Author: Jared Cambridge"
    )

    return parser.parse_args()