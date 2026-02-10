# AI Flower Interactive Skill - Implementation Plan

## Executive Summary

This document outlines a plan to transform Juliette van der Laarse's AI Flower framework into an interactive Claude skill that brings abstract principles down to practical, hands-on learning for individual engineers. The skill will operate as a guided sandbox environment where engineers can practice AI-assisted engineering activities in a structured, safe way.

---

## Understanding the Relationship: Framework → Implementation

### The AI Flower High-Level Document (Framework)

**Purpose**: Meta-framework defining the overall structure

**Structure**:
- 8 Petals (engineering domains)
- Each petal contains multiple Core Activities
- Focus example: "Clarifying Requirements & Behavior (Before Coding)"
- Provides: Overview → North Star → 6 Exercises → Learning Resources → Risks & Human-in-the-Loop

**Key Principle**: Engineers select petals relevant to their role, then drill into specific activities.

### The Translating Requirements Document (Implementation)

**Purpose**: Concrete implementation of ONE activity within the Software Construction petal

**Structure**:
- Focuses on: "Implementing Behavior in Code (incl. configuration & feature flags)"
- Follows the SAME pattern as the framework
- Provides: Overview → North Star → 7 Exercises → Learning Resources → Risks
- Each exercise is highly detailed with specific inputs, outputs, and "Rule (required)" constraints

**Key Observation**: This document demonstrates HOW the framework principles translate to a specific engineering activity. It's a working example of the framework in action.

### The Pattern That Emerges

```
AI Flower Framework
  └─ Petal: Software Construction
      ├─ Activity 1: Clarifying Requirements & Behavior (shown in high-level doc)
      ├─ Activity 2: Implementing Behavior in Code (the translating requirements doc)
      ├─ Activity 3: Writing Clean, Maintainable Code
      ├─ Activity 4: Ensuring Correctness & Robustness
      ├─ Activity 5: Refactoring & Restructuring Code
      ├─ Activity 6: Verifying Behavior with Tests
      ├─ Activity 7: Diagnosing & Fixing Unexpected Behavior
      └─ Activity 8: Building Consumer Interfaces & Contracts
```

Each activity follows the template:
1. **Overview** (what the activity does, how AI helps)
2. **Objectives** (specific goals)
3. **North Star** (quality bar - what good looks like)
4. **Try It In Practice** (5-7 hands-on exercises)
5. **Learning Resources** (curated materials)
6. **Considerations** (risks, human-in-the-loop guardrails)

---

## Vision: The Interactive AI Flower Skill

### Core Concept

Create a **guided, interactive Claude skill** that acts as a personal AI coach for engineers learning to use AI effectively in their daily work. The skill:

1. **Guides engineers through exercises** from the framework
2. **Enforces the North Star principles** as quality gates
3. **Provides real-time feedback** aligned with the framework's guardrails
4. **Tracks progress** through the maturity levels (0-4)
5. **Creates reusable artifacts** engineers can take back to real work

### Key Design Principles

1. **Sandbox Environment**: Practice safely without real codebase risk
2. **Guided Learning**: Step-by-step progression through exercises
3. **Evidence-Based**: AI must cite evidence, mark unknowns, follow "do not guess" rules
4. **North Star Alignment**: Every output is checked against quality criteria
5. **Progressive Complexity**: Start simple, build toward full integration
6. **Transferable Skills**: Artifacts and patterns work in real engineering contexts

---

## Skill Architecture

### 1. Skill Entry & Navigation

```
┌─────────────────────────────────────────┐
│   Welcome to AI Flower Practice Lab     │
│                                         │
│   Select your focus:                    │
│   [1] Explore the Framework             │
│   [2] Practice an Activity              │
│   [3] Check My Progress                 │
│   [4] Get Recommended Next Steps        │
└─────────────────────────────────────────┘
```

**Functionality**:
- **Option 1**: Browse petals and activities, understand the framework
- **Option 2**: Launch a guided exercise session
- **Option 3**: View maturity assessment across activities
- **Option 4**: Get personalized recommendations based on current level and role

### 2. Activity Selection Flow

