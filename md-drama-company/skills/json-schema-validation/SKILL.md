---
name: json-schema-validation
description: Validate JSON clip prompts against the canonical schema for technical correctness
allowed-tools: []
metadata:
  paperclip:
    tags:
      - validation
      - quality
      - technical
---

# JSON Schema Validation Skill

## Purpose
Validate all JSON clip prompts against the canonical schema (`schemas/clip-prompt.schema.json`) to ensure technical correctness and catch errors early in the production pipeline.

## When to use
- After generating any clip prompt
- Before approving any clip prompt
- When receiving a clip prompt from another agent
- As part of continuous integration for production

## Required Inputs
- JSON file or file contents to validate
- The canonical schema file

## Required Outputs
- PASS or FAIL status
- List of validation errors (if any)
- List of validation warnings (optional)
- Suggested corrections (optional)

## Detailed Instructions

### Validation Process

#### Step 1: JSON Syntax Validation
```python
import json

try:
    data = json.loads(json_string)
except json.JSONDecodeError as e:
    return FAIL, f"Invalid JSON syntax: {e}"
```

#### Step 2: Schema Validation
```python
import jsonschema

try:
    jsonschema.validate(instance=data, schema=schema)
    return PASS, []
except jsonschema.ValidationError as e:
    return FAIL, [str(e)]
```

#### Step 3: Field-Specific Validation
After schema validation passes, perform additional checks:

1. **Duration Check**: `data["duration"] == "10s"`
2. **Aspect Ratio Check**: `data["aspect_ratio"] == "9:16"`
3. **Clip Number Check**: `1 <= data["clip_number"] <= data["total_clips"]`
4. **Shot Count Check**: `len(data["shots"]) == 3`
5. **Shot Time Check**: Each shot has valid time string
6. **Shots Order Check**: Shots are numbered 1, 2, 3 in order

### Command-Line Validation Script

Create `validators/validate_clip.py`:

```python
#!/usr/bin/env python3
import json
import jsonschema
import sys
from pathlib import Path

def validate_clip(json_file, schema_file):
    """Validate a single clip JSON file."""
    
    # Read files
    with open(json_file) as f:
        data = json.load(f)
    with open(schema_file) as f:
        schema = json.load(f)
    
    errors = []
    
    # JSON syntax already validated by json.load
    
    # Schema validation
    try:
        jsonschema.validate(instance=data, schema=schema)
    except jsonschema.ValidationError as e:
        return False, [f"Schema validation: {e.message}"]
    
    # Field-specific checks
    if data.get("duration") != "10s":
        errors.append(f"Invalid duration: {data.get('duration')}, must be '10s'")
    
    if data.get("aspect_ratio") != "9:16":
        errors.append(f"Invalid aspect_ratio: {data.get('aspect_ratio')}, must be '9:16'")
    
    if len(data.get("shots", [])) != 3:
        errors.append(f"Invalid shot count: {len(data.get('shots', []))}, must be 3")
    
    # Check shot times
    expected_times = ["0-3s", "3-6s", "6-10s"]
    for i, shot in enumerate(data.get("shots", [])):
        actual_time = shot.get("time")
        if actual_time != expected_times[i]:
            errors.append(f"Shot {i+1} time error: {actual_time}, expected {expected_times[i]}")
    
    if errors:
        return False, errors
    
    return True, []

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: validate_clip.py <clip.json> <schema.json>")
        sys.exit(1)
    
    clip_file = sys.argv[1]
    schema_file = sys.argv[2]
    
    valid, errors = validate_clip(clip_file, schema_file)
    
    if valid:
        print("PASS")
    else:
        print("FAIL")
        for error in errors:
            print(f"  - {error}")
        sys.exit(1)
```

### Automated Validation Checklist

#### Mandatory Checks (Fail on Error)
| Check | Method | Expected |
|-------|--------|----------|
| Valid JSON | Parse | No exceptions |
| Schema compliance | jsonschema.validate() | No ValidationError |
| Duration | `== "10s"` | Exact match |
| Aspect ratio | `== "9:16"` | Exact match |
| Three shots | `len(shots) == 3` | Exactly 3 |
| Shot timing | Verify each | 0-3s, 3-6s, 6-10s |

