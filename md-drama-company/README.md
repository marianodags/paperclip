# MD Drama Productions

**Autonomous AI-powered Filipino drama development and Google Flow video-prompt production studio.**

## What We Do

MD Drama Productions transforms a single full story summary into a professionally structured Filipino AI drama series with:
- Story analysis and development
- Version-controlled Story Bible
- Episode planning with Filipino Tagalog dialogue
- Standalone Google Flow video prompts in JSON format
- Continuity validation across all clips

**We do NOT generate videos, edit videos, or publish episodes.** We produce validated JSON prompts ready for manual import into Google Flow.

## The Production Workflow

1. **You** paste your complete story summary
2. **Story Intake Agent** analyzes and extracts all elements
3. **Story Bible Creator** builds the locked canon
4. **Episode Writer** plans the series structure
5. **Google Flow Prompt Engineer** generates clip prompts
6. **JSON Validator** validates technical correctness
7. **Continuity Supervisor** validates narrative continuity
8. **Production Coordinator** organizes final deliverables
9. **You** manually generate clips in Google Flow and edit in CapCut

## Organization

```
AI CEO / Studio Director
└── Head of Creative / Showrunner
    ├── Story Intake Agent
    ├── Story Bible Creator
    ├── Episode Writer
    ├── Continuity Supervisor
    └── Google Flow Prompt Engineer
├── JSON Validator (reports to Head of Creative)
└── Production Coordinator (reports to CEO)
```

## Starting a New Series

### Prerequisites
- Paperclip instance running (http://localhost:3100)
- Your story summary ready (complete narrative)

### Import the Company Package

```bash
cd /path/to/your/paperclip
npx paperclipai company import ./md-drama-company --target new --new-company-name "MD Drama Productions"
```

### Create a Story Intake Task

```bash
npx paperclipai issue create \
  --company-id <company-id> \
  --project md-drama \
  --title "Story Intake - [Series Name]" \
  --description "[Paste your complete story summary here]" \
  --assignee story-intake
```

### Production Process

1. **Story Intake**: Agent analyzes summary, creates story-analysis.md
2. **Story Bible**: Creator builds locked Bible, Head of Creative approves
3. **Episode Planning**: Writer creates outline, Head of Creative approves
4. **Clip Generation**: Engineer creates JSON prompts in batches
5. **Validation**: Validator and Continuity Supervisor verify quality
6. **Delivery**: Coordinator packages episodes for manual video generation

## Agents

| Agent | Role | Skills |
|-------|------|--------|
| AI CEO | Studio Director | All production skills |
| Head of Creative | Showrunner | Creative direction, approval |
| Story Intake | Analysis | Story intake analysis |
| Story Bible Creator | Documentation | Story bible management |
| Episode Writer | Planning | Episode structure, Filipino drama writing |
| Continuity Supervisor | QA | Continuity control, validation |
| Google Flow Prompt Engineer | Production | Prompt engineering, JSON format |
| JSON Validator | QA | Schema validation |
| Production Coordinator | Orchestration | Project management |

## Human Approval Requirements

You must approve:
1. Story Bible before it becomes locked canon
2. Major changes to story ending
3. New major characters or relationship changes
4. Deaths or major revelations
5. Material changes to series plan
6. Exceptions to production standards
7. Final production package when requested

## Files Structure

```
md-drama-company/
├── COMPANY.md                 # Company metadata
├── agents/                      # Agent instructions
├── teams/                       # Team definitions
├── projects/                    # Project templates
├── tasks/                       # Starter tasks
├── skills/                      # Reusable skills
├── schemas/                     # JSON schemas
├── templates/                   # Output templates
├── validators/                  # Python validation tools
└── README.md                    # This file
```

## Validation Tools

Python scripts in `validators/`:
- `validate_clip.py` - Validate single clip
- `validate_episode.py` - Validate episode folder

```bash
# Validate single clip
python validators/validate_clip.py episode-01/CLIP_01.json schemas/clip-prompt.schema.json

# Validate entire episode
python validators/validate_episode.py episode-01 schemas/clip-prompt.schema.json
```

## After Production

When production is complete, you'll have:
- Episode folders with 18 CLIP_XX.json files each
- Validated against JSON schema
- Continuity-checked between consecutive clips
- Ready for manual Google Flow import

Your workflow:
1. Open each CLIP_XX.json
2. Copy shot instructions into Google Flow
3. Generate video clips
4. Import into CapCut
5. Edit with music, effects, subtitles
6. Export finished episode

## Documentation

- `doc/agent-configuration-yaml.md` - Agent configuration reference
- `doc/CLI.md` - CLI command reference
- `doc/DEVELOPING.md` - Development setup guide
- `docs/companies/companies-spec.md` - Agent Companies specification
- `docs/specs/cliphub-plan.md` - Video prompt planning

## Support

For issues or questions:
1. Check the relevant skill documentation
2. Review the Story Bible for canonical facts
3. Look at validation reports for errors
4. Contact the Head of Creative for approval questions

---

*Generated with [Claude Code](https://claude.com/claude-code) | Based on [Paperclip](https://github.com/paperclipai/paperclip)*