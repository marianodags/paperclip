---
name: production-file-organization
description: Standardize file naming, structure, and organization for MD Drama production files
allowed-tools: []
metadata:
  paperclip:
    tags:
      - production
      - organization
      - workflow
---

# Production File Organization Skill

## Purpose
Establish and maintain consistent file naming conventions, directory structures, and organization standards for all MD Drama Productions output, making files easy to locate, process, and deliver.

## When to use
- When creating any new file
- When organizing episode packages
- When archiving completed work
- When searching for specific files
- When setting up new series projects

## Required Inputs
- Episode number
- Clip number
- File type (prompt, report, outline, etc.)
- Series identifier

## Required Outputs
- Correctly named and placed file
- Consistent organization structure
- Findable and sortable files

## Detailed Instructions

### Root Structure (per series)

```
<series-identifier>/                    # e.g., ANG_NAWAWALANG_TESTAMENTO
├── README.md                          # Series overview
├── series-bible/                      # Story Bible files
│   ├── story-analysis.md
│   ├── story-bible.md
│   ├── characters.md
│   ├── locations.md
│   ├── relationships.md
│   ├── timeline.md
│   ├── visual-style.md
│   ├── props-and-costumes.md
│   └── canon-decisions.md
├── episodes/                          # Episode files
│   ├── episode-01/
│   │   ├── episode-outline.md
│   │   ├── CLIP_01.json
│   │   ├── CLIP_02.json
│   │   │   ...
│   │   ├── CLIP_18.json
│   │   ├── continuity-report.md
│   │   ├── validation-report.md
│   │   ├── revision-history.md
│   │   └── episode-completion-report.md
│   ├── episode-02/
│   │   ...
│   └── archive/                       # Completed episodes
│       ├── episode-01.zip
│       └── episode-xx.zip
├── templates/                         # Reusable templates
│   ├── story-analysis-template.md
│   ├── story-bible-template.md
│   ├── episode-outline-template.md
│   └── clip-prompt-template.json
├── schemas/                           # Validation schemas
│   └── clip-prompt.schema.json
├── scripts/                           # Utility scripts
│   └── validate-clip.py
├── docs/                              # Documentation
│   ├── production-workflow.md
│   └── troubleshooting.md
└── reports/                           # Summary reports
    ├── continuity-report.md
    └── validation-report.md
```

### File Naming Conventions

#### Episode Directories
```
episode-XX/          # Zero-padded, e.g., episode-01, episode-02
archive/             # Contains completed episode packages
```

#### Clip Files
```
CLIP_XX.json        # Zero-padded, e.g., CLIP_01.json through CLIP_18.json
```

#### Report Files
```
continuity-report.md     # Episode continuity validation results
validation-report.md     # JSON validation results
revision-history.md      # Changes and versions
episode-completion-report.md  # Final status report
```

#### Document Files
```
episode-outline.md        # Episode planning document
episode-plan.md           # Detailed production plan
production-notes.md       # Working notes
```

#### Schema and Utility Files
```
clip-prompt.schema.json  # JSON schema definition
validate-clip.py         # Validation script
```

### Naming Rules

#### Allowed Characters
- Uppercase A-Z
- Lowercase a-z
- Digits 0-9
- Hyphen (-)
- Underscore (_)
- Period (.)

#### Prohibited Characters
- Spaces (use hyphens or underscores)
- Parentheses
- Brackets
- Braces
- Slashes (/)
- Backslashes (\)
- Colons (:)
- Asterisks (*)
- Question marks (?)
- Double quotes (")
- Pipes (|)
- Less-than (<)
- Greater-than (>)

#### Case Conventions
- Directory names: lowercase with hyphens
- File names: UPPERCASE for clips, lowercase for others
- Variable names: camelCase or snake_case

### JSON Prompt File Format

Each clip JSON file must be named exactly:
```
CLIP_XX.json
```

Contents follow the canonical schema exactly.

### Date Format

When including dates in filenames or content:
```
YYYY-MM-DD     # e.g., 2026-11-30
```

### Episode Number Format

Episodes numbered starting from 1:
```
episode-01
episode-02
...
```

Never:
- episode-1 (no leading zero)
- e01 (non-standard)
- ep01 (abbreviated)

### Archive Structure

Completed episodes go in archive:
```
archive/
├── episode-01.zip
├── episode-02.zip
└── episode-XX.zip
```

Each archive contains:
- All 18 CLIP_XX.json files
- episode-outline.md
- continuity-report.md
- validation-report.md
- revision-history.md

### Archive Naming

Archive filename:
```
episode-XX.zip
```

Zip contents:
```
episode-01/
├── CLIP_01.json
├── CLIP_02.json
...
├── CLIP_18.json
├── episode-outline.md
├── continuity-report.md
├── validation-report.md
└── revision-history.md
```

### Cross-Reference System

#### Character References
Always use locked Character IDs:
```
CHAR-001  # Maria Santos
CHAR-002  # Luis Santos
```

#### Location References
Always use locked Location IDs:
```
LOC-001   # Family home
LOC-003   # Mang Ben's Sari-Sari Store
```

#### Version References
Document version when referencing lock status:
```
Characters: v1.2 locked
Locations: v1.0 locked
```

### Search and Retrieval Guidelines

#### For Finding Episodes
```
ls episodes/episode-XX/
find episodes/ -name "CLIP_*.json"
grep -r "CHAR-001" episodes/
```

#### For Finding Specific Clips
```
cat episodes/episode-01/CLIP_05.json
jq '.dialogue.line' episodes/episode-01/CLIP_05.json
```

#### For Validation
```
python scripts/validate-clip.py episodes/episode-01/CLIP_01.json schemas/clip-prompt.schema.json
```

### Backup and Recovery

#### Regular Backups
- Full series package monthly
- Episode packages after completion
- Story Bible daily during initial phases

#### Backup Naming
```
md-drama_backfill_2026-11-30.zip
md-drama_episode-01_2026-11-30.zip
```

### Human Workflow for File Access

1. **Finding an Episode**
   - Navigate to series folder
   - Open episodes/ folder
   - Select episode-XX folder

2. **Finding a Clip**
   - Within episode folder
   - Open CLIP_XX.json
   - Read shot instructions

3. **Finding the Story Bible**
   - Navigate to series folder
   - Open series-bible/ folder
   - Read relevant documents

4. **Finding Validation Reports**
   - Within episode folder
   - Open continuity-report.md
   - Open validation-report.md

### File Organization Checklist

## Series Setup
- [ ] root/README.md created
- [ ] series-bible/ folder with all bible files
- [ ] episodes/ folder created
- [ ] templates/ folder with base templates
- [ ] schemas/ folder with canonical schema
- [ ] scripts/ folder with validation scripts
- [ ] docs/ folder with documentation
- [ ] reports/ folder for summary reports

## Episode Setup
- [ ] episode-XX/ folder created
- [ ] episode-outline.md present
- [ ] CLIP_01.json through CLIP_18.json generated
- [ ] continuity-report.md created
- [ ] validation-report.md created
- [ ] revision-history.md created
- [ ] episode-completion-report.md created

## Archive
- [ ] Completed episode zipped as episode-XX.zip
- [ ] Archive copied to archive/ folder
- [ ] Archive verified intact