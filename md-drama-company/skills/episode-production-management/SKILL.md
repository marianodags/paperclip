---
name: episode-production-management
description: Manage the production workflow for individual drama episodes
allowed-tools: []
metadata:
  paperclip:
    tags:
      - production
      - management
      - workflow
---

# Episode Production Management Skill

## Purpose
Manage the complete production workflow for individual drama episodes, from initial assignment through final approval and archiving.

## When to use
- When starting a new episode
- When tracking episode progress
- When coordinating between agents
- When preparing final episode package
- When documenting episode history

## Required Inputs
- Episode assignment and number
- Approved episode outline
- Story Bible reference
- Production standards

## Required Outputs
- Episode status tracking
- Task assignments
- Progress reports
- Final episode package
- Revision history

## Detailed Instructions

### Episode Status Lifecycle

```
NEW → ASSIGNED → IN_PROGRESS → CLIPS_GENERATING → CLIPS_VALIDATED → FINAL_REVIEW → APPROVED → ARCHIVED

                             ↘→ BLOCKED → UNBLOCK_REQUESTED → UNBLOCKED → IN_PROGRESS
```

### Status Definitions

| Status | Meaning | Actions |
|--------|---------|---------|
| NEW | Episode identified | Production Coordinator creates tasks |
| ASSIGNED | Agents assigned | Episode Writer begins planning |
| IN_PROGRESS | Active work | Clip generation begins |
| CLIPS_GENERATING | Prompts being created | Episode Writer + Prompt Engineer |
| CLIPS_VALIDATED | JSON validation complete | JSON Validator + Continuity Supervisor |
| FINAL_REVIEW | Ready for approval | Head of Creative review |
| APPROVED | Cleared for delivery | Production Coordinator archives |
| ARCHIVED | Complete, stored | Episode marked complete |
| BLOCKED | Work stopped | Unblock owner specified |

### Task Assignment Workflow

#### Episode Setup Tasks
```yaml
tasks:
  - id: episode-X-outline
    assignee: episode-writer
    status: NEW
    
  - id: episode-X-prompts-1-10
    assignee: google-flow-prompt-engineer
    depends_on: episode-X-outline
    status: NEW
    
  - id: episode-X-prompts-11-18
    assignee: google-flow-prompt-engineer
    depends_on: episode_X-prompts-1-10
    depends_on: episode-X-outline
    status: NEW
    
  - id: episode-X-validation
    assignee: json-validator
    depends_on: episode-X-prompts-1-18
    status: NEW
    
  - id: episode-X-continuity
    assignee: continuity-supervisor
    depends_on: episode-X-validation
    status: NEW
```

### Production Batches

#### Default Batch Sizes
- Batch 1: Clips 1-10
- Batch 2: Clips 11-18

#### Batch Rules
1. Complete batch 1 before starting batch 2
2. Validate clip 10 before generating clip 11
3. Clip 11 must start with exact handoff from clip 10
4. Each batch validates independently
5. Episode cannot complete until all batches pass

### Progress Tracking Fields

Each episode file should include:

```yaml
episode_number: 1
title: "Episode Title"
status: IN_PROGRESS
total_clips: 18
completed_clips: 5
batches:
  - batch: 1
    range: "1-10"
    status: IN_PROGRESS
    completed: 5
  - batch: 2
    range: "11-18"
    status: PENDING
    completed: 0
agents:
  - episode-writer
  - google-flow-prompt-engineer
  - json-validator
  - continuity-supervisor
created_at: "2026-11-30T12:00:00Z"
last_updated: "2026-11-30T14:30:00Z"
```

### Episode Folder Structure

```
episode-01/
├── episode-outline.md           # Approved outline
├── production-notes.md           # Working notes
├── CLIP_01.json                 # Video prompts
├── CLIP_02.json
├── ...
├── CLIP_18.json
├── continuity-report.md          # Handoff validation results
├── validation-report.md          # JSON validation results
├── revision-history.md           # Version changes
├── episode-completion-report.md  # Final status
└── delivery-package.json         # Manifest for archive
```

### Production Notes Format

Document working decisions:

```markdown
# Episode 1 Production Notes

## Initial Outline Review
- Date: 2026-11-30
- Review by: Head of Creative
- Status: APPROVED

## Clip Generation Log

### Batch 1 (Clips 1-10)
| Clip | Status | Generated | Validated | Notes |
|------|--------|-----------|-----------|-------|
| 1 | COMPLETE | 2026-11-30 13:00 | 2026-11-30 13:15 | Initial |
| 2 | COMPLETE | 2026-11-30 13:30 | 2026-11-30 13:45 | Good handoff |

## Issues and Corrections

### Clip 05 Handoff Error
- Issue: Handoff text changed slightly
- Correction: Regenerated clip 05 with exact handoff
- Date: 2026-11-30 14:00

## Next Steps
- Continue with clip 6
- Batch 2 starts after clip 10 validation
```

### Episode Completion Report Format

```markdown
# Episode 1 Completion Report

## Status: COMPLETE

## Summary
Episode 1 has been fully produced with all 18 clips generated, validated, and approved.

## Deliverables
- 18 JSON clip prompts (valid)
- Episode outline (approved)
- Continuity report (passed)
- JSON validation report (passed)
- Revision history

## Quality Metrics
- JSON validity: 100% (18/18 valid)
- Continuity matches: 100% (17/17 pairs)
- Character references: VALID (all from locked profiles)
- Location references: VALID (all from locked descriptions)

## Archive Location
`archive/episodes/episode-01/`

## Next Episode
Episode 2 preparation begins
```

### Handoff Protocol

#### Between Episodes
- Episode N's last clip `next_clip_starts_with` → Episode N+1's first clip `continuity_from_previous`
- If continuing in same location: maintain visual state
- If time jump: document in transition notes
- If new location: reference location bible

### Revision Management

#### What Requires Versioning
1. Character appearance changes
2. Location changes
3. Plot correction (rare, indicates error)
4. Technical fix (JSON structure)

#### Version Format
```
v1.0 - Initial generation
v1.1 - Corrected continuity mismatch in clips 5-6
v1.2 - Fixed JSON schema compliance in all clips
```

### Production Checklist

## Before Episode Generation
- [ ] Episode outline APPROVED
- [ ] Story Bible locked and current
- [ ] Production tasks created
- [ ] Agents notified

## During Production
- [ ] Batch 1 clips 1-10 generated
- [ ] Batch 1 validated
- [ ] Clip 10 handoff verified
- [ ] Batch 2 clips 11-18 generated
- [ ] Batch 2 validated
- [ ] All handoffs match

## Before Completion
- [ ] All 18 clips JSON valid
- [ ] Continuity report generated
- [ ] Validation report passed
- [ ] Final review completed
- [ ] Production notes complete

## After Completion
- [ ] Episode archived
- [ ] Revision history updated
- [ ] Next episode ready

### Notes
- Production Coordinator owns episode lifecycle
- Episode status must be updatable throughout
- Archive maintains original and all revisions
- Never delete episodes, only mark complete/unavailable