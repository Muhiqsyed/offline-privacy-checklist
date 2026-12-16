"""Review explicitly declared, synthetic document-sharing metadata."""
import argparse
import json
from pathlib import Path

FIELDS = {"audience", "comments", "hidden_rows", "author_metadata"}

def review(data):
    if type(data) is not dict or set(data) != FIELDS:
        raise ValueError("Manifest must contain exactly the four documented fields.")
    audience = data["audience"]
    if audience not in ("private", "team", "public"):
        raise ValueError("Invalid audience.")
    findings = []
    labels = {
        "comments": "Review comments before sharing.",
        "hidden_rows": "Review hidden rows before sharing.",
        "author_metadata": "Review embedded author information before sharing.",
    }
    for item, message in labels.items():
        choice = data[item]
        if type(choice) is bool:
            if choice:
                findings.append(message)
        elif choice is None:
            findings.append(f"Verify presence of {item.replace('_', ' ')}.")
        else:
            raise ValueError("Checks must be true, false, or null.")
    if audience == "public":
        findings.append("Confirm that public access is intended.")
    return findings

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="Explicitly selected synthetic or sanitized JSON manifest")
    args = parser.parse_args()
    try:
        with args.manifest.open("rb") as source:
            raw = source.read(4097)
        if len(raw) > 4096:
            raise ValueError("Manifest exceeds 4096 bytes.")
        findings = review(json.loads(raw.decode("utf-8-sig")))
    except (OSError, ValueError):
        # Avoid echoing file paths or raw contents from errors.
        parser.exit(2, "Could not review manifest. Check the filename and documented schema.\n")
    print("Sharing checklist (declared metadata only)")
    for finding in findings:
        print(f"- {finding}")
    if not findings:
        print("- No flags in the supplied metadata. This is not a privacy guarantee.")

if __name__ == "__main__":
    main()
