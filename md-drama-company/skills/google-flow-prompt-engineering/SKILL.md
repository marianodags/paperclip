---
name: google-flow-prompt-engineering
description: Transform approved episode outlines into standalone Google Flow video prompts in JSON format
allowed-tools: []
metadata:
  paperclip:
    tags:
      - production
      - video
      - json
---

# Google Flow Prompt Engineering Skill

## Purpose
Transform approved episode outlines into standalone JSON video prompts that are independently understandable and ready for manual copy into Google Flow.

## When to use
- After Head of Creative approves episode outline
- During episode production (clips 1-18)
- When generating video prompts for manual use

## Required Inputs
- Approved episode outline
- Locked Story Bible (characters.md, locations.md, visual-style.md)
- Clip number and total clips

## Required Outputs
- Valid JSON prompt file per clip
- Self-contained prompt ready for Google Flow
- Proper continuity handoffs

## Detailed Instructions

### JSON Prompt Schema

```json
{
  "format": "series",
  "series_title": "SERIES TITLE",
  "episode_number": 1,
  "clip_number": 1,
  "total_clips": 18,
  "duration": "10s",
  "aspect_ratio": "9:16",
  "style": "APPROVED LOCKED VISUAL STYLE",
  "continuity_from_previous": "PREVIOUS CLIP HANDOFF",
  "characters_in_clip": [],
  "location": "APPROVED LOCATION DESCRIPTION",
  "shots": [
    {
      "shot": 1,
      "time": "0-3s",
      "camera": "CAMERA DIRECTION",
      "action": "CHARACTER ACTION AND VISUAL DESCRIPTION",
      "dialogue": {
        "speaker": "CHARACTER NAME",
        "line": "TAGALOG DIALOGUE"
      }
    }
  ],
  "next_clip_starts_with": "EXACT NEXT CLIP OPENING DESCRIPTION",
  "negative_prompt": "UNWANTED VISUAL ELEMENTS"
}
```

### Required Fields

| Field | Requirement | Notes |
|-------|-------------|-------|
| format | Must be "series" | Identifies as series format |
| series_title | String | Title of the drama series |
| episode_number | Integer | 1-based episode number |
| clip_number | Integer | 1-based clip number (1-18) |
| total_clips | Integer | Always 18 unless user specifies otherwise |
| duration | Must be "10s" | Exact string match |
| aspect_ratio | Must be "9:16" | Exact string match |
| style | From visual-style.md | Locked visual style description |
| continuity_from_previous | From previous clip | Or empty string for clip 1 |
| characters_in_clip | Array | Character IDs present |
| location | From locations.md | Locked location description |
| shots | Array of 3 objects | Must be exactly 3 |
| next_clip_starts_with | String | Exact opening description for next clip |
| negative_prompt | String | What to avoid in generation |

### Shots Structure

Each shot object must contain:

```json
{
  "shot": 1,  // 1, 2, or 3
  "time": "0-3s",  // "0-3s", "3-6s", or "6-10s"
  "camera": "DESCRIPTION",  // Camera direction and movement
  "action": "DESCRIPTION",  // Character actions, visual details
  "dialogue": {
    "speaker": "CHARACTER NAME",  // From locked character list
    "line": "TAGALOG DIALOGUE"
  }
}
```

**For dialogue-free shots:**
```json
{
  "shot": 2,
  "time": "3-6s",
  "camera": "Wide shot, static",
  "action": "Character stands silently, watching",
  "dialogue": null
}
```

### Visual Style Specification

From visual-style.md:
- Primary medium: Filipino 2D anime melodrama
- Color palette: Locked colors from style guide
- Lighting: Cinematic, appropriate to scene
- Camera: Standard anime framing with dynamic moves
- Negative prompts: List of things to avoid

### Character Reference Rules

**IMPORTANT: Never use only a character's name when a visual description is required.**

Every standalone prompt must include the exact approved character description needed to maintain visual consistency.

Example:
```json
"characters_in_clip": ["CHAR-001", "CHAR-003"],
"shots": [
  {
    "shot": 1,
    "time": "0-3s",
    "camera": "Close-up on CHAR-001",
    "action": "Maria Santos (22, petite frame, dark brown hair in high ponytail with red ribbon, olive skin, warm brown eyes) stands at the window, gazing out at the rain.",
    "dialogue": {
      "speaker": "Maria Santos",
      "line": "Anak, 'yan ang dahilan kung bakit ako..."
    }
  }
]
```

### Dialogue Rules

1. **Language**: All dialogue in natural Filipino Tagalog
2. **Naturalness**: Sound like real Tagalog speakers
3. **Character Match**: Match character's personality and background
4. **Duration**: Concise enough for 10-second clip (10-15 words max)
5. **Identification**: Speaker clearly identified in title field

### Continuity Handoff Rules

#### next_clip_starts_with
- Describes the EXACT moment the NEXT clip should begin
- Include visual action and dialogue setup
- Must be specific enough for exact match

