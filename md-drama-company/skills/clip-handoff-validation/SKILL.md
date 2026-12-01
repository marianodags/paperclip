---
name: clip-handoff-validation
description: Validate the critical continuity handoff between consecutive clips
allowed-tools: []
metadata:
  paperclip:
    tags:
      - continuity
      - quality
      - validation
---

# Clip Handoff Validation Skill

## Purpose
Validate the critical continuity handoff between consecutive clips, ensuring Clip N's `next_clip_starts_with` EXACTLY MATCHES Clip N+1's `continuity_from_previous`. This is a non-negotiable quality gate.

## When to use
- Before approving any clip (except Clip 1)
- At the end of each batch (after clip 10, before clip 11)
- During episode completeness check
- When Continuity Supervisor reviews episodes
- When regenerating clips that affect handoffs

## Required Inputs
- Previous clip's JSON file (Clip N)
- Current clip's JSON file (Clip N+1)
- OR: previous clip's next_clip_starts_with value
- OR: current clip's continuity_from_previous value

## Required Outputs
- PASS if exact match
- FAIL with details if mismatch
- Rejection reason if failed

## Detailed Instructions

### The Handoff Rule

**CRITICAL:** Every clip must have a `next_clip_starts_with` field.
**THE FOLLOWING CLIP must begin with an EXACT MATCH.**

Example:
```
Clip 05:
  "next_clip_starts_with": "Maria opens the letter, her hands shaking..."

Clip 06:
  "continuity_from_previous": "Maria opens the letter, her hands shaking..."
```

These MUST match EXACTLY, including:
- All punctuation
- All whitespace
- All capitalization
- All wording

**Never paraphrase or replace the handoff text.**

### Validation Process

#### Step 1: Extract Values
```python
def get_handoff(clip_data):
    return clip_data.get("next_clip_starts_with", "")

def get_continuity(clip_data):
    return clip_data.get("continuity_from_previous", "")
```

#### Step 2: Compare Exactly
```python
def validate_handoff(prev_clip, next_clip):
    prev_handoff = prev_clip.get("next_clip_starts_with", "")
    next_continuity = next_clip.get("continuity_from_previous", "")
    
    if prev_handoff != next_continuity:
        return False, {
            "prev_handoff": prev_handoff,
            "next_continuity": next_continuity
        }
    return True, {}
```

#### Step 3: Report Results
```
PASS
```

Or on failure:
```
FAIL - Handoff mismatch between Clip 05 and Clip 06

Clip 05 next_clip_starts_with:
"Maria opens the letter, her hands shaking..."

Clip 06 continuity_from_previous:
"Maria opens the letter, hands shaking..."

Differences:
- Missing "her" before "hands" in Clip 06
```

### Command-Line Validation Script

Create `validators/clip-handoff-validate.py`:

```python
#!/usr/bin/env python3
import json
import sys
from pathlib import Path

def validate_handoff(c1_file: Path, c2_file: Path) -> tuple:
    """Validate handoff between two consecutive clips."""
    
    with open(c1_file) as f:
        c1 = json.load(f)
    with open(c2_file) as f:
        c2 = json.load(f)
    
    expected = c1.get("next_clip_starts_with", "")
    actual = c2.get("continuity_from_previous", "")
    
    if expected == actual:
        return True, ""
    
    # Provide detailed diff
    lines = []
    lines.append(f"Expected (from {c1_file.name}):")
    lines.append(f"  {expected}")
    lines.append(f"Actual (in {c2_file.name}):")
    lines.append(f"  {actual}")
    
    # Find first difference
    for i, (e, a) in enumerate(zip(expected, actual)):
        if e != a:
            lines.append(f"First difference at position {i}: '{e}' vs '{a}'")
            break
    
    return False, "\n".join(lines)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: clip-handoff-validate.py <prev_clip.json> <next_clip.json>")
        sys.exit(1)
    
    valid, message = validate_handoff(Path(sys.argv[1]), Path(sys.argv[2]))
    
    if valid:
        print("PASS")
    else:
        print("FAIL - Handoff mismatch:")
        print(message)
        sys.exit(1)
```

