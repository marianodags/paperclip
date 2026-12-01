---
name: character-visual-consistency
description: Ensure character descriptions remain consistent across all clips and episodes
allowed-tools: []
metadata:
  paperclip:
    tags:
      - continuity
      - character
      - production
---

# Character Visual Consistency Skill

## Purpose
Maintain strict visual consistency for all characters across clips, episodes, and production batches. Characters must look identical unless explicitly versioned changes have been approved.

## When to use
- Before generating any clip prompt
- When referencing a character's appearance
- When validating clip prompts
- When creating new version of a character
- When continuity is in question

## Required Inputs
- Approved character profile from characters.md (Story Bible)
- Locked character status (checked before use)

## Required Outputs
- Exact character description matching locked canon
- Version reference when character has been updated
- Continuity validation results

## Detailed Instructions

### Character ID Reference System

All characters are identified by immutable IDs:
- CHAR-001, CHAR-002, etc.
- Each ID maps to exactly one locked description
- Never use a character without checking their ID

### Locked Description Format
When a character is locked, their visual description is immutable until a new version is created:

```
## CHAR-001 - LOCKED v1.2

### Name
Maria Santos

### Hair
Shoulder-length dark brown hair, always in a high ponytail with a red ribbon

### Clothing
White blouse, navy blue pants, brown leather sandals

### Physical Markers
- Small scar above left eyebrow
- Gold hoop earring on left ear
- Never wears jewelry on right hand
```

### Versioning Rules

#### Minor Changes (v1.0 → v1.1)
- Hair color correction
- Clothing accessory adjustment
- Non-visible injury added/removed

#### Major Changes (v1.1 → v2.0)
- Hairstyle change
- Weight gain/loss
- Visible injury
- Significant wardrobe change

### Continuity Rules

#### Never Change Silently
- Character appearance must match LAST APPROVED version
- If description differs, it's an error
- Do not "improve" or "enhance" character descriptions
- Always use the exact locked wording

#### Character Knowledge Tracking
Characters can know different things at different times, but:
- Their **appearance** never changes without versioning
- Their **knowledge** can change (documented in timeline)
- Their **emotional state** affects expression, not appearance

#### Regional/Local Differences
Character appearance should be consistent regardless of:
- Scene location (Manila or province)
- Time of day (day or night)
- Costume changes (unless versioned)

### Validation Checklist

Before using any character in a prompt:

- [ ] Check character ID exists in characters.md
- [ ] Verify character is LOCKED or in final approval process
- [ ] Read exact visual description from locked version
- [ ] Use EXACT wording (do not paraphrase)
- [ ] Note any versioning in prompt metadata

### Common Error Patterns

#### Error: "Similar but Different"
```
BAD: "Maria had her hair down"
GOOD: "Maria had her hair in a high ponytail"
```

#### Error: "I Improved It"
```
BAD: "Maria wore a pretty red dress"
GOOD: "Maria wore the white blouse, navy blue pants"
```

#### Error: "It's the Same Character"
```
BAD: Assuming character from Episode 3 looks same as Episode 15
GOOD: Always verify against the locked character bible entry
```

### Visual Description Template

Always use this structure when documenting characters:

```
## [CHAR-XXX] [Name]

### Age/Apparent Age
[exact number]

### Gender
[established gender]

### Physical Appearance
[height, build, skin tone, distinguishing features]

### Hair
[style, length, color, texture, condition]

### Face
[shape, features, expressions, unique marks]

### Body Type
[description]

### Typical Clothing
[exact outfit description - this is LOCKED]

### Visual Continuity Rules
- [specific rules that cannot be violated]
- [what changes when]
- [what travels with character]

### Locked Version
[v1.0, v1.1, etc. - update when locked]
```

### Example: Full Character Entry
```
## CHAR-003

### Name
Luis Santos

### Age/Apparent Age
25

### Gender
Male

### Physical Appearance
Olive skin, medium build, broad shoulders, warm brown eyes

### Hair
Shoulder-length straight black hair, often messy, no styling product

### Face
Square jaw, pronounced nose, scar above right eyebrow from childhood

### Body Type
Athletic from fisherman work

### Typical Clothing
- Dark green fisherman's sweater
- Beige cargo pants
- Rubber boots
- Red cap (worn backwards)
- Gold wedding band on left hand

### Visual Continuity Rules
- Hair always appears slightly unkempt
- Scar always visible above right eyebrow
- Wedding band always worn
- Same clothing items unless weather changes (versioned)
- Cap always worn backwards

### Locked Version
v1.1
```

### Episode Boundary Notes

#### Episode Changes
When a character's episode requires different clothing (weather, special event):
- Create NEW VERSION of character entry
- Document reason in canon-decisions.md
- Update all downstream clip prompts
- Continuity Supervisor validates

#### Flashback/Flash-forward Changes
When showing character in past or alternate timeline:
- Still requires version creation
- Or mark as "flashback version" with clear notes
- Cannot contradict established locked version

### Tools for Validation

Always run these checks:

1. **Character Existence Check**: Is the character ID valid?
2. **Lock Status Check**: Is the character locked?
3. **Description Match Check**: Does description match exactly?
4. **Version Check**: When was last update?

### Failure Conditions

Invalid character reference:
- Character not in Story Bible
- Character not locked
- Description doesn't match locked version exactly
- Character ID typo or wrong ID used
- Visual description contradicted