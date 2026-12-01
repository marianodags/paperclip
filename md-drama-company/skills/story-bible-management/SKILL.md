---
name: story-bible-management
description: Create and maintain the version-controlled Story Bible for drama series
allowed-tools: []
metadata:
  paperclip:
    tags:
      - creative
      - documentation
      - bible
---

# Story Bible Management Skill

## Purpose
Transform story analysis into a permanent, version-controlled Story Bible that serves as the source of truth for all creative elements throughout production.

## When to use
- After Story Intake Agent completes story analysis
- Before Episode Writer begins episode planning
- Whenever creative elements need definitive documentation
- For continuity reference during prompt generation

## Required Inputs
- story-analysis.md (from Story Intake Agent)
- Head of Creative approval to lock entries

## Required Outputs
- story-bible.md
- characters.md
- locations.md
- relationships.md
- timeline.md
- visual-style.md
- props-and-costumes.md
- canon-decisions.md

## Detailed Instructions

### Story Bible Structure
The Story Bible is a collection of interlinked documents that together form the definitive creative reference.

### Character Records
Each character record must contain:

**Header:**
```
## [Character ID - Unique identifier]

### Name
[Full name as it appears in story]
```

**Core Information:**
```
### Story Role
[protagonist, antagonist, supporting, etc.]

### Age/Apparent Age
[When this is established in the story]

### Gender
[When established]

### Physical Appearance
[height, build, distinguishing features]

### Hair
[Style, color, length, condition]

### Face
[Shape, features, expressions]

### Body Type
[Build description]

### Clothing
[Style, colors, typical outfit - LOCKED unless version changed]
```

**Personality:**
```
### Personality
[key traits, how others perceive them]

### Voice and Speaking Style
[dialect, formality, emotional patterns, unique speech habits]

### Relationships
[List of key relationships with other characters]

### Character Motivations
[What drives this character]

### Important Secrets
[What they know that others don't]

### Visual Continuity Rules
- Clothing: [rules about when/what to change]
- Hair: [rules about styling, length, damage]
- Injuries: [scars, wounds, their healing]
- Accessories: [jewelry, items that travel with character]
```

### Location Records
Each location record must contain:

**Header:**
```
## [Location ID - Unique identifier]

### Name
[Common name and/or formal name]

### Environment
[urban/rural, indoor/outdoor, climate, time period]

### Architecture
[building style, construction materials, layout]

### Interior/Exterior Details
[room layouts, key features, furnishings]

### Lighting
[typical lighting conditions, time of day patterns]

### Color Palette
[dominant colors, accent colors, seasonal variations]

### Important Objects
[key props, furniture, architectural features]

### Visual Continuity Rules
- Time of day consistency
- Weather effects
- Season progression
- Wear and aging
- Prop placement
```

### Timeline Format
```
## Timeline

### Act I - Setup
- [Time/place]: [Event description]
- ...

### Act II - Development
- [Time/place]: [Event description]

### Act III - Resolution
- [Time/place]: [Event description]
```

### Visual Style Document
```
## Visual Style Guide

### Overall Style
[Filipino 2D anime melodrama]

### Color Palette
- Primary: [colors]
- Secondary: [colors]
- Accent: [colors]
- Mood colors: [for different emotional beats]

### Character Design Notes
[General aesthetic guidelines]

### Location Design Notes
[Visual consistency guidelines for locations]

### Camera Movement
[Preferred camera language]

### Lighting Style
[Key lighting patterns]

### Negative Prompts
[What to avoid: "low quality, blurry, real photo, 3D render, etc."]
```

## Canon Decisions Log Format
```
## Canon Decisions

### [Decision ID]
**Date:** [YYYY-MM-DD]
**Decision:** [What was decided]
**Rationale:** [Why this decision]
**Affected Elements:** [characters, locations, timeline, etc.]
**Status:** [approved, pending, revised]
**Version:** [v1.0 if locked]

### Example Entry
**CD-001**
**Date:** 2026-11-15
**Decision:** Maria's hair color is dark brown, not black as previously described
**Rationale:** Scene 12 describes sunlight revealing her natural color
**Affected Elements:** characters/maria
**Status:** approved
**Version:** v1.1 (revision of v1.0)
```

## Quality Standards

### Completeness
- All major characters have profiles
- All important locations are documented
- Timeline covers entire story
- Visual style is fully specified

### Consistency
- Character descriptions are consistent across documents
- Timeline aligns with story events
- Location details support story requirements

### Lock Status
- Each entry has explicit lock status
- Locked entries cannot be changed without versioning
- Version history is documented

## Failure Conditions

The Story Bible is incomplete if:
- Major characters lack profiles
- Key locations are undocumented
- Timeline is missing or inconsistent
- Visual style is underspecified
- Canon decisions log is missing

## Examples

### Character Example
```
## CHAR-001

### Name
Maria Santos

### Story Role
Protagonist

### Age/Apparent Age
22

### Gender
Female

### Physical Appearance
Petite frame, olive skin, warm brown eyes, average height
### Hair
Shoulder-length dark brown hair, often in a high ponytail
### Face
Heart-shaped face, small nose, expressive eyes
### Body Type
Slim/nomadic build
### Clothing
Simple modern Filipina casual wear - pastel blouses, fitted pants, sandals

### Personality
Kind-hearted, observant, carries guilt from past, protective of family

### Voice and Speaking Style
Mindoro dialect, soft-spoken, often trails off when emotional, uses diminutives

### Relationships
- Luis: Older brother (protective)
- Ana: Best friend (confidant)
- Don Miguel: Employer (complex dynamic)

### Character Motivations
Reconcile family debt, find her missing brother, prove herself worthy

### Important Secrets
Knows about the family's involvement in illegal logging (not revealed to others)

### Visual Continuity Rules
- Ponytail always tied in same style
- No visible injuries until Chapter 3
- Wears signature gold ring on left hand
```
```

### Location Example
```
## LOC-003

### Name
Mang Ben's Sari-Sari Store

### Environment
Urban street, ground floor commercial space, tropical climate

### Architecture
Compact wooden structure, corrugated metal roof, small window frontage, narrow aisles

### Interior/Exterior Details
Narrow interior with shelves along walls, wooden counters, hanging dried goods, small back room

### Lighting
Bright fluorescent strip lights, one hanging bulb, dim emergency exit sign

### Color Palette
- Weathered wood brown
- Stacked cans: red, blue, yellow
- Produce: green, red, orange
- Floor: faded green linoleum

### Important Objects
- Cash register
- Scales
- Cooler unit at back
- Family photos on wall

### Visual Continuity Rules
- Store always appears slightly cluttered
- Same arrangement of canned goods
- Cooler always humming
- Family photos always visible in same spot
```

## Notes
- Never change a locked description without creating a new version
- Document ALL assumptions in canon-decisions.md
- Update this document when major decisions are made