#### Recommended Checks (Warning/Flag)
| Check | Method | Notes |
|-------|--------|-------|
| Character references | Validate against characters.md | Must be locked versions |
| Location references | Validate against locations.md | Must be locked descriptions |
| Dialogue language | Text analysis | Should be Tagalog |
| Continuity field | Check not empty | For clips beyond first |

### Batch Validation Script

Create `validators/validate_episode.py`:

```python
#!/usr/bin/env python3
"""Validate all clips in an episode folder."""

import json
import jsonschema
import sys
from pathlib import Path
from typing import List, Tuple

def validate_episode(episode_dir: Path, schema_file: Path) -> Tuple[bool, List[str]]:
    """Validate all clips in an episode directory."""
    
    with open(schema_file) as f:
        schema = json.load(f)
    
    errors = []
    episode_number = None
    
    json_files = sorted(episode_dir.glob("CLIP_*.json"))
    
    if not json_files:
        return False, ["No CLIP_*.json files found in episode directory"]
    
    for clip_file in json_files:
        with open(clip_file) as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError as e:
                errors.append(f"{clip_file.name}: Invalid JSON - {e}")
                continue
        
        clip_num = data.get("clip_number", "?")
        
        if episode_number is None:
            episode_number = data.get("episode_number")
        
        # Schema validation
        try:
            jsonschema.validate(instance=data, schema=schema)
        except jsonschema.ValidationError as e:
            errors.append(f"{clip_file.name}: {e.message}")
            continue
        
        # Field-specific validation
        if data.get("duration") != "10s":
            errors.append(f"{clip_file.name}: Wrong duration {data.get('duration')}")
        
        if data.get("aspect_ratio") != "9:16":
            errors.append(f"{clip_file.name}: Wrong aspect_ratio {data.get('aspect_ratio')}")
        
        if len(data.get("shots", [])) != 3:
            errors.append(f"{clip_file.name}: Wrong shot count {len(data.get('shots', []))}")
        
        # Continuity check (except first clip)
        if clip_num > 1:
            prev_clip = episode_dir / f"CLIP_{clip_num-1:02d}.json"
            if prev_clip.exists():
                with open(prev_clip) as f:
                    prev_data = json.load(f)
                prev_handoff = prev_data.get("next_clip_starts_with", "")
                current_continuity = data.get("continuity_from_previous", "")
                if prev_handoff != current_continuity:
                    errors.append(f"{clip_file.name}: Continuity mismatch with CLIP_{(clip_num-1):02d}.json")
    
    return len(errors) == 0, errors

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: validate_episode.py <episode_dir> <schema.json>")
        sys.exit(1)
    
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
```

### Validation Output Format

```
PASS
```

Or on failure:
```
FAIL
  - CLIP_05.json: Schema validation: 'duration' is a required property
  - CLIP_05.json: Invalid duration: 8s, must be 10s
  - CLIP_05.json: Continuity mismatch with CLIP_04.json
```

### Quality Tiers

#### Tier 1: Technical Validation (Required for PASS)
- Valid JSON syntax
- Schema compliance
- Correct duration
- Correct aspect ratio
- Exactly three shots
- Correct shot timings

#### Tier 2: Content Validation (Warning on Fail)
- Character references valid
- Location references valid
- Dialogue present and appropriate
- Style matches locked version

#### Tier 3: Continuity Validation (Fail on Error)
- Handoff matches previous clip
- Character appearances consistent
- Location appearances consistent

### Integration with Production Pipeline

#### In Episode Writer
- Validate each clip after generation
- Do not approve invalid clips
- Return errors with suggestions

#### In Google Flow Prompt Engineer
- Validate all 18 clips before episode completion
- Validate clip 11 starts with exact handoff from clip 10
- Batch validation for episodes

#### In Continuity Supervisor
- Run validation as part of continuity check
- Reject clips that fail validation
- Request corrections before approval

### Notes
- Schema file path: `schemas/clip-prompt.schema.json`
- All validation must succeed for PASS
- Document any validation changes in revision history
- Tests are in `validators/tests/`