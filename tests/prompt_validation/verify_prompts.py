#!/usr/bin/env python3
import os
import re
import sys
from pathlib import Path

# Config
AGENT_ROOT = Path(__file__).parent.parent.parent.absolute()
PROMPTS_DIR = AGENT_ROOT / "prompts"

# Rules (Flexible Matching)
# Keys are logical requirements. Values are regex patterns.
REQUIREMENTS = {
    "MISSION": [r"MISSION", r"ROLE", r"OBJECTIVE", r"GOAL"],
    "STEPS":   [r"STEPS", r"EXECUTION", r"INSTRUCTIONS", r"FLOW", r"ALGORITHM", r"SCENARIO", r"LOOP"],
    "OUTPUT":  [r"OUTPUT", r"RESPONSE", r"ARTIFACTS", r"DELIVERABLES", r"RESULT"]
}

# Exceptions
SKIP_LIST = [
    "README.md",
    "INDEX.md",
    "PROMPTS_GUIDE.md",
    "VALIDATION_REPORT.md",
    "prompt_selector.md",
    "quick_copy_blocks.md",
    "docker_examples.md",
    "github_examples.md",
    "docker_github_end_to_end.md",
    "00_master_prompt.txt",
    "00_orchestrator_master_prompt.txt"
]

def check_file(filepath):
    filename = filepath.name
    if filename in SKIP_LIST or filename.startswith("."):
        return True, []
    
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
    except Exception as e:
        return False, [f"Read Error: {e}"]

    errors = []
    
    # Check 1: Headers (for .txt)
    if filepath.suffix == ".txt" and "examples/" not in str(filepath):
        for req_name, patterns in REQUIREMENTS.items():
            matched = False
            for pat in patterns:
                # Search for Pattern followed by colon, OR Pattern as a Markdown Header (# PATTERN)
                # Matches: "MISSION:", "# MISSION", "**MISSION**", "ROLE & MISSION"
                if re.search(pat, content, re.IGNORECASE):
                    matched = True
                    break
            if not matched:
                errors.append(f"Missing {req_name} Section (Expected loose match of: {patterns})")

    # Check 2: TODOs
    if "TODO" in content:
        lines = content.splitlines()
        found_bad_todo = False
        for line in lines:
            if "TODO" in line:
                # Whitelist context
                if "NO placeholders" in line or "No TODO" in line:
                    continue
                found_bad_todo = True
                break
        if found_bad_todo:
            errors.append("Found 'TODO' placeholder")

    return len(errors) == 0, errors

def main():
    print("════ PROMPT VALIDATION SUITE ════")
    print(f"Scanning: {PROMPTS_DIR}")
    
    if not PROMPTS_DIR.exists():
        print("Error: prompts/ dir not found.")
        sys.exit(1)

    fail_count = 0
    success_count = 0

    for root, dirs, files in os.walk(PROMPTS_DIR):
        for file in files:
            path = Path(root) / file
            if path.suffix not in [".txt", ".md"]:
                continue
            
            is_valid, errors = check_file(path)
            rel_path = path.relative_to(PROMPTS_DIR)
            
            if is_valid:
                success_count += 1
            else:
                print(f"[FAIL] {rel_path}")
                for err in errors:
                    print(f"  - {err}")
                fail_count += 1
    
    print("-" * 40)
    print(f"Total: {success_count + fail_count}")
    print(f"Pass : {success_count}")
    print(f"Fail : {fail_count}")
    
    sys.exit(1 if fail_count > 0 else 0)

if __name__ == "__main__":
    main()
