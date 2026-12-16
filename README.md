# Offline Privacy Checklist

AI-assisted portfolio demo. Turns four manually declared properties into a review checklist before sharing a document. It never opens the document itself and needs no network or credentials.

## Try it on Windows

Use Python 3.9 or newer. From this directory in PowerShell:

```powershell
py checklist.py example.json
py -m unittest -v
```

Sample output:

```text
Sharing checklist (declared metadata only)
- Review comments before sharing.
- Verify presence of author metadata.
- Confirm that public access is intended.
```

## Input and limits

Only supply an explicitly selected UTF-8 JSON manifest (up to 4 KiB) containing fictional or sanitized metadata. The required keys are `audience` (private, team, or public), `comments`, `hidden_rows` and `author_metadata`. Each of the last three accepts true (known present), false (known absent), or null (unknown). No filenames, attachments, identities or secrets belong in the manifest.

The tool reviews the declarations, not actual access permissions or file contents. No flags does not mean sharing is safe. The report goes to the terminal; it does not modify the manifest or anything being shared.
