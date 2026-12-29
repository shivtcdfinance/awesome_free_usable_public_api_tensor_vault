# Tensor Vault Index — 1,851 Free APIs

## Domain Map

| Domain | Category File | APIs | Key Tags |
|--------|--------------|------|----------|
| **🖥 Dev & Data** | `Development.env` | 193 | #api #sdk #rest #graphql |
| **🗺 Geo** | `Geocoding.env` | 113 | #maps #location #coordinates |
| **🎮 Games** | `Games-Comics.env` | 109 | #gaming #comics #anime |
| **🏛 Gov** | `Government.env` | 98 | #open-data #public #census |
| **🚌 Transport** | `Transportation.env` | 78 | #transit #vehicles #routing |
| **💰 Finance** | `Finance.env` | 71 | #stocks #crypto #banking #exchange |
| **🪙 Crypto** | `Cryptocurrency.env` | 68 | #bitcoin #ethereum #blockchain #defi |
| **🎬 Media** | `Video.env` | 56 | #streaming #youtube #movies |
| **📄 Productivity** | `Documents-Productivity.env` | 56 | #pdf #docs #office |
| **👥 Social** | `Social.env` | 47 | #social-media #messaging |
| **🏅 Sports** | `Sports-Fitness.env` | 47 | #sports #fitness #nba #football |
| **🔒 Security** | `Security.env` | 44 | #auth #encryption #malware |
| **📊 Open Data** | `Open-Data.env` | 42 | #datasets #public #government |
| **🌤 Weather** | `Weather.env` | 40 | #weather #climate #forecast |
| **🎵 Music** | `Music.env` | 34 | #music #audio #spotify |
| **📷 Photography** | `Photography.env` | 35 | #photos #images #camera |
| **🤖 AI** | `Ai.env` | 32 | #ai #ml #nlp #translation |
| **📧 Email** | `Email.env` | 30 | #email #smtp #mailgun |
| **🏥 Health** | `Health.env` | 28 | #health #medical #fitness |
| **📰 News** | `News.env` | 27 | #news #headlines #rss |

*44 categories total. Full list in `tensors/` directory.*

## Search Patterns (grep-friendly)

```bash
# Find APIs by category
grep -l "crypto" tensors/*.env             # Which categories have crypto?
grep "free" tensors/Finance.env            # Free finance APIs
grep -i "blockchain" tensors/*.env         # All blockchain APIs

# Find APIs by auth type
grep "no-auth" tensors/*.env               # No-auth APIs (easiest to use)
grep "apikey" tensors/*.env                # API key required
grep "OAuth" tensors/*.env                 # OAuth required

# Count APIs
wc -l tensors/Finance.env                  # Lines in finance
grep -c "|" tensors/Ai.env                 # Count AI APIs

# Search ALL categories (fast — 50KB files, not 1.5MB JSON)
for f in tensors/*.env; do grep -l "keyword" "$f"; done
```

## Quick Reference

| Need | Open this |
|------|-----------|
| Stock/crypto APIs | `tensors/Finance.env` + `tensors/Cryptocurrency.env` |
| Maps & location | `tensors/Geocoding.env` |
| AI/ML/NLP | `tensors/Ai.env` |
| PDF/document tools | `tensors/Documents-Productivity.env` |
| Sports data | `tensors/Sports-Fitness.env` |
| Weather data | `tensors/Weather.env` |
| Government datasets | `tensors/Government.env` + `tensors/Open-Data.env` |
| Everything (fallback) | `tensors/full-catalog.env` |

## Format

Each line: `API Name | Description | URL | Auth Method`

- **Name:** Human-readable API name
- **Description:** What it does (100 chars)
- **URL:** Direct link to the API
- **Auth:** `no-auth`, `apikey`, `OAuth`, or `unknown`
