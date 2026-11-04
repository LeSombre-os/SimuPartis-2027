#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit des sources déclarées dans data/sources.py (URLs programmes)."""
import urllib.error
import urllib.request

from data import partis_position
from data import sources


def check_url(url, timeout=10):
    req = urllib.request.Request(url, method="HEAD")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return getattr(resp, "status", None) or resp.getcode()
    except urllib.error.HTTPError as e:
        return e.code
    except Exception as e:
        return f"ERR:{type(e).__name__}"


def main():
    programmes = sources.SOURCES.get("programmes", [])
    print(f"Programmes (sources.py): {len(programmes)}")
    print(f"Partis positions: {len(getattr(partis_position, 'PARTIS_POSITIONS', {}))}")
    for item in programmes:
        status = check_url(item["url"])
        print(f"{item['label']}: {status}")


if __name__ == "__main__":
    main()
