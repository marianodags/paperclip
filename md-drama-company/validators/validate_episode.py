#!/usr/bin/env python3
"""
Validate all clips in an episode folder.
Checks JSON validity, schema compliance, and clip-to-clip continuity.
"""

import json
import jsonschema
import sys
from pathlib import Path
from typing import Tuple, List, Dict, Any


def validate_episode(episode_dir: Path, schema_file: Path) -> Tuple[bool, List[str]]:
    """Validate all clips in an episode directory.

    Args:
        episode_dir: Path to the episode folder
        schema_file: Path to the JSON schema file

    Returns:
        Tuple of (is_valid, list of errors)
    """
    errors = []

    # Read schema
    try:
        with open(schema_file) as f:
            schema = json.load(f)
    except FileNotFoundError:
        return False, [f"Schema file not found: {schema_file}"]
    except json.JSONDecodeError as e:
        return False, [f"Invalid schema JSON: {e}"]

    json_files = sorted(episode_dir.glob("CLIP_*.json"))

    if not json_files:
        return False, ["No CLIP_*.json files found in episode directory"]

    clip_data = []

    for clip_file in json_files:
        try:
            with open(clip_file) as f:
                data = json.load(f)
            clip_data.append((clip_file, data))
        except json.JSONDecodeError as e:
            errors.append(f"{clip_file.name}: Invalid JSON - {e}")
            continue
        except FileNotFoundError:
            errors.append(f"{clip_file.name}: File not found")
            continue

    episode_number = None

    for clip_file, data in clip_data:
        clip_num = data.get("clip_number", "?")

        if episode_number is None:
            episode_number = data.get("episode_number")

        # Schema validation
        try:
            jsonschema.validate(instance=data, schema=schema)
        except jsonschema.ValidationError as e:
            errors.append(f"{clip_file.name}: Schema validation - {e.message}")
            continue

        # Duration check
        if data.get("duration") != "10s":
            errors.append(f"{clip_file.name}: Wrong duration '{data.get('duration')}', must be '10s'")

        # Aspect ratio check
        if data.get("aspect_ratio") != "9:16":
            errors.append(f"{clip_file.name}: Wrong aspect_ratio '{data.get('aspect_ratio')}', must be '9:16'")

        # Shot count check
        shots = data.get("shots", [])
        if len(shots) != 3:
            errors.append(f"{clip_file.name}: Wrong shot count {len(shots)}, must be 3")

        # Total clips check
        total = data.get("total_clips", 0)
        if clip_num > total:
            errors.append(f"{clip_file.name}: clip_number {clip_num} exceeds total_clips {total}")

        # Handoff check
        if clip_num > 1:
            prev_clip = episode_dir / f"CLIP_{clip_num-1:02d}.json"
            if prev_clip.exists():
                try:
                    with open(prev_clip) as f:
                        prev_data = json.load(f)
                    prev_handoff = prev_data.get("next_clip_starts_with", "")
                    current_continuity = data.get("continuity_from_previous", "")
                    if prev_handoff != current_continuity:
                        errors.append(f"{clip_file.name}: Continuity mismatch with CLIP_{(clip_num-1):02d}.json")
                        errors.append(f"  Expected: {prev_handoff[:100]}...")
                        errors.append(f"  Actual:   {current_continuity[:100]}...")
                except (json.JSONDecodeError, FileNotFoundError):
                    pass  # Previous clip error already reported
        else:
            # First clip should have empty continuity_from_previous
            if data.get("continuity_from_previous") != "":
                errors.append(f"{clip_file.name}: First clip should have empty continuity_from_previous")

        # Check next_clip_starts_with is not empty (except in warning if first clip)
        if not data.get("next_clip_starts_with"):
            errors.append(f"{clip_file.name}: next_clip_starts_with is empty")

    return len(errors) == 0, errors


def main():
    if len(sys.argv) < 3:
        print("Usage: validate_episode.py <episode_dir> <schema.json>")
        print("       validate_episode.py --help")
        sys.exit(1)

    if sys.argv[1] == "--help":
        print("validate_episode.py - Validate all clips in an episode")
        print()
        print("Arguments:")
        print("  episode_dir  Path to the episode folder containing CLIP_XX.json files")
        print("  schema.json  Path to the JSON schema file")
        print()
        print("Exit codes:")
        print("  0 - PASS: All validations successful")
        print("  1 - FAIL: Validation errors found")
        sys.exit(0)

    episode_dir = Path(sys.argv[1])
    schema_file = Path(sys.argv[2])

    valid, errors = validate_episode(episode_dir, schema_file)

    if valid:
        print("PASS")
    else:
        print("FAIL")
        for error in errors:
            print(f"  - {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()