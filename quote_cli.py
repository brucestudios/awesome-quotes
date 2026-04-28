#!/usr/bin/env python3
"""
Quote CLI - Fetch and display random inspirational quotes.
"""

import requests
import sys
import argparse

def fetch_quote():
    """Fetch a random quote from the quotable API."""
    try:
        response = requests.get("https://api.quotable.io/random", timeout=5)
        response.raise_for_status()
        data = response.json()
        return f'"{data["content"]}" — {data["author"]}'
    except requests.RequestException as e:
        return f"Error fetching quote: {e}"

def main():
    parser = argparse.ArgumentParser(description="Fetch and display a random inspirational quote.")
    parser.add_argument(
        "-n", "--number", type=int, default=1, help="Number of quotes to fetch (default: 1)"
    )
    args = parser.parse_args()

    for _ in range(args.number):
        print(fetch_quote())
        print()  # Blank line between quotes

if __name__ == "__main__":
    main()