"""
Taxonomy Explorer: ncbi_api.py

Functions for interacting with NCBI's Entrez database.
"""

from urllib.error import HTTPError
from typing import Any

from Bio import Entrez

import config

def search_species(species_name: str) -> str | None:
    """
    Search NCBI for a species and return its taxonomy ID.
    Includes basic retry logic for transient network errors.

    Args:
        species_name: Name of the species to search for
        
    Returns:
        Taxonomy ID string, or None if not found or on error
    
    Raises:
        Prints error messages for network issues or NCBI unavailability
    """
    if not species_name or not species_name.strip():
        print("\nError: Species name cannot be empty")
        return None

    for attempt in range(2): # Try twice
        try:
            Entrez.email = config.EMAIL
            handle = Entrez.esearch(db=config.DB_NAME, term=species_name)
            record = Entrez.read(handle)
            handle.close()

            if not record["IdList"]:
                print(f"\nError: Species \"{species_name}\" not found in NCBI database")
                return None

            return record["IdList"][0]
        
        except HTTPError as e:
            if attempt == 1:
                print(f"\nError: Network error connecting to NCBI: {e}")
                return None
            print(f"Connection issue, retrying...")

        except Exception as e:
            print(f"\nError: Unexpected error searching NCBI: {e}")
            return None
    
    return None

def fetch_taxonomy_record(tax_id: str) -> list[dict[str, Any]] | None:
    """
    Fetch the full taxonomy record from NCBI.
    
    Args:
        tax_id: The taxonomy ID to fetch
        
    Returns:
        Taxonomy record list, or None if error occurs
    """
    if not tax_id:
        print("\nError: Taxonomy ID cannot be empty")
        return None

    try:
        handle = Entrez.efetch(db=config.DB_NAME, id=tax_id)
        tax_record = Entrez.read(handle)
        handle.close()
        return tax_record

    except HTTPError as e:
        print(f"\nError: Network error fetching taxonomy data: {e}")
        return None 
    except Exception as e:
        print(f"\nError: Could not fetch taxonomy record: {e}")
        return None


def get_species_data(species_name: str) -> dict[str, Any] | None:
    """
    Get complete taxonomy data for a species.
    
    This combines search and fetch into one convenient function.
    Requires active internet connection to access NCBI database.
    
    Args:
        species_name: Name of the species
        
    Returns:
        Dictionary with 'name', 'tax_id', and 'record' keys,
        or None if species not found or on error
    """
    tax_id = search_species(species_name)
    if tax_id is None:
        return None
    
    record = fetch_taxonomy_record(tax_id)
    if record is None:
        print(f"\nError: Could not fetch data for '{species_name}'")
        return None

    return {
        "name": species_name,
        "tax_id": tax_id,
        "record": record
    }