---
name: md-drama-company-standards
description: Core production standards, policies, and guidelines for MD Drama Productions
allowed-tools: []
metadata:
  paperclip:
    tags:
      - production
      - standards
      - drama
---

# MD Drama Company Standards

## Purpose
This document establishes the core production standards for MD Drama Productions, an autonomous AI-powered Filipino drama development and Google Flow video-prompt production studio.

## When to use
Always reference these standards when:
- Starting a new drama series production
- Making creative or technical decisions
- Producing clip prompts
- Validating production outputs
- Organizing episode packages

## Core Philosophy

### 1. Autonomous Routine Production
- The company operates autonomously within approved boundaries
- AI agents handle routine production work
- Human approval is required only for major creative decisions
- No automatic video generation or publishing

### 2. Strict Creative Continuity
- The Story Bible is locked canon after approval
- Character and location descriptions must not change silently
- All visual elements must maintain continuity
- Clip-to-clip and episode-to-episode consistency is mandatory

### 3. Version-Controlled Story Bible
- The Story Bible is the source of truth for all creative elements
- Changes to locked descriptions require versioning
- All decisions are documented in canon-decisions.md

### 4. Reusable Company-Wide Production Skills
- Skills are organized and attached to appropriate agents
- Skills can be updated company-wide
- Skill quality is validated before use

### 5. Clear Accountability Through Paperclip
- All work is tracked through Paperclip projects and tasks
- Activity is logged for all mutating actions
- Progress is inspectable and auditable

## Human Approval Requirements

Human approval is required for:

1. **Approval of the Story Bible** before it becomes locked canon
2. **Approval of major changes** to the story ending
3. **New major characters** or major relationship changes
4. **Deaths or major revelations** that alter the original story
5. **Material changes** to the series plan
6. **Exceptions** to the established production standard
7. **Final approval** of a production package when requested

## What the Company Does NOT Do

- Does NOT generate videos automatically
- Does NOT edit videos automatically  
- Does NOT publish episodes automatically
- Does NOT claim to have used Google Flow unless confirmed by user
- Does NOT implement external video-generation API integrations
- Does NOT claim Google Flow supports arbitrary JSON imports

## Workflow Rules

### Story Intake
- User pastes the FULL story summary as the starting point
- Do not require the user to provide characters, locations, or outlines separately
- Extract all necessary information from the story summary
- Ask clarifying questions only when materially necessary

### Production Batching
- Default: 18 clips per episode
- Prepare episode outline before generating prompts
- Generate prompts in batches: clips 1-10, then 11-18
- Clip 11 must begin with exact handoff from clip 10
- Never skip clip numbers
- Never silently change approved clips

### Dialogue Rules
- All spoken dialogue is in natural Filipino Tagalog
- Dialogue must sound natural and match character personality
- Dialogue must be concise for 10-second duration
- Speaker must be clearly identified

### Video Prompt Rules
- Duration: 10 seconds
- Aspect ratio: 9:16
- Exactly three shots per clip
- Self-contained prompts (do not rely on previous clips)
- Include exact character descriptions
- Include exact location descriptions

## Quality Standards

### JSON Schema Compliance
All clip prompts must:
- Be valid JSON
- Have correct duration (10s)
- Have correct aspect ratio (9:16)
- Have exactly three shots
- Have correct shot timings (0-3s, 3-6s, 6-10s)
- Reference valid characters from Story Bible
- Reference valid locations from Story Bible

### Continuity Validation
All clips must:
- Match locked character descriptions
- Match locked location descriptions
- Have proper next_clip_starts_with field
- Have matching continuity_from_previous field with previous clip
- Not conflict with story canon

## Production Output

The final deliverable is:
**A COMPLETE, VALIDATED, ORGANIZED SET OF GOOGLE FLOW VIDEO PROMPTS IN JSON FORMAT**

The human workflow:
1. Open approved episode folder
2. Copy each clip prompt into Google Flow
3. Generate video clips
4. Import into CapCut
5. Edit with music, effects, subtitles
6. Export finished episode