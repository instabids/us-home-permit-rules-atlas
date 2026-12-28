# U.S. Municipal Home Permit Rules Atlas (`instabids/us-home-permit-rules-atlas`)

Zero-dependency, zero-cookie static civic-data explorer for all **76 published flagship municipal `.gov` residential permit overlays across 45 U.S. states + DC and 62 cities** from the **Open Home Quote Standard (OHQS v1.12.0)** — designed for journalists, researchers, developers, and homeowners.

Maintained openly by **InstaBids Labs, Inc.** ([instabids.ai](https://instabids.ai)).

- **Live Interactive Atlas (GitHub Pages):** [instabids.github.io/us-home-permit-rules-atlas](https://instabids.github.io/us-home-permit-rules-atlas/)
- **Live Coverage Matrix on `instabids.ai`:** [instabids.ai/us/scope-checklists/coverage](https://instabids.ai/us/scope-checklists/coverage)
- **2027 U.S. Home Permit Complexity & Code-Cliff Index:** [instabids.ai/us/research/2027-us-home-permit-complexity-and-code-cliff-index](https://instabids.ai/us/research/2027-us-home-permit-complexity-and-code-cliff-index)
- **Upstream OHQS v1.12.0 Standard & Datasets:** [instabids/open-home-quote-standard](https://github.com/instabids/open-home-quote-standard) · [instabids/open-home-datasets](https://github.com/instabids/open-home-datasets)

## Features

- Filter all **76 overlays across 45 U.S. states + DC and 62 cities** by state, trade, keyword, or statutory scope (`State Statute + Local` vs `Municipal Department`).
- Toggle **English / Español** summaries, expand full submittal checklists, technical rules, verbatim official `.gov` quotes, and SHA-256 source-capture hashes.
- **1-Click Export:** Download **CSV**, download **JSON**, or copy a **Markdown Table** of the active filtered view, preserving official `.gov` citations and verbatim public disclaimers.
- Zero cookies, zero API keys, zero telemetry, and zero invented dollar prices.

## Validation

```bash
python3 tests/validate_atlas.py
```

## Licenses

- **Atlas HTML/CSS/JS Code & Validation Script:** [MIT License](LICENSE)
- **Municipal Permit Overlay Snapshot (`site/overlays.json`):** [CC BY 4.0](DATA-LICENSE.md)