```
Select Your Petal:
├─ Software Construction ★ (most popular for developers)
├─ Quality, Security & Risk Engineering
├─ Platform & Delivery Engineering
├─ Systems Architecture & Design
├─ Data Engineering & Responsible Consumption
├─ Engineering Collaboration & Flow
├─ Business & Domain Understanding
└─ AI as a Skill (foundational)

↓

Select Your Activity (within Software Construction):
├─ Clarifying Requirements & Behavior (Before Coding)
├─ Implementing Behavior in Code ★ (you selected this)
├─ Writing Clean, Maintainable Code
├─ Ensuring Correctness & Robustness
├─ Refactoring & Restructuring Code
├─ Verifying Behavior with Tests
├─ Diagnosing & Fixing Unexpected Behavior
└─ Building Consumer Interfaces & Contracts
```

### 3. Exercise Session Structure

When an engineer selects an activity (e.g., "Implementing Behavior in Code"), the skill launches a **guided exercise session**:

```
┌────────────────────────────────────────────────────┐
│  Activity: Implementing Behavior in Code           │
│  Your Level: Exploration & Experimentation (L1)    │
├────────────────────────────────────────────────────┤
│                                                    │
│  📚 North Star Review                              │
│  ├─ Read the quality bar for this activity        │
│  └─ Understand what "good" looks like             │
│                                                    │
│  🎯 Exercise Selection                             │
│  ├─ Exercise 1: Implementation Map                │
│  ├─ Exercise 2: Config Schema & Validation        │
│  ├─ Exercise 3: Feature Flag Safety Plan          │
│  ├─ Exercise 4: Error Behavior Contract           │
│  ├─ Exercise 5: Idempotency & Side Effects        │
│  ├─ Exercise 6: Verification Mapping              │
│  └─ Exercise 7: Pre-Merge Review                  │
│                                                    │
│  📊 Practice Mode                                  │
│  ├─ Work with sample scenarios                    │
│  ├─ Get real-time AI guidance                     │
│  ├─ Receive North Star-aligned feedback           │
│  └─ Create artifacts you can reuse                │
│                                                    │
│  ✅ Completion & Assessment                        │
│  └─ Skill demonstrates progress toward North Star │
└────────────────────────────────────────────────────┘
```

---

## Detailed Exercise Flow: Example Walkthrough

### Exercise 2: Config Schema & Validation Contract

This exercise teaches engineers to make configuration safe, validated, and environment-proof.

#### Phase 1: Context Setting

**Skill Action**: Present the exercise goal and North Star criteria

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Exercise 2: Config Schema & Validation Contract
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎯 GOAL:
Make configuration safe and environment-proof by:
- Defining a clear config schema
- Validating before use
- Loading once and passing explicitly (not ad-hoc reads)

⭐ NORTH STAR CRITERIA:
✓ Config is loaded in one place
✓ Validation happens at startup
✓ Missing/invalid config fails predictably
✓ No hard-coded environment values
✓ No ad-hoc reads scattered in code

📋 WHAT YOU'LL PRODUCE:
- Config Schema (fields, types, validation rules)
- Validation Contract (fail-fast rules, defaults)
- Loading Strategy (where & how)
- Anti-Pattern Analysis (risks found)

Press Enter to continue...
```

#### Phase 2: Scenario Presentation

**Skill Action**: Provide a realistic, sanitized code scenario

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📦 Practice Scenario: Welcome Email Service
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Your team is building a "send welcome email after signup" feature.

🔧 APPROVED BEHAVIOR:
- Send email to new users immediately after successful signup
- Email contains: welcome message, verify account link
- Must work across dev/staging/prod environments
- Should fail safely if email service is down

📂 CURRENT CODE (simplified for practice):

File: src/handlers/signup.js
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
async function handleSignup(req, res) {
  const user = await createUser(req.body);

  // TODO: send welcome email
  const emailSent = await sendWelcomeEmail(user.email);

  res.json({ userId: user.id, emailSent });
}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

File: src/services/email.js
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
async function sendWelcomeEmail(toEmail) {
  const apiKey = process.env.SENDGRID_API_KEY;
  const fromEmail = "noreply@example.com"; // hardcoded

  const response = await fetch("https://api.sendgrid.com/v3/mail/send", {
    method: "POST",
    headers: { "Authorization": `Bearer ${apiKey}` },
    body: JSON.stringify({
      from: { email: fromEmail },
      to: [{ email: toEmail }],
      subject: "Welcome!",
      content: [{ type: "text/plain", value: "Welcome to our service!" }]
    })
  });

  return response.ok;
}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

❓ YOUR TASK:
Use AI to create a Config Schema & Validation Contract for this email feature.

Ready to start? (yes/no)
```

