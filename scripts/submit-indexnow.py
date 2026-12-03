#!/usr/bin/env python3
"""Submit the public sitemap (or homepage fallback) to IndexNow after deployment."""

import json
import os
import re
import time
import urllib.request
import urllib.error

from urllib.parse import urlparse
from pathlib import Path

import defusedxml.ElementTree as ET


USER_AGENT = "Chalamandra-DecoX-IndexNow/1.0"


def get_bytes(url, user_agent=USER_AGENT):
    req = urllib.request.Request(
        url,
        headers={"User-Agent": user_agent}
    )

    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.status, resp.read()


def sitemap_urls(xml_body, host):
    root = ET.fromstring(xml_body)

    urls = [
        element.text.strip()
        for element in root.iter()
        if element.tag.rsplit("}", 1)[-1] == "loc" and element.text
    ]

    if not urls:
        raise ValueError("Sitemap contains no <loc> URLs.")

    for url in urls:
        parsed = urlparse(url)

        if parsed.scheme != "https" or parsed.hostname != host:
            raise ValueError(
                f"Sitemap contains a URL outside the canonical host: {url}"
            )

    return urls


def main():
    host = os.environ["INDEXNOW_HOST"].strip().lower()
    base_url = os.environ["INDEXNOW_BASE_URL"].rstrip("/")
    key_file = Path(os.environ["INDEXNOW_KEY_FILE"])
    key = key_file.read_text(encoding="utf-8").strip()

    if not re.fullmatch(r"[a-f0-9]{32}", key):
        raise SystemExit(
            "IndexNow key must be a 32-character lowercase hexadecimal value."
        )

    if key_file.name != key + ".txt":
        raise SystemExit("IndexNow key filename must match the key value.")

    parsed_base = urlparse(base_url)

    if parsed_base.scheme != "https" or parsed_base.hostname != host:
        raise SystemExit(
            "INDEXNOW_BASE_URL must be HTTPS and match INDEXNOW_HOST."
        )

    key_url = f"{base_url}/{key}.txt"
    sitemap_url = f"{base_url}/sitemap.xml"

    last_error = None
    urls = None

    for attempt in range(1, 31):
        try:
            key_status, remote_key = get_bytes(key_url)

            if key_status != 200 or remote_key.decode("utf-8").strip() != key:
                raise ValueError(
                    "The public IndexNow key file does not match the repository key."
                )

            try:
                sitemap_status, sitemap_body = get_bytes(sitemap_url)

                if sitemap_status != 200:
                    raise ValueError(
                        f"Sitemap returned HTTP {sitemap_status}."
                    )

                urls = sitemap_urls(sitemap_body, host)

            except urllib.error.HTTPError as exc:
                if exc.code != 404:
                    raise

                print(
                    "Sitemap returned HTTP 404; submitting homepage only: "
                    f"{exc}"
                )
                urls = [base_url + "/"]

            break

        except Exception as exc:
            last_error = str(exc)

            if attempt < 30:
                print(
                    f"Waiting for public deployment ({attempt}/30): "
                    f"{last_error}"
                )
                time.sleep(10)

    else:
        raise SystemExit(
            f"Public IndexNow key is not ready: {last_error}"
        )

    payload = {
        "host": host,
        "key": key,
        "keyLocation": key_url,
        "urlList": urls,
    }

    request = urllib.request.Request(
        "https://api.indexnow.org/indexnow",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json; charset=utf-8"
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=30) as resp:
            status = resp.status
            body = resp.read().decode("utf-8", errors="replace")

    except urllib.error.HTTPError as exc:
        status = exc.code
        body = exc.read().decode("utf-8", errors="replace")

    print(
        f"IndexNow HTTP {status}; host={host}; "
        f"URLs submitted={len(urls)}"
    )

    if status not in (200, 202):
        raise SystemExit(
            f"IndexNow rejected the request: HTTP {status} {body}"
        )


if __name__ == "__main__":
    main()
