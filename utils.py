import hashlib
import os
import json

def get_file_hash(filepath):
    """Calculates the SHA256 hash of a file."""
    sha256 = hashlib.sha256()
    try:
        with open(filepath, 'rb') as f:
            while True:
                data = f.read(65536) # Read in 64kb chunks
                if not data:
                    break
                sha256.update(data)
        return sha256.hexdigest()
    except (FileNotFoundError, PermissionError):
        return None

def build_baseline(directory, output_file="baseline.json"):
    """Walks the directory and builds a hash dict consisting of filepath -> hash.
    Skips the baseline output file itself."""
    baseline = {}
    
    # Store absolute path of output file to skip it
    output_path = os.path.abspath(os.path.join(directory, output_file))
    
    for root, dirs, files in os.walk(directory):
        for file in files:
            filepath = os.path.join(root, file)
            abs_filepath = os.path.abspath(filepath)
            
            # Skip the baseline file itself
            if abs_filepath == output_path:
                continue
                
            file_hash = get_file_hash(filepath)
            if file_hash:
                # Store relative paths to make baseline portable
                rel_path = os.path.relpath(filepath, directory)
                baseline[rel_path] = file_hash
                
    return baseline

def save_baseline(baseline, filepath):
    """Saves the baseline dictionary to a JSON file."""
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(baseline, f, indent=4)

def load_baseline(filepath):
    """Loads a baseline dictionary from a JSON file."""
    if not os.path.exists(filepath):
        return None
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return None

def check_integrity(current_baseline, original_baseline):
    """
    Compares the current baseline with the original baseline representation.
    Returns lists of modified, added, and removed files.
    """
    added = []
    removed = []
    modified = []
    
    current_files = set(current_baseline.keys())
    original_files = set(original_baseline.keys())
    
    # Check added files
    added = list(current_files - original_files)
    
    # Check removed files
    removed = list(original_files - current_files)
    
    # Check modified files
    common_files = current_files.intersection(original_files)
    for file in common_files:
        if current_baseline[file] != original_baseline[file]:
            modified.append(file)
            
    return added, removed, modified
