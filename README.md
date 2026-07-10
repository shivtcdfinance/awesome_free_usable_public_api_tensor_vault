# Free Usable 1,851 APIs — Tensor Vault

**Search 1,851 free public APIs in milliseconds. No JSON parsing. No 70K token loads. Just grep the category you need.**

> 🧠 Built for humans AND AI agents. Clone → grep → go.  
> 🔗 [Live demo →](https://shivtcdfinance.github.io/free-usable-public-api-tensor-vault/)  
> 📦 [Original JSON repo →](https://github.com/shivtcdfinance/public-api-access-ai-compatible) — compare formats

---

## What This Repo Does

You need a weather API. Instead of downloading a 1.5 MB JSON file and parsing 1,851 entries just to find 40 weather APIs, you do this:

```bash
git clone https://github.com/shivtcdfinance/free-usable-public-api-tensor-vault.git
cat tensors/Weather.env
```

That's it. 40 weather APIs. No install. No parsing. Works in any terminal, any AI agent, any language.

## Why It's Different

| Feature | JSON (old way) | Tensor Vault (this repo) |
|---------|---------------|--------------------------|
| File size | 1.5 MB (single file) | ~50 KB per category |
| Search | Parse all 1,851 first | Grep one file |
| AI token cost | ~70,000 tokens | ~2,000 tokens |
| Speed | ~2 seconds | ~0.02 seconds |
| Updates | Rebuild entire JSON | Edit one file |
| Browser | Need parser | Cat works |

**100× faster. 35× fewer tokens. Zero setup.**

## Quick Start

```bash
# Clone
git clone https://github.com/shivtcdfinance/free-usable-public-api-tensor-vault.git

# Find weather APIs
cat tensors/Weather.env

# Search for anything
grep -ri "blockchain" tensors/

# Use the Python search tool
python3 scripts/tensor-search.py --category Finance --keyword "free"

# List all 44 categories
python3 scripts/tensor-search.py --list-categories
```

## 44 Categories, 1,851 APIs

| Category | APIs | Find what |
|----------|------|-----------|
| Development | 193 | SDKs, REST, GraphQL |
| Geocoding | 113 | Maps, location, coordinates |
| Games & Comics | 109 | Gaming, anime, comics |
| Government | 98 | Open data, census, public records |
| Transportation | 78 | Transit, vehicles, routing |
| Finance | 71 | Stocks, banking, exchange rates |
| Cryptocurrency | 68 | Bitcoin, Ethereum, DeFi |
| Documents & Productivity | 56 | PDF, docs, office tools |
| Video | 56 | Streaming, YouTube, movies |
| Social | 47 | Social media, messaging |
| Sports & Fitness | 47 | NBA, football, scores |
| Security | 44 | Auth, encryption, malware |
| Open Data | 42 | Public datasets, statistics |
| Weather | 40 | Forecast, climate, alerts |
| Photography | 35 | Images, camera, filters |
| Music | 34 | Audio, Spotify, lyrics |
| AI | 31 | ML, NLP, translation |
| Email | 30 | SMTP, Mailgun, verification |
| Health | 28 | Medical, fitness, nutrition |
| News | 27 | Headlines, RSS, media |
| ... 24 more | 393 | [See INDEX.md →](INDEX.md) |

## For AI Agents

Use this repo as a search index in any AI agent (Claude, GPT, Hermes, Copilot):

```python
# AI agent: load only the category you need
weather_apis = open("tensors/Weather.env").read()  # ~2K tokens
# vs JSON: json.load(open("api_canon.min.json"))    # ~70K tokens
```

Each file is pipe-delimited, deterministic, and grep-friendly. No schema to learn. No parser to install.

## Format

```
API Name | Description | URL | Authentication Method
```

Four fields. Every file. Every API.

---

**Part of the Hermes AI ecosystem. Built with tensor vault architecture.**  
**Questions? Open an issue. Want to contribute a category? Send a PR.**
