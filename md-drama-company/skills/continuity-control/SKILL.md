---
name: continuity-control
description: Manage clip-to-clip and episode-to-episode visual and narrative continuity
allowed-tools: []
metadata:
  paperclip:
    tags:
      - continuity
      - quality
      - production
---

# Continuity Control Skill

## Purpose
Ensure absolute continuity across all clips and episodes, preventing visual contradictions, timeline errors, and narrative inconsistencies that would break the viewer's immersion.

## When to use
- Before generating any clip prompt
- When validating clip prompts
- When creating new versions of characters or locations
- When resolving continuity conflicts
- At every episode transition

## Required Inputs
- Approved clip prompts (previous clips)
- Story Bible (characters.md, locations.md, timeline.md)
- Canon decisions (canon-decisions.md)

## Required Outputs
- Continuity validation report
- Passed clip with verified continuity
- Corrected clip when violations found
- Continuity notes for producers

## Detailed Instructions

### Clip Continuity Rules

#### Critical Handoff Rule
**Every clip must have a `next_clip_starts_with` field.**
**The following clip must begin with an EXACT MATCH to the previous clip's `next_clip_starts_with` in its `continuity_from_previous` field.**

Example:
```
Clip 10:
  "next_clip_starts_with": "Maria opens the letter, her hands shaking..."

Clip 11: 
  "continuity_from_previous": "Maria opens the letter, her hands shaking..."
```

These MUST match EXACTLY, including punctuation and wording.
Never paraphrase or replace the handoff text.

### Character Continuity

#### Appearance
- Character must look identical to locked version
- No silent changes to hair, clothing, injuries
- If change needed, create new version with documentation
- Consistency Supervisor rejects mismatches

#### Knowledge State
- Character cannot know things they haven't discovered
- Check timeline for what character should know
- Document revelations in continuity notes

#### Emotional State
- Expressions should match scene context
- Can express different emotions
- Cannot contradict established personality

### Location Continuity

#### Visual Description
- Location must match exact locked description
- Arrangement of objects must be consistent
- Lighting and time of day must progress naturally

#### Persistent Objects
- Important objects maintain same position
- Character interactions update object states
- New items require versioning

### Timeline Continuity

#### Chronology
- Events occur in correct order
- Flashbacks clearly marked
- Time jumps documented
- No backward timeline violations

#### Aging
- Characters age naturally
- Season progression accurate
- Time passage between episodes noted

### Episode Transition Continuity

#### Handoff Quality
- Last clip's `next_clip_starts_with` → first clip's `continuity_from_previous`
- Character status carried forward
- Loose threads closed or advanced
- Mood/tone matches progression

#### Gap Filling
- Missing context filled from Story Bible
- Assumed actions documented
- Contradictions resolved by locking

### Validation Process

#### Before Clip Generation
1. Verify previous clip's `next_clip_starts_with` exists
2. Read current character state from Story Bible
3. Read current location description
4. Note any timeline constraints

#### After Clip Generation
1. Check JSON validity
2. Verify three-shots structure
3. Validate duration (10s) and aspect ratio (9:16)
4. Check character descriptions match locked versions EXACTLY
5. Check location descriptions match locked versions EXACTLY
6. Verify `next_clip_starts_with` is populated
7. Check `continuity_from_previous` will match previous clip

#### Episode End Validation
1. All 18 clips present
2. All handoffs match exactly
3. Character appearances consistent
4. Location appearances consistent
5. Timeline coherent
6. No contradictions

### Common Error Patterns

#### Handoff Mismatch
```
BAD PREVIOUS: "Maria receives the letter"
BAD CURRENT: "Maria gets the letter"
GOOD CURRENT: "Maria receives the letter"
```

#### Character Inconsistency
```
BAD: Character has new hairstyle without versioning
GOOD: Use locked version description exactly
```

#### Location Inconsistency
```
BAD: "The store was spotless" (if locked version says "cluttered")
GOOD: Use exact locked wording
```

#### Timeline Violation
```
BAD: Character reveals secret before discovery point
GOOD: Check timeline.md for knowledge state
```

### Continuity Report Format

```
# Continuity Validation Report

## Episode [Number]

### Overall Status: PASS / FAIL

### Clip-by-Clip Check
| Clip | Character Match | Location Match | Handoff Match | Status |
|------|-----------------|----------------|---------------|--------|
| 1    | PASS            | PASS           | N/A (first)   | PASS   |
| 2    | PASS            | PASS           | PASS          | PASS   |
| ...  | ...             | ...            | ...           | ...    |

### Issues Found
- Clip 5: Character Maria has different hairstyle (v1.0 in canon, v1.2 in clip)
- Clip 8: Location description says "clean" but locked says "cluttered"

### Recommendations
- Regenerate Clip 5 with locked character v1.0 description
- Fix location description in Clip 8

### Resolution
- [ ] All issues resolved
- [ ] Episode approved for delivery
```

### Production Workflow Integration

#### Pre-Production
- Story Bible created and locked
- Timeline documented
- All character/location entries versioned

#### Production
- Each clip validated before approval
- Continuity Supervisor reviews final batch
- Episode-end completeness check

#### Post-Production
- Final continuity report generated
- All handoffs verified
- Archive created with version notes

### Tools for Continuity Management

#### Version Tracking
- Keep list of character location versions used
- Document changes in canon-decisions.md
- Update production notes with versions

#### Reference Checking
- Always compare to latest locked version
- Never use stale or previous version
- Check episode-to-episode references

### Failure Conditions

Invalid continuity:
- Handoff mismatch
- Character appearance change without versioning
- Location description contradiction
- Timeline violation
- Known secret revealed early
- Locked description not followed exactly

### Notes
- Continuity is non-negotiable
- Errors must be fixed, not justified
- When in doubt, reject and request correction
- Document all decisions for audit trail