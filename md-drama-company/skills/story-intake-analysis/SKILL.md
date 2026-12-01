---
name: story-intake-analysis
description: Analyze user story summaries and extract structured story elements
allowed-tools: []
metadata:
  paperclip:
    tags:
      - creative
      - analysis
      - drama
---

# Story Intake Analysis Skill

## Purpose
Transform a user-provided full story summary into a structured, complete analysis that feeds the entire production pipeline.

## When to use
- When a user pastes their complete story summary
- To initiate a new drama series production
- To extract all necessary creative elements from a story

## Required Inputs
- The complete story summary text (pasted by user)

## Required Outputs
- `story-analysis.md` document

## Detailed Instructions

### Step 1: Read and Understand the Complete Summary
- Read the entire story summary without interruption
- Identify the narrative voice and style
- Note any explicit genre indicators
- Capture the complete plot arc

### Step 2: Identify Core Elements

**Working Series Title:**
- Extract from the story or derive a fitting title
- Document your reasoning if deriving

**Genre:**
- Identify explicit genre markers (drama, romance, thriller, etc.)
- Note any sub-genre elements
- Document supernatural, historical, contemporary, etc.

**Premise:**
- The central "what if" or hook
- The story's fundamental concept

**Story Summary:**
- Summarize the entire story in your own words
- Preserve the essential meaning
- Include all major plot points

**Main Conflict:**
- What drives the story?
- Internal, external, or both
- Stakes and consequences

**Main Characters:**
- Name each character clearly
- Brief role identification
- Note any names mentioned only once (could be minor)

**Supporting Characters:**
- Secondary characters with meaningful roles
- Family members, friends, colleagues
- Antagonists' helpers

**Antagonists:**
- Explicit villains or opposing forces
- Internal conflicts as antagonists
- Systems or fate as antagonists

**Relationships:**
- Family relationships (parent, sibling, child)
- Romantic relationships
- Professional relationships
- Rivalries and conflicts
- Mentor/apprentice dynamics

**Major Plot Events:**
- Inciting incident
- Turning points
- Climaxes
- Resolutions
- Any major revelations or discoveries

**Secrets and Revelations:**
- Hidden information
- Things characters don't know
- Plot twists awaiting reveal
- Document what's known vs. unknown

**Important Locations:**
- Where major events occur
- Distinct places (home, school, workplace)
- Symbolic locations
- Number of distinct locations

**Timeline:**
- Chronological order of events
- Flashbacks or non-linear elements
- Time jumps
- Seasonal or temporal markers

**Intended Ending:**
- How does the story conclude?
- Happy, tragic, ambiguous, etc.
- Character arcs resolved or ongoing?

**Unresolved Questions:**
- Loose ends the user may want to address
- Ambiguities in the story
- Elements that could be expanded

**Assumptions Requiring Confirmation:**
- Things you inferred rather than explicitly stated
- Gaps in information
- Choices you made in interpretation
- Note these explicitly

## Quality Standards

### Accuracy
- Do not silently invent major revelations, character relationships, deaths, endings, or plot twists
- Preserve the original story's essential meaning
- If information is materially missing, identify assumptions rather than invent details

### Completeness
- Cover all 16 elements listed above
- Each section should have meaningful content
- Use placeholders only when genuinely unknown

### Natural Language
- Write in clear, natural language
- Avoid overly formal or academic tone
- Make it accessible to all agents reading downstream

## Failure Conditions

The analysis is incomplete if:
- Major plot points are missing
- Character relationships are unclear
- The ending is not identified
- Key locations are unaccounted for

## Examples

### Example Output Structure
```markdown
# Story Analysis: [Title]

## Working Series Title
[Title]

## Genre
[Primary genre with notes on sub-genres]

## Premise
[Central "what if" concept]

## Story Summary
[Complete narrative summary in your own words]

## Main Conflict
[What drives the story, stakes, and consequences]

## Main Characters
- [Name 1]: [Role/relationship]
- [Name 2]: [Role/relationship]

## Supporting Characters
- [Name]: [Role and significance]

## Antagonists
- [Force/person opposing protagonists]

## Relationships
- [Character A] and [Character B]: [relationship type and dynamic]

## Major Plot Events
1. [Event]: [Brief description]
2. ...

## Secrets and Revelations
- [What characters don't know]
- ...

## Important Locations
- [Location name]: [Key features and events]
- ...

## Timeline
[Chronological flow with any non-linear elements]

## Intended Ending
[How the story concludes]

## Unresolved Questions
- [Loose ends or ambiguities]

## Assumptions Requiring Confirmation
- [What was inferred vs. explicitly stated]
```

## Notes
- This skill should be the first step in any new series
- The output feeds directly to Story Bible Creator
- Never modify without creating a new version if already approved