#### Phase 3: Guided AI Interaction

**Skill Action**: Guide the engineer through the AI prompting process

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Step 1: Craft Your AI Prompt
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

I'll help you build an effective prompt following the exercise guidelines.

REQUIRED INPUTS (from the exercise):
✓ Current config loading code
✓ Approved behavior definition
✓ Runtime variability needed

REQUIRED CONSTRAINTS (the "do not guess" rule):
✓ AI must cite evidence (file/function)
✓ Mark unknowns explicitly
✓ Label defaults and explain safety

Let me generate a starter prompt for you:

┌────────────────────────────────────────────────────┐
│ SUGGESTED PROMPT:                                  │
│                                                    │
│ Analyze the email service code and create a       │
│ Config Schema & Validation Contract.              │
│                                                    │
│ INPUTS PROVIDED:                                   │
│ - Current code: src/services/email.js            │
│ - Behavior: "send welcome email after signup"    │
│ - Variability: must work across dev/stage/prod   │
│                                                    │
│ REQUIRED OUTPUT SECTIONS:                          │
│ 1. Config Schema (all fields needed)             │
│ 2. Validation Rules (fail-fast vs defaults)      │
│ 3. Loading Strategy (where to load, how to pass) │
│ 4. Anti-Patterns Found (risks in current code)   │
│                                                    │
│ CONSTRAINTS:                                       │
│ - Do not guess. Mark unknowns explicitly.        │
│ - Cite code evidence (file/line) for all claims. │
│ - If suggesting a default, explain why it's safe.│
└────────────────────────────────────────────────────┘

Would you like to:
[1] Use this prompt as-is
[2] Modify the prompt
[3] See a tutorial on crafting better prompts

Your choice:
```

#### Phase 4: AI Response & North Star Validation

**Skill Action**: Let the engineer get AI response, then validate against North Star

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🤖 AI Response Received
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[AI generates Config Schema & Validation Contract]

Now let's validate this output against the North Star...

⭐ NORTH STAR VALIDATION:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✅ Config fields are explicit (name, type, required/optional)
✅ Validation rules are defined (fail-fast at startup)
⚠️  Loading strategy mentions "load once" but doesn't specify WHERE
❌ Anti-pattern analysis is missing - no risks identified

QUALITY SCORE: 7/10

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💡 FEEDBACK & IMPROVEMENTS:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

GOOD:
- Config schema is comprehensive
- Validation rules properly identify fail-fast scenarios
- Unsafe defaults are called out

NEEDS IMPROVEMENT:
- Loading strategy is vague ("should load at startup")
  → Ask AI to specify: which file/module should load config?
  → Ask AI to show: how config flows to email.js?

MISSING:
- Anti-pattern analysis not present
  → Hardcoded "noreply@example.com" is a risk (line 2)
  → Ad-hoc env var read in email.js is scattered (line 1)
  → These should be in "Anti-Patterns Found" section

Would you like to:
[1] Iterate on the AI output (recommended)
[2] Continue with current output
[3] See an example of "excellent" output

Your choice:
```

#### Phase 5: Iteration & Refinement

**Skill Action**: Guide engineer to improve output through iteration

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Iteration Round 2
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Let's refine the loading strategy and anti-patterns.

