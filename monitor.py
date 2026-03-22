import os
import argparse
from utils import build_baseline, save_baseline, load_baseline, check_integrity

def generate_mode(directory, baseline_file):
    print(f"Generating new baseline for directory '{directory}'...")
    baseline = build_baseline(directory, output_file=baseline_file)
    save_baseline(baseline, os.path.join(directory, baseline_file))
    print(f"Baseline saved to '{baseline_file}' with {len(baseline)} monitored files.")

def verify_mode(directory, baseline_file):
    baseline_path = os.path.join(directory, baseline_file)
    original_baseline = load_baseline(baseline_path)
    
    if original_baseline is None:
        print(f"Error: Baseline file '{baseline_file}' not found. Please generate it first.")
        return
        
    print(f"Verifying integrity of directory '{directory}' against '{baseline_file}'...")
    current_baseline = build_baseline(directory, output_file=baseline_file)
    
    added, removed, modified = check_integrity(current_baseline, original_baseline)
    
    if not added and not removed and not modified:
        print("Verification passed! Everything is intact. No files were added, removed, or modified.")
    else:
        print("\nAlert! Integrity checks failed! Changes detected:\n")
        
        if added:
            print("Files Added (New):")
            for f in added:
                print(f"  + {f}")
                
        if removed:
            print("\nFiles Removed (Deleted):")
            for f in removed:
                print(f"  - {f}")
                
        if modified:
            print("\nFiles Modified (Changed):")
            for f in modified:
                print(f"  ~ {f}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="File Integrity Checker")
    parser.add_argument("mode", choices=["generate", "verify"], help="Mode of operation: generate a new baseline or verify against an existing one")
    parser.add_argument("-d", "--directory", default=".", help="Directory to monitor (default: current directory)")
    parser.add_argument("-b", "--baseline", default="baseline.json", help="Name of the baseline file (default: baseline.json)")
    
    args = parser.parse_args()
    
    print("--- File Integrity Checker ---")
    if args.mode == "generate":
        generate_mode(args.directory, args.baseline)
    elif args.mode == "verify":
        verify_mode(args.directory, args.baseline)
