#!/usr/bin/env python3
"""
Validate a single JSON clip prompt against the MD Drama schema.
Checks JSON syntax, required fields, duration, aspect ratio, shots, etc.
"""

import json
import jsonschema
import sys
from pathlib import Path
from typing import Tuple, List


def validate_clip(json_file: Path, schema_file: Path) -> Tuple[bool, List[str]]:
    """Validate a single clip JSON file.

    Args:
        json_file: Path to the clip JSON file
        schema_file: Path to the JSON schema file

    Returns:
        Tuple of (is_valid, list of errors)
    """
    errors = []

    # Read files
    try:
        with open(json_file) as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        return False, [f"Invalid JSON syntax: {e}"]
    except FileNotFoundError:
        return False, [f"File not found: {json_file}"]

    try:
        with open(schema_file) as f:
            schema = json.load(f)
    except FileNotFoundError:
        return False, [f"Schema file not found: {schema_file}"]
    except json.JSONDecodeError as e:
        return False, [f"Invalid schema JSON: {e}"]

    # Schema validation
    try:
        jsonschema.validate(instance=data, schema=schema)
    except jsonschema.ValidationError as e:
        path = "/".join(str(p) for p in e.absolute_path) or "(root)"
        # Record the schema error but keep going so the report lists every problem.
        errors.append(f"Schema validation at '{path}': {e.message}")

    # Field-specific validation
    if data.get("duration") != "10s":
        errors.append(f"Invalid duration: '{data.get('duration')}', must be '10s'")

    if data.get("aspect_ratio") != "9:16":
        errors.append(f"Invalid aspect_ratio: '{data.get('aspect_ratio')}', must be '9:16'")

    clips = data.get("total_clips", 0)
    clip_num = data.get("clip_number", 0)
    if clip_num < 1 or clip_num > clips:
        errors.append(f"Invalid clip_number {clip_num} for total_clips {clips}")

    shots = data.get("shots", [])
    if len(shots) != 3:
        errors.append(f"Invalid shot count: {len(shots)}, must be exactly 3")
    else:
        expected_times = ["0-3s", "3-6s", "6-10s"]
        for i, shot in enumerate(shots):
            actual_time = shot.get("time")
            if actual_time != expected_times[i]:
                errors.append(f"Shot {i+1} time error: '{actual_time}', expected '{expected_times[i]}'")

            shot_num = shot.get("shot")
            if shot_num != i + 1:
                errors.append(f"Shot number mismatch: declared {shot_num}, position {i+1}")

    # Check required arrays
    if not data.get("characters_in_clip"):
        errors.append("characters_in_clip is empty")

    if not data.get("next_clip_starts_with"):
        errors.append("next_clip_starts_with is empty")

    if not data.get("negative_prompt"):
        errors.append("negative_prompt is empty")

    return len(errors) == 0, errors


def main():
    if len(sys.argv) < 3:
        print("Usage: validate_clip.py <clip.json> <schema.json>")
        print("       validate_clip.py --help")
        sys.exit(1)

    if sys.argv[1] == "--help":
        print("validate_clip.py - Validate a single JSON clip prompt")
        print()
        print("Arguments:")
        print("  clip.json    Path to the clip JSON file to validate")
        print("  schema.json  Path to the JSON schema file")
        print()
        print("Exit codes:")
        print("  0 - PASS: All validations successful")
        print("  1 - FAIL: Validation errors found")
        sys.exit(0)

    clip_file = Path(sys.argv[1])
    schema_file = Path(sys.argv[2])

    valid, errors = validate_clip(clip_file, schema_file)

    if valid:
        print("PASS")
    else:
        print("FAIL")
        for error in errors:
            print(f"  - {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()