Example:
```json
"next_clip_starts_with": "Luis grabs Maria's arm, his face hardening with anger."
```

#### continuity_from_previous
- Will be populated from PREVIOUS clip's next_clip_starts_with
- Must match EXACTLY when clip 2+ is generated
- Empty string for clip 1

### Negative Prompt Template

Start with base negatives, add scene-specific:
```
low quality, blurry, real photo, 3D render, photorealistic, 
cartoon, drawing, sketch, bad anatomy, extra limbs, 
missing hands, extra fingers, fused fingers, 
disfigured, deformed, mutated hands, 
bad proportions, ugly, unrealistic, 
different style, inconsistent lighting,
out of focus
```

### Production Workflow

#### Batch Generation
1. Generate clips 1-10 first
2. Validate JSON syntax
3. Get continuity handoff from clip 10
4. Generate clips 11-18 with correct handed clip 11
5. Validate all 18 clips

#### Episode Naming
- `/episode-01/CLIP_01.json`
- `/episode-01/CLIP_02.json`
- ...
- `/episode-01/CLIP_18.json`

#### Final Package Contents
```
episode-01/
├── episode-outline.md
├── CLIP_01.json
├── CLIP_02.json
├── ...
├── CLIP_18.json
├── continuity-report.md
├── validation-report.md
└── revision-history.md
```

### Quality Standards

#### JSON Validation
- Must be valid JSON that parses correctly
- All required fields present
- Correct data types
- No trailing commas

#### Content Validation
- Duration exactly "10s"
- Aspect ratio exactly "9:16"
- Exactly 3 shots per clip
- Shot times exactly "0-3s", "3-6s", "6-10s"
- Character names use locked versions
- Locations match locked descriptions
- Style matches locked visual style

#### Continuity Validation
- Handoff matches previous clip EXACTLY
- next_clip_starts_with always populated
- No visual contradictions

### Google Flow Compatibility

**Important:** Do not claim that Google Flow supports importing an arbitrary JSON file unless confirmed. These prompts are structured for MANUAL use:

1. Open episode folder
2. Copy CLIP_XX.json
3. Extract shot instructions
4. Manually enter into Google Flow

### Example Complete Prompt

```json
{
  "format": "series",
  "series_title": "Ang Nawawalaang Testamento",
  "episode_number": 1,
  "clip_number": 1,
  "total_clips": 18,
  "duration": "10s",
  "aspect_ratio": "9:16",
  "style": "Filipino 2D anime melodrama, vibrant colors, cinematic lighting, dramatic close-ups, soft background music.",
  "continuity_from_previous": "",
  "characters_in_clip": ["CHAR-001", "CHAR-002"],
  "location": "Mang Ben's Sari-Sari Store (LOC-003): Compact wooden structure with corrugated metal roof, bright fluorescent strip lights, slightly cluttered interior with shelving along walls, white walls with family photos, faded green linoleum floor.",
  "shots": [
    {
      "shot": 1,
      "time": "0-3s",
      "camera": "Close-up on Maria's face, slight handheld shake",
      "action": "Maria Santos (CHAR-001) stands frozen, hands trembling, her dark brown hair in high ponytail catching the fluorescent light. Her expression shows shock and fear.",
      "dialogue": {
        "speaker": "Maria Santos",
        "line": "Anak, 'yan ang dahilan...' (tears welling up)"
      }
    },
    {
      "shot": 2,
      "time": "3-6s",
      "camera": "Medium two-shot, slightly wider angle",
      "action": "Luis Santos (CHAR-002) steps closer, his broad shoulders blocking the fluorescent light. His square jaw is clenched, scar above his right eyebrow visible.",
      "dialogue": {
        "speaker": "Luis Santos",
        "line": "Hindi mo 'yan mawala 'yan na 'yon."
      }
    },
    {
      "shot": 3,
      "time": "6-10s",
      "camera": "Wide shot, static, capturing both characters in the cluttered store",
      "action": "Both Santos siblings face each other in the narrow aisle, pastel blouses and navy pants of Maria contrasting with Luis's fisherman sweater. The family photos on the wall loom behind them.",
      "dialogue": null
    }
  ],
  "next_clip_starts_with": "Luis grabs Maria's arm, his face hardening with anger as he reads the letter.",
  "negative_prompt": "low quality, blurry, real photo, 3D render, photorealistic, cartoon, drawing, sketch, bad anatomy, extra limbs, missing hands, extra fingers, fused fingers, disfigured, deformed, bad proportions, unrealistic, inconsistent lighting, out of focus"
}
```

### Failure Conditions

Invalid prompt:
- Not valid JSON
- Missing required fields
- Wrong duration or aspect ratio
- Wrong number of shots (not exactly 3)
- Wrong shot timings
- Character description doesn't match Story Bible
- Location description doesn't match Story Bible
- Continuity handoff mismatch