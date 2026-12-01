---
name: standalone-json-prompt-format
description: Define the standard JSON structure for Google Flow video prompts usable by any agent
allowed-tools: []
metadata:
  paperclip:
    tags:
      - production
      - json
      - format
---

# Standalone JSON Prompt Format Skill

## Purpose
Define and maintain the standardized JSON structure that all clip prompts must follow, ensuring they are self-contained, validated, and ready for manual use in Google Flow.

## When to use
- When generating any clip prompt
- When validating clip prompts
- When creating new JSON schema versions
- When documenting the prompt format

## Required Inputs
- Episode information
- Clip number and total clips
- Character and location data from locked Story Bible
- Scene description and timing

## Required Outputs
- Valid JSON matching schema
- Self-contained prompt data
- Proper field formatting

## Detailed Instructions

### Schema Definition

The canonical schema is stored at: `schemas/clip-prompt.schema.json`

Current version: 1.0.0

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Google Flow Video Prompt",
  "type": "object",
  "required": [
    "format", "series_title", "episode_number", "clip_number", 
    "total_clips", "duration", "aspect_ratio", "style",
    "continuity_from_previous", "characters_in_clip", "location",
    "shots", "next_clip_starts_with", "negative_prompt"
  ],
  "properties": {
    "format": { "const": "series" },
    "series_title": { "type": "string" },
    "episode_number": { "type": "integer", "minimum": 1 },
    "clip_number": { "type": "integer", "minimum": 1 },
    "total_clips": { "type": "integer", "minimum": 18 },
    "duration": { "const": "10s" },
    "aspect_ratio": { "const": "9:16" },
    "style": { "type": "string" },
    "continuity_from_previous": { "type": "string" },
    "characters_in_clip": { "type": "array", "items": { "type": "string" } },
    "location": { "type": "string" },
    "shots": {
      "type": "array",
      "minItems": 3,
      "maxItems": 3,
      "items": {
        "type": "object",
        "required": ["shot", "time", "camera", "action", "dialogue"],
        "properties": {
          "shot": { "type": "integer", "minimum": 1, "maximum": 3 },
          "time": { "enum": ["0-3s", "3-6s", "6-10s"] },
          "camera": { "type": "string" },
          "action": { "type": "string" },
          "dialogue": {
            "oneOf": [
              { "type": "object", "required": ["speaker", "line"] },
              { "type": "null" }
            ]
          }
        }
      }
    },
    "next_clip_starts_with": { "type": "string" },
    "negative_prompt": { "type": "string" }
  }
}
```

### Format Constants (Never Change)

| Field | Exact Value |
|-------|-------------|
| format | "series" |
| duration | "10s" |
| aspect_ratio | "9:16" |
| shot 1 time | "0-3s" |
| shot 2 time | "3-6s" |
| shot 3 time | "6-10s" |
| total_clips | 18 (unless user specifies) |

### Field Definitions

#### Core Metadata
- **format** (const): Identifies this as series format
- **series_title** (string): Full title of the drama series
- **episode_number** (integer 1+): Episode number in the series
- **clip_number** (integer 1+): Clip number within episode
- **total_clips** (integer 18+): Total clips in episode

#### Production Parameters
- **duration** (const): "10s" - 10 seconds exact
- **aspect_ratio** (const): "9:16" - Vertical video exact

#### Visual Specification
- **style** (string): Locked visual style from Story Bible
- **location** (string): Locked location description from Story Bible

#### Continuity Fields
- **continuity_from_previous** (string): Previous clip's `next_clip_starts_with`
- **next_clip_starts_with** (string): Exact description of next clip's start

#### Content Fields
- **characters_in_clip** (array of strings): Character IDs present
- **shots** (array of exactly 3 objects): Three-shot structure
- **negative_prompt** (string): What to avoid

### Shots Array Structure

Each shot object has strict requirements:

| Field | Type | Constraints |
|-------|------|-------------|
| shot | integer | Must be 1, 2, or 3 |
| time | string | Must be "0-3s", "3-6s", or "6-10s" |
| camera | string | Camera direction and movement |
| action | string | Character actions and visual content |
| dialogue | object or null | Speaker and line, or null |

### Dialogue Object

When dialogue is present:
```json
{
  "speaker": "CHARACTER NAME FROM LOCKED PROFILE",
  "line": "TAGALOG DIALOGUE IN NATURAL SPEECH"
}
```

When no dialogue:
```json
null
```

### String Field Best Practices

#### style
- Copy from locked visual-style.md
- Include medium: "Filipino 2D anime melodrama"
- Include color palette reference
- Include lighting style
- Include camera language

#### location
- Copy from locked locations.md entry
- Include environment details
- Include key visual elements

#### action (per shot)
- Be specific about character actions
- Include visual descriptions
- Reference exact character names from locked profile
- Include camera-relevant details

#### camera
- Specify direction (close-up, medium, wide, etc.)
- Include movement (pan, tilt, zoom, handheld, static)
- Include framing notes

#### next_clip_starts_with
- Describe the exact moment next clip begins
- Include visual action first
- Include dialogue setup if relevant
- Be specific enough for exact match

#### negative_prompt
- List unwanted visual elements
- Include quality indicators to avoid
- Include style indicators to avoid

### Validation Rules

#### Structural Validation
- JSON must parse successfully
- Must be valid against schema
- All required fields present
- Correct data types

#### Content Validation
- Duration exactly "10s"
- Aspect ratio exactly "9:16"
- Exactly 3 shots with correct times
- Character references valid
- Location references valid

#### Continuity Validation
- Handoff matches previous clip
- Character appearances consistent
- Location appearances consistent

### Example Minimal Prompt

```json
{
  "format": "series",
  "series_title": "Sample Drama",
  "episode_number": 1,
  "clip_number": 1,
  "total_clips": 18,
  "duration": "10s",
  "aspect_ratio": "9:16",
  "style": "Filipino 2D anime melodrama, vibrant colors, cinematic lighting",
  "continuity_from_previous": "",
  "characters_in_clip": ["CHAR-001"],
  "location": "House interior, morning light through windows",
  "shots": [
    {
      "shot": 1,
      "time": "0-3s",
      "camera": "Close-up, slight handheld",
      "action": "Character stands by window, looking out",
      "dialogue": null
    },
    {
      "shot": 2,
      "time": "3-6s",
      "camera": "Medium shot",
      "action": "Character turns to camera, expression serious",
      "dialogue": {
        "speaker": "Character Name",
        "line": "Nakita ko 'yon."
      }
    },
    {
      "shot": 3,
      "time": "6-10s",
      "camera": "Wide shot, static",
      "action": "Character walks away, door closing softly",
      "dialogue": null
    }
  ],
  "next_clip_starts_with": "Character reaches for phone on table, finger hovering over contact list.",
  "negative_prompt": "low quality, blurry, real photo, 3D render, bad anatomy"
}
```

### Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2026-11-30 | Initial specification |

### Notes
- This schema is the source of truth for all clip prompts
- Update schema version for any changes
- All agents must validate against this schema
- Schema changes require Story Bible update and re-validation