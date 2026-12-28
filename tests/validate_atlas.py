#!/usr/bin/env python3
"""Validate us-home-permit-rules-atlas overlays.json, index.html, disclaimers, and strict exclusions."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
HELD_STATES = {"UT", "NJ", "CT", "RI", "ID"}
EXCLUDED_OVERLAYS = {
    "az-phoenix__work-exempt-from-permit-building-and-electrical",
    "ca-san-francisco__work-exempt-from-permit-interior-roof-and-exterior",
    "fl-tampa__work-exempt-and-express-permits",
    "mn-minneapolis__work-exempt-from-permit-exterior-and-interior",
    "ca-sacramento__minor-permits-no-plans-required",
    "fl-orlando__residential-permitting-plans-and-product-approvals",
}


def main() -> int:
    ov_path = ROOT / "site/overlays.json"
    html_path = ROOT / "site/index.html"
    assert ov_path.is_file() and html_path.is_file()

    ov_raw = ov_path.read_text(encoding="utf-8")
    assert not re.findall(r"\$\d[\d,\.]*", ov_raw), "Dollar figure in overlays.json"
    assert "cornell" not in ov_raw.lower(), "Cornell found in overlays.json"

    doc = json.loads(ov_raw)
    overlays = doc["overlays"]
    assert doc["total_overlays"] == 71 and len(overlays) == 71
    states = {o["state"] for o in overlays}
    cities = {(o["city"], o["state"]) for o in overlays}
    assert len(states) == 46 and "DC" in states and not (states & HELD_STATES), f"Unexpected jurisdictions: {states}"
    assert len(cities) == 57, f"Expected 57 cities, got {len(cities)}"
    assert not ({o["overlay_id"] for o in overlays} & EXCLUDED_OVERLAYS), "Excluded overlay present"

    for o in overlays:
        assert o["license"] == "CC-BY-4.0"
        assert "not legal advice" in o["public_disclaimer"]
        assert "InstaBids does not check, verify, or require contractor licenses or insurance." in o["public_disclaimer"]
        assert len(o["source_urls"]) >= 1
        for u in o["source_urls"]:
            p = urlparse(u)
            host = (p.hostname or "").lower()
            assert p.scheme == "https" and (
                host.endswith(".gov") or host.endswith(".fl.us") or host in {"flrules.org", "www.davenportiowa.com", "www.houstonpermittingcenter.org", "dallascityhall.com", "www.denvergov.org"}
            ), f"Non-official source URL: {u}"

    html = html_path.read_text(encoding="utf-8")
    for m in re.finditer(r"<a\b[^>]*href=[\"']https://instabids\.ai[^\"']*[\"'][^>]*>", html, flags=re.I):
        tag = m.group(0)
        assert 'rel="nofollow noopener noreferrer"' in tag, f"Missing rel=nofollow noopener noreferrer on: {tag}"
    assert not re.findall(r"\$\d[\d,\.]*", html), "Dollar figure in index.html"
    assert not re.search(
        r"\b(verified|approved|vetted|screened|licensed|guaranteed|backed by)\b",
        html,
        flags=re.I,
    ), "Prohibited word in index.html"

    print(f"ATLAS_VALIDATED overlays={len(overlays)} states={len(states)} cities={len(cities)} exports=csv,json,markdown")
    return 0


if __name__ == "__main__":
    sys.exit(main())
