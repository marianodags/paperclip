---
name: location-visual-consistency
description: Ensure location descriptions remain consistent across all clips and episodes
allowed-tools: []
metadata:
  paperclip:
    tags:
      - continuity
      - location
      - production
---

# Location Visual Consistency Skill

## Purpose
Maintain strict visual consistency for all locations across clips, episodes, and production batches. Locations must look identical unless explicitly versioned changes have been approved.

## When to use
- Before generating any clip prompt
- When referencing a location
- When validating clip prompts
- When creating new version of a location
- When continuity is in question

## Required Inputs
- Approved location profile from locations.md (Story Bible)
- Locked location status (checked before use)

## Required Outputs
- Exact location description matching locked canon
- Version reference when location has been updated
- Continuity validation results

## Detailed Instructions

### Location ID Reference System

All locations are identified by immutable IDs:
- LOC-001, LOC-002, etc.
- Each ID maps to exactly one locked description
- Never use a location without checking their ID

### Locked Description Format
When a location is locked, its visual description is immutable until a new version is created:

```
## LOC-003 - LOCKED v1.0

### Name
Mang Ben's Sari-Sari Store

### Environment
Urban street, ground floor commercial space, tropical climate

### Architecture
Compact wooden structure, corrugated metal roof, small window frontage

### Interior/Exterior Details
Narrow interior with shelves along walls, wooden counters, hanging dried goods

### Lighting
Bright fluorescent strip lights, one hanging bulb, dim emergency exit sign

### Color Palette
Weathered wood brown, stacked cans (red, blue, yellow), faded green linoleum floor

### Visual Continuity Rules
- Store always appears slightly cluttered
- Same arrangement of canned goods
- Same family photos on wall
- Floor always shows wear patterns
```

### Versioning Rules

#### Minor Changes (v1.0 → v1.1)
- Lighting fixture bulb replaced
- Minor object moved
- Weathering updated (not structural)

#### Major Changes (v1.0 → v2.0)
- Rearrangement of entire layout
- Structural modifications
- Seasonal transformation
- Damage or destruction

### Continuity Rules

#### Never Change Silently
- Location appearance must match LAST APPROVED version
- If description differs, it's an error
- Do not "improve" or "enhance" location descriptions
- Always use the exact locked wording

#### Time of Day Consistency
- Within an episode, time of day should progress naturally
- Use explicit "early morning" vs "late afternoon" descriptions
- Do not jump from day to night without versioning

#### Weather/Persistence
- Weather effects persist until changed (versioned)
- Day-to-day continuity within episode
- Episode transitions may show time passage

#### Prop Placement
- Important objects maintain same position
- Character interactions update prop states correctly
- New items require versioning

### Validation Checklist

Before using any location in a prompt:

- [ ] Check location ID exists in locations.md
- [ ] Verify location is LOCKED or in final approval process
- [ ] Read exact visual description from locked version
- [ ] Use EXACT wording (do not paraphrase)
- [ ] Note any versioning in prompt metadata

### Common Error Patterns

#### Error: "Similar but Different"
```
BAD: "Maria's house had blue shutters"
GOOD: "Maria's house had white shutters"
```

#### Error: "I Improved It"
```
BAD: "The store was spotless and modern"
GOOD: "The store appeared slightly cluttered with goods"
```

#### Error: "It's the Same Place"
```
BAD: Assuming location from Episode 3 looks same as Episode 15
GOOD: Always verify against the locked location bible entry
```

### Visual Description Template

Always use this structure when documenting locations:

```
## [LOC-XXX] [Name]

### Environment
[urban/rural, indoor/outdoor, climate, time period]

### Architecture
[building style, construction materials, structural details]

### Interior/Exterior Details
[detailed description of accessible area]

### Lighting
[primary light sources, time of day effects]

### Color Palette
[dominant colors, accent colors, seasonal variations]

### Important Objects
[key props, furniture, architectural features that matter]

### Visual Continuity Rules
- [specific rules that cannot be violated]
- [what changes when]
- [seasonal/time progression rules]

### Locked Version
[v1.0, v1.1, etc. - update when locked]
```

### Episode Boundary Notes

#### Episode Changes
When a location's episode requires different conditions (weather, special event):
- Create NEW VERSION of location entry
- Document reason in canon-decisions.md
- Update all downstream clip prompts
- Continuity Supervisor validates

#### Flashback/Flash-forward Changes
When showing location in past or alternate timeline:
- Still requires version creation
- Or mark as "flashback version" with clear notes
- Cannot contradict established locked version

### Camera and Shot Considerations

#### Perspective Consistency
- Same window = same view
- Same door = same entry point
- Character positions relative to landmarks

#### Visual Landmarks
- Always reference fixed points in scenes
- Use landmarks for spatial continuity
- Document landmark positions in continuity notes

### Tools for Validation

Always run these checks:

1. **Location Existence Check**: Is the location ID valid?
2. **Lock Status Check**: Is the location locked?
3. **Description Match Check**: Does description match exactly?
4. **Version Check**: When was last update?

### Failure Conditions

Invalid location reference:
- Location not in Story Bible
- Location not locked
- Description doesn't match locked version exactly
- Location ID typo or wrong ID used
- Visual description contradicted