### Batch Validation Script

Create `validators/episode-handoff-validate.py`:

```python
#!/usr/bin/env python3
"""Validate all clip handoffs in an episode."""

import json
import sys
from pathlib import Path

def validate_episode_handoffs(episode_dir: Path) -> tuple:
    """Validate handoffs for all clip pairs in episode."""
    
    clips = sorted(episode_dir.glob("CLIP_*.json"))
    
    if len(clips) < 2:
        return True, ""  # Nothing to validate
    
    errors = []
    
    for i in range(len(clips) - 1):
        prev_clip = clips[i]
        next_clip = clips[i + 1]
        
        with open(prev_clip) as f:
            prev_data = json.load(f)
        with open(next_clip) as f:
            next_data = json.load(f)
        
        expected = prev_data.get("next_clip_starts_with", "")
        actual = next_data.get("continuity_from_previous", "")
        
        clip_num = i + 2  # 1-indexed, check pairs
        
        if expected != actual:
            errors.append({
                "pair": f"Clip {i+1:02d} -> Clip {clip_num:02d}",
                "expected": expected,
                "actual": actual
            })
    
    if errors:
        msg = "FAIL - Handoff mismatches found:\n"
        for err in errors:
            msg += f"\n{err['pair']}:\n"
            msg += f"  Expected: {err['expected']}\n"
            msg += f"  Actual:   {err['actual']}\n"
        return False, msg
    
    return True, "PASS"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: episode-handoff-validate.py <episode_dir>")
        sys.exit(1)
    
    valid, message = validate_episode_handoffs(Path(sys.argv[1]))
    print(message)
    if not valid:
        sys.exit(1)
```

### Handoff Content Guidance

While handoffs must match EXACTLY, there are guidelines for creating good ones:

#### Good Handoff Example:
```
"next_clip_starts_with": "Luis grabs Maria's arm, his face hardening with anger as he reads the letter."
```

#### Bad Handoff Examples:

**Too vague:**
```
"next_clip_starts_with": "Then something happens."
```

**Too detailed (should be in previous clip):**
```
"next_clip_starts_with": "Maria in her red dress with the gold hoop earring on her left ear stands by the window, gazing out at the rain as the letter trembles in her hand."
```

**Wrong format:**
```
"next_clip_starts_with": "Next clip shows..."
```

### Handoff Creation Guidelines

When generating `next_clip_starts_with`:

1. **Describe the first actionable moment** of the next clip
2. **Include character actions** that establish the scene
3. **Include any important dialogue setup**
4. **Be specific but not overly detailed**
5. **Maintain narrative flow**

Example progression:
```
Clip 01: Maria receives mysterious letter → "Maria opens the letter, her hands shaking..."
Clip 02: Reads letter → "Maria reads the words, her face draining of color..."
Clip 03: Shock → "She drops the letter, a choked gasp escaping her lips..."
```

### Failure Conditions

Invalid handoff:
- `next_clip_starts_with` is empty for any clip
- `continuity_from_previous` is empty for clips 2+
- Values don't match exactly
- Extra whitespace or characters
- Punctuation differences

### Integration Points

#### In Google Flow Prompt Engineer
- Generate `next_clip_starts_with` as final step
- Copy exact value to next clip's `continuity_from_previous`
- Never modify after initial entry

#### In Continuity Supervisor
- Run validation on all clip pairs
- Reject any clip with mismatched handoff
- Request exact correction from prompt engineer

#### In Episode Writer
- Plan handoff points when creating outline
- Ensure logical scene transitions

### Notes
- This validation is MANDATORY for clip approval
- No exceptions for "creative freedom"
- Exact match means character-for-character equality
- The continuity rule applies across all consecutive clips and episode transitions