# File Integrity Checker

This is a simple tool to monitor a folder and verify if any files inside it have been changed, deleted, or if new files have been added.

## How it works
It uses **SHA256 hashing**, which is a way to create a unique fingerprint (or summary) of a file's contents. If someone changes even a single letter in a file, its unique fingerprint completely changes. 

The tool has two main actions:
1. **Generate**: Scans your files and saves their unique fingerprints to a file called `baseline.json`. This acts as a safe, trusted snapshot.
2. **Verify**: Scans your files again and compares the new fingerprints to the trusted ones stored in `baseline.json`.

## How to use it

To run the program, use your terminal or command prompt.

### 1. Generating a baseline snapshot
To create the initial file snapshot for the current folder, run:
```bash
python monitor.py generate
```

### 2. Verifying the snapshot (checking for changes)
To verify if any files were changed, deleted or added since your last snapshot, run:
```bash
python monitor.py verify
```

### Optional: Monitoring a specific folder
If you want to monitor a different folder instead of the current one, you can use the `-d` flag. Here is an example:
```bash
python monitor.py generate -d "C:/path/to/my/folder"
python monitor.py verify -d "C:/path/to/my/folder"
```

## Structure
- `monitor.py` - The main script you run.
- `utils.py` - Contains the logic to create fingerprints and check changes.
- `baseline.json` - Automatically stores your trusted valid file snapshots.
- `README.md` - This file!
