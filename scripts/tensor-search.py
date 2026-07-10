#!/usr/bin/env python3
"""
Tensor Vault Search — Query the 1,851 API tensor vault.

Usage:
    python3 tensor-search.py --category Finance
    python3 tensor-search.py --keyword "blockchain"
    python3 tensor-search.py --category AI --keyword "free"
    python3 tensor-search.py --auth "no-auth"
    python3 tensor-search.py --list-categories
"""

import argparse
import os
import time
from pathlib import Path

TENSOR_DIR = Path(__file__).parent.parent / "tensors"

def list_categories():
    """List all available category files with API counts."""
    files = sorted(f for f in TENSOR_DIR.glob("*.env") if f.name != "full-catalog.env")
    for f in files:
        count = sum(1 for l in f.read_text().splitlines() if '|' in l and not l.startswith('#'))
        print(f"{f.stem:<35s} {count:>4d} APIs")
    print(f"\nTotal: {len(files)} categories")

def search(category=None, keyword=None, auth=None):
    """Search APIs by category, keyword, and/or auth method."""
    files = [TENSOR_DIR / f"{category}.env"] if category else sorted(TENSOR_DIR.glob("*.env"))
    
    start = time.time()
    results = []
    
    for f in files:
        if not f.exists() or f.name == "full-catalog.env":
            continue
        for line in f.read_text().splitlines():
            if not line.strip() or line.startswith('#'):
                continue
            if '|' not in line:
                continue
            
            parts = [p.strip() for p in line.split('|')]
            if len(parts) < 4:
                continue
            
            name, desc, url, api_auth = parts[0], parts[1], parts[2], parts[3]
            
            # Apply filters
            if keyword and keyword.lower() not in line.lower():
                continue
            if auth and auth.lower() != api_auth.lower():
                continue
            
            results.append({
                'category': f.stem,
                'name': name,
                'desc': desc,
                'url': url,
                'auth': api_auth
            })
    
    elapsed = (time.time() - start) * 1000  # ms
    
    # Output
    if not results:
        print(f"No results found.")
        print(f"Search time: {elapsed:.1f}ms")
        return
    
    # Show results
    for i, r in enumerate(results, 1):
        print(f"[{i}] {r['name']}")
        print(f"    Category: {r['category']}")
        print(f"    {r['desc']}")
        print(f"    {r['url']}")
        print(f"    Auth: {r['auth']}")
        print()
    
    # Stats
    print(f"---")
    print(f"Found: {len(results)} APIs")
    print(f"Search time: {elapsed:.1f}ms")
    print(f"Files scanned: {len(files)}")
    
    # Token comparison
    full_json_size = (TENSOR_DIR / "full-catalog.env").stat().st_size
    category_size = sum(f.stat().st_size for f in files if f.name != "full-catalog.env")
    print(f"\n💰 Token comparison vs JSON:")
    print(f"   JSON approach: ~70,000 tokens to load all 1,851")
    print(f"   Vault approach: ~{category_size // 25:,} tokens to load scanned categories")
    print(f"   Savings: {int((1 - category_size / full_json_size) * 100)}% fewer tokens")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Tensor Vault API Search")
    parser.add_argument("--category", "-c", help="Category to search (e.g., Finance, AI)")
    parser.add_argument("--keyword", "-k", help="Keyword to search for")
    parser.add_argument("--auth", "-a", help="Filter by auth method (no-auth, apikey, OAuth)")
    parser.add_argument("--list-categories", "-l", action="store_true", help="List all categories")
    
    args = parser.parse_args()
    
    if args.list_categories:
        list_categories()
    elif args.category or args.keyword or args.auth:
        search(args.category, args.keyword, args.auth)
    else:
        parser.print_help()