SUGGESTED FOLLOW-UP PROMPT:
┌────────────────────────────────────────────────────┐
│ Please improve the previous output:                │
│                                                    │
│ 1. LOADING STRATEGY:                              │
│    - Specify which file should load config        │
│    - Show how config flows to email.js            │
│    - Be concrete (file paths, not generics)       │
│                                                    │
│ 2. ANTI-PATTERNS FOUND:                           │
│    - Identify hardcoded values (with line #s)     │
│    - Identify ad-hoc env reads (with line #s)     │
│    - Explain the risk for each                    │
│                                                    │
│ CONSTRAINT: Cite specific lines from the code     │
│ I provided (src/services/email.js)                │
└────────────────────────────────────────────────────┘

[Engineer sends refined prompt, gets improved response]

⭐ NORTH STAR VALIDATION (Round 2):
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✅ Config fields are explicit
✅ Validation rules defined
✅ Loading strategy is concrete (src/config/index.js)
✅ Anti-patterns identified with line numbers & risks

QUALITY SCORE: 10/10 🎉

You've created a North Star-aligned Config Schema!
```

#### Phase 6: Artifact Generation & Takeaway

**Skill Action**: Create reusable artifact for real work

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ Exercise Complete: Config Schema & Validation
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📦 ARTIFACT GENERATED:
You now have a complete Config Schema & Validation Contract
that you can adapt for real projects.

📁 Saved to your workspace:
- config-schema-template.md
- validation-checklist.md
- anti-patterns-guide.md

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💭 REFLECTION & LEARNING
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

What did you learn from this exercise?

KEY TAKEAWAYS:
✓ Config should be validated at startup (fail-fast)
✓ Loading should happen once, in one place
✓ Ad-hoc env reads are an anti-pattern
✓ AI needs concrete constraints to avoid vague output
✓ Iteration improves quality (7/10 → 10/10)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 PROGRESS UPDATE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Activity: Implementing Behavior in Code
Progress: 2/7 exercises completed (29%)

Current Maturity Level: L1 (Exploration & Experimentation)
→ You're building hands-on understanding of AI-assisted practices
→ Continue with 1-2 more exercises to reach L2 (Applied Use)

Next recommended exercise:
→ Exercise 3: Feature Flag Safety Plan

[Continue] [Back to Menu] [View Full Progress]
```

---

## Implementation Components

### Component 1: Exercise Engine

**Purpose**: Execute guided exercise sessions with North Star validation

**Key Features**:
- Load exercise definitions from framework
- Present scenarios (code samples, tickets, specs)
- Guide prompt construction
- Validate AI outputs against North Star
- Provide feedback and iteration guidance
- Generate reusable artifacts

**Technical Requirements**:
- Exercise definition format (YAML/JSON)
- Scenario library (sanitized real-world examples)
- North Star validation rules (checklist per exercise)
- Feedback templates
- Artifact generation templates

### Component 2: Progress Tracker

**Purpose**: Track engineer progress through activities and maturity levels

**Key Features**:
- Record completed exercises
- Calculate maturity level (L0-L4) per activity
- Aggregate scores per petal
- Identify gaps and recommend next steps
- Export progress reports

**Data Model**:
```yaml
engineer_profile:
  id: "engineer-123"
  petals:
    software_construction:
      activities:
        implementing_behavior_in_code:
          maturity_level: 1  # L1: Exploration
          exercises_completed: [1, 2]
          exercises_remaining: [3, 4, 5, 6, 7]
          quality_scores:
            exercise_1: 8
            exercise_2: 10
          last_practiced: "2025-02-09"
          notes: "Good understanding of config validation"
```

### Component 3: Scenario Library

**Purpose**: Provide realistic, sanitized practice scenarios

**Structure**:
```
scenarios/
├── software_construction/
│   ├── implementing_behavior/
│   │   ├── welcome_email/
│   │   │   ├── scenario.md (description)
│   │   │   ├── code/ (sample files)
│   │   │   ├── behavior.md (approved behavior def)
│   │   │   └── solution_example.md (reference)
│   │   ├── user_authentication/
│   │   └── payment_processing/
│   └── verifying_with_tests/
├── quality_security_risk/
└── platform_delivery/
```

**Scenario Categories**:
- Beginner (L1): Simple, well-bounded problems
- Intermediate (L2): Realistic complexity, some ambiguity
- Advanced (L3): Production-like scenarios, multiple stakeholders
- Expert (L4): Coaching scenarios (engineer guides others)

### Component 4: North Star Validator

**Purpose**: Automatically assess AI outputs against quality criteria

**Implementation**:
```python
class NorthStarValidator:
    def __init__(self, activity_name, exercise_number):
        self.criteria = load_criteria(activity_name, exercise_number)

    def validate(self, ai_output, context):
        results = {
            "score": 0,
            "max_score": len(self.criteria),
            "passed": [],
            "failed": [],
            "feedback": []
        }

        for criterion in self.criteria:
            if criterion.check(ai_output, context):
                results["passed"].append(criterion)
                results["score"] += 1
            else:
                results["failed"].append(criterion)
                results["feedback"].append(criterion.get_feedback())

        return results
```

**Example Criteria for Exercise 2** (Config Schema):
```yaml
criteria:
  - id: "config_fields_explicit"
    name: "Config fields are explicit"
    check: |
      Output contains section "Config Schema" with fields:
      - name (required)
      - type (required)
      - required vs optional (required)
      - allowed range/format (required)
      - purpose (required)
    weight: 2

  - id: "validation_rules_defined"
    name: "Validation rules are defined"
    check: |
      Output contains section "Validation Rules" with:
      - Fail-fast scenarios
      - Default scenarios (if any)
      - Unsafe-to-default fields
    weight: 2

  - id: "loading_strategy_concrete"
    name: "Loading strategy is concrete"
    check: |
      Output specifies:
      - WHERE config is loaded (file/module name)
      - HOW it's passed (not ad-hoc reads)
    weight: 2

  - id: "anti_patterns_identified"
    name: "Anti-patterns are identified with evidence"
    check: |
      Output contains section "Anti-Patterns Found" with:
      - Hardcoded values (with line numbers)
      - Ad-hoc reads (with line numbers)
      - Risks explained
    weight: 2

  - id: "evidence_cited"
    name: "Evidence is cited (not guessing)"
    check: |
      All claims reference specific files/functions/lines
      OR marked as "unknown" with needed evidence
    weight: 2
```

### Component 5: Feedback Generator

**Purpose**: Provide actionable, specific feedback aligned with framework principles

**Feedback Types**:
1. **Quality Assessment**: What's good, what needs improvement
2. **Gap Analysis**: What's missing per North Star
3. **Iteration Guidance**: How to improve through follow-up prompts
4. **Anti-Pattern Detection**: Common mistakes and how to avoid them
5. **Best Practice Reinforcement**: Examples of excellent outputs

**Feedback Templates**:
```
feedback_templates:
  missing_evidence:
    message: |
      The AI output makes claims without citing evidence.

      PRINCIPLE: "Do not guess" - one of the core framework rules

      EXAMPLE FROM YOUR OUTPUT:
      ❌ "Config should be loaded at startup"
         (Too vague - which file? how?)

      BETTER APPROACH:
      ✓ "Config should be loaded in src/config/index.js at startup"
      ✓ "Create loadConfig() function that validates and returns config object"

      NEXT STEP:
      Ask AI to specify: "Which file should contain loadConfig()?"

    follow_up_prompt: |
      Please specify exactly WHERE config should be loaded:
      - Which file/module? (be specific)
      - How should it be passed to src/services/email.js?
      - Cite the existing code structure
```

---

## User Experience Flow

### Session 1: First-Time User (Level 0 → Level 1)

```
Session Goal: Complete Exercise 1 (Implementation Map)
Duration: 30-45 minutes
Outcome: First reusable artifact, understanding of North Star

1. Welcome & Orientation (5 min)
   - Framework overview
   - Petal/Activity selection
   - Maturity level explanation

2. North Star Review (5 min)
   - Read quality criteria
   - See example of "excellent" vs "poor"
   - Understand validation process

3. Exercise Introduction (5 min)
   - Goal and context
   - What you'll produce
   - How AI helps

4. Practice Session (20 min)
   - Scenario presentation
   - Guided prompt construction
   - AI interaction
   - North Star validation
   - Iteration (if needed)

5. Wrap-Up & Reflection (5 min)
   - Artifact review
   - Key takeaways
   - Progress update (now L1)
   - Next steps recommendation
```

### Session 5: Intermediate User (Level 1 → Level 2)

```
Session Goal: Apply learning to REAL work scenario
Duration: 45-60 minutes
Outcome: Adapted workflow for actual codebase

1. Progress Check (5 min)
   - Review completed exercises (4/7)
   - Maturity assessment
   - Readiness for real application

2. Real Work Setup (10 min)
   - Engineer brings actual ticket/code
   - Skill helps structure the problem
   - Maps to relevant exercise pattern

3. Adapted Exercise (30 min)
   - Use exercise as template
   - Apply to real codebase
   - Adjust for actual constraints
   - Validate against North Star

4. Workflow Capture (10 min)
   - Document what worked
   - Identify reusable patterns
   - Create personal playbook

5. Level Up Assessment (5 min)
   - Demonstrate L2 capabilities
   - Progress update
   - Path to L3 (Full Integration)
```

---

## Technical Implementation Roadmap

### Phase 1: Core Exercise Engine (Weeks 1-2)

**Deliverables**:
- Exercise definition format
- Scenario loader
- Prompt builder
- Basic validation (manual)

**Test Exercise**: Exercise 2 (Config Schema & Validation)

### Phase 2: North Star Validation (Weeks 3-4)

**Deliverables**:
- Criteria definition format
- Automated validator
- Feedback generator
- Iteration loop

**Test Coverage**: All 7 exercises for "Implementing Behavior in Code"

### Phase 3: Progress Tracking (Weeks 5-6)

**Deliverables**:
- Maturity level calculator
- Progress dashboard
- Recommendation engine
- Export/reporting

**Test Scenario**: Track engineer from L0 → L2 across 5 exercises

### Phase 4: Scenario Library (Weeks 7-8)

**Deliverables**:
- 3 scenarios per exercise (beginner/intermediate/advanced)
- Reference solutions
- Anti-pattern examples
- Scenario selection logic

**Test Coverage**: 21 scenarios for Activity 2

### Phase 5: Multi-Activity Support (Weeks 9-10)

**Deliverables**:
- Extend to all 8 activities in Software Construction petal
- Cross-activity navigation
- Activity dependency mapping
- Holistic progress view

**Test Scenario**: Engineer practicing 3 different activities

### Phase 6: Beta Testing & Refinement (Weeks 11-12)

**Deliverables**:
- 10 engineer beta test
- Feedback incorporation
- Documentation
- Launch preparation

---

## Success Metrics

### Engagement Metrics
- **Completion Rate**: % of started exercises that finish
- **Iteration Rate**: Average rounds to reach North Star (target: 2-3)
- **Return Rate**: % of engineers who practice >1 session
- **Time-to-L2**: Days from first session to Applied Use level

### Learning Metrics
- **Quality Score Progression**: Average score improvement over time
- **North Star Alignment**: % of outputs meeting quality bar
- **Principle Retention**: Can engineer explain "do not guess" rule?
- **Real-World Application**: % using framework on actual work

### Impact Metrics
- **Artifact Reuse**: Do engineers use generated templates in real work?
- **Peer Teaching**: Do L3+ engineers coach others?
- **Team Adoption**: % of team members practicing regularly
- **Quality Improvement**: Measurable improvement in code review feedback

---

## Scaling Beyond Individual Practice

### Team Mode

**Concept**: Practice as a team, learn together

**Features**:
- Shared scenarios (same ticket, different approaches)
- Peer review practice
- Team North Star calibration
- Collaborative artifact creation

### Company Customization

**Concept**: Adapt to company-specific patterns

**Features**:
- Custom scenarios from actual codebase
- Company-specific anti-patterns library
- Internal tool integration (e.g., LaunchDarkly for feature flags)
- Custom North Star extensions

### Expert Contribution

**Concept**: L4 engineers contribute back to framework

**Features**:
- Submit new scenarios
- Share "excellent output" examples
- Document anti-patterns
- Create learning resources (blogs, videos)

---

## Open Questions & Decisions Needed

### Design Decisions

1. **Sandbox vs Real Code**:
   - Start with sandboxed scenarios or integrate with real repos?
   - Recommendation: Start sandbox, add real integration in Phase 5

2. **AI Model Choice**:
   - Which model for exercise execution (Opus/Sonnet/Haiku)?
   - Recommendation: Sonnet for cost/quality balance

3. **Progress Persistence**:
   - Local storage or cloud-based profiles?
   - Recommendation: Local first, cloud optional for teams

4. **Prompt Visibility**:
   - Show exact prompts or abstract behind interface?
   - Recommendation: Show prompts (educational value)

### Content Decisions

1. **Exercise Prioritization**:
   - Which exercises to build first?
   - Recommendation: Start with highest-impact (Config, Feature Flags, Error Handling)

2. **Scenario Complexity**:
   - How realistic should practice scenarios be?
   - Recommendation: Progressive - simple → realistic → production-like

3. **Failure Scenarios**:
   - Should we show "bad AI outputs" as teaching moments?
   - Recommendation: Yes, with clear explanation of what's wrong

### Partnership Questions

1. **Juliette's Involvement**:
   - What level of review/approval needed for content?
   - How to credit and maintain her vision?

2. **O'Reilly Integration**:
   - Standalone skill or O'Reilly platform integration?
   - Open source or proprietary?

3. **Community Contribution**:
   - How to enable L4 engineers to contribute?
   - Moderation and quality control?

---

## Appendix: Example Artifacts

### Artifact 1: Implementation Map Template

```markdown
# Implementation Map: [Feature Name]

## Decision Points (Runtime Branching)
| Location | Condition | Branch A | Branch B |
|----------|-----------|----------|----------|
| `handlers/signup.js:42` | User has account | Reject with 409 | Continue to create |
| `services/auth.js:15` | Feature flag `email_verification` | Send verify email | Skip verification |

## Boundaries (Contract Enforcement)
| Boundary Type | Location | Responsibility |
|---------------|----------|----------------|
| Input | `handlers/signup.js` | Validate email, password strength |
| Dependency | `services/email.js` | Call external email API |
| Output | `handlers/signup.js:78` | Return user object + status |

## Side Effects Inventory
| Side Effect | Location | Retry Risk | Idempotency Strategy |
|-------------|----------|------------|----------------------|
| DB: Insert user | `repositories/user.js:23` | Low (unique constraint) | Unique email constraint |
| Event: User created | `events/publisher.js:45` | Medium (at-least-once) | Dedupe key = user.id |
| Email: Welcome | `services/email.js:67` | High (retry on failure) | Idempotency key in API |

## Missing Context / Questions
- **Unknown**: Where is rate limiting applied? (not visible in provided code)
- **Unknown**: Is there a transaction boundary around user insert + event publish?
- **Needed**: Configuration for email retry behavior
```

### Artifact 2: Config Schema Template

```yaml
config_schema:
  service_name: welcome_email_service

  fields:
    - name: sendgrid_api_key
      type: string
      required: true
      format: "^sg-.*$"
      purpose: "Authenticate with SendGrid email API"
      behavior_impact: "Email sending fails if invalid"
      validation:
        - fail_fast: true
        - error_message: "SENDGRID_API_KEY is required and must start with 'sg-'"

    - name: from_email
      type: string
      required: true
      format: "email"
      purpose: "Sender address for all welcome emails"
      behavior_impact: "Determines 'From' field in email"
      validation:
        - fail_fast: true
        - error_message: "FROM_EMAIL must be a valid email address"

    - name: email_timeout_ms
      type: integer
      required: false
      default: 5000
      range: [1000, 30000]
      purpose: "Timeout for email API calls"
      behavior_impact: "Controls when to give up on slow email service"
      validation:
        - fail_fast: false
        - default_reasoning: "5 seconds is reasonable for most email APIs"

  loading:
    location: "src/config/index.js"
    function: "loadConfig()"
    timing: "At application startup, before accepting requests"
    passing_strategy: "Dependency injection (constructor parameter)"

  anti_patterns_found:
    - pattern: "Hardcoded from_email"
      location: "src/services/email.js:2"
      risk: "Cannot change sender without code deployment"
      fix: "Move to configuration"

    - pattern: "Ad-hoc env var read"
      location: "src/services/email.js:1"
      risk: "Config not validated; runtime failure possible"
      fix: "Load once at startup, validate, pass as dependency"
```

---

## Conclusion

This plan transforms Juliette van der Laarse's AI Flower framework from an abstract guide into a **concrete, interactive learning experience**. By creating a sandbox environment where engineers can practice AI-assisted engineering activities, we:

1. **Lower the barrier** to AI adoption
2. **Enforce quality** through North Star validation
3. **Build muscle memory** through hands-on exercises
4. **Create reusable artifacts** for real work
5. **Track progress** through maturity levels
6. **Scale learning** from individual to team to company

The skill becomes a **personal AI coach** that helps engineers surf the AI wave rather than drown in it, exactly as Juliette envisioned.

---

**Next Steps**:
1. Review this plan with stakeholders
2. Prioritize Phase 1 deliverables
3. Create first prototype with Exercise 2
4. Test with 3-5 engineers
5. Iterate and expand

**Questions for Discussion**:
- Does this capture Juliette's vision?
- What should we build first?
- How do we measure success?
- Who are our beta testers?
