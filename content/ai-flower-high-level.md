# The AI Flower

**Framework by Juliette van der Laarse**

## Clarifying notes for the O'Reilly team

In this document, I'm zooming in on just **one petal** and **one core (engineering) activity**, and I'm showing everything the framework provides at the activity level.

In between, I've added a few clarifying notes as I go. I've clearly marked which ones I wrote specifically for O'Reilly, so you'll know what is context for you, and what is part of the actual framework.

I've spent many hours distilling the complexity of IT into a simple framework that still feels manageable, not overwhelming. I truly belief this framework can lower the barrier to upskilling engineers in AI, by giving people clear guidance and a concrete way to navigate what to learn, where to start, and what "good" can look like.

I designed it to be used modular. Engineers can quickly find what is relevant for their role or goals, without needing to absorb everything at once. It also offers a way to track growth that can scale from an individual engineer, to a team, all the way up to a company-level view.

Beyond upskilling, I think it can also help steer the broader conversation about AI for engineering. It gives people a shared structure for organizing and identifying what to talk about, so discussions naturally move beyond generic AI topics and become more specific and pragmatic. In Dutch we'd say it works like a "coat rack": it gives you a place to hang each topic, in the right spot.

Finally, it groups AI tools and learning resources by the type of work or activity you want to do, so it becomes much easier to navigate directly to what matters for you.

I genuinely believe in this framework. I think it can help engineers "surf" the AI wave that's coming at all of us. And I hope you'll feel the same kind of excitement when you read it as I did while building it.

---

## Context on Focus & Scope

### Clarifying context notes for the O'Reilly team

I personally look at the current AI transition through these **4 axes**. I realize there are models around already, but in my brain they somehow didn't click and these axes do.

Although I do belief in my flower framework, I am not claiming these 4 axes necessarily to be correct, but I want to quickly share them, mainly so you follow my train of thought.

### The Four Axes

#### ↓ AI Disruption (Top-Down)
This axis looks at AI through a business-case lens: what can AI make possible or obsolete? It can eliminate entire workflows, similar in impact to SaaS.

#### ↑ AI Enablement (Bottom-Up)
This axis looks at AI through the lens of day-to-day work: how can AI help execute specific tasks better or faster? This includes turning tasks into agents, orchestrating agents, and embedding AI into workflows. The impact is closer to automation.

#### → Durable AI (Permanent use cases - future use)
Tasks and processes you intentionally want to run with AI on an ongoing basis.

#### ← Transition AI (Temporary use cases - fixing past "mistakes" and mess)
Using AI as a temporary bridge, not the end state. For example: if you cannot automate a compliance report because your CMDB is messy, you might use AI once to clean and structure the data, then switch to cheaper, more reliable automation.

### How this relates to the AI Flower

The AI Flower is an **AI Enablement** framework: it helps engineers apply AI to concrete engineering work, per petal and per activity. It does not try to define AI strategy or business-case driven AI Disruption, but it recognizes that disruption runs in parallel and that the best outcomes often come from aligning both. The AI Flower also aims to take into account both permanent and temporary AI.

---

## The Petals

### Clarifying note & visuals for the O'Reilly team

Engineers can quickly identify which petals apply to their role, as you can see in the example images. AI-as-a-Skill is the only "mandatory" petal, teaching prompt engineering, Human-in-the-loop flow design, AI Ethics, etc.

Out of scope in this flower: Data science, ML engineers, and other professions "building" AI. This flower isn't for reschooling into AI fields, but for upskilling engineers to use AI and work in an industry where most of their systems will now connect with AI in some way or form.

### The Eight Petals

1. **AI as a Skill** (Core - Mandatory)
2. **Business & Domain Understanding**
3. **Software Construction** *(This is the petal zoomed in on in this document)*
4. **Platform & Delivery Engineering**
5. **Quality, Security & Risk Engineering**
6. **Systems Architecture & Design**
7. **Data Engineering & Responsible Consumption**
8. **Engineering Collaboration & Flow**

---

## Software Construction

> The craft of translating intent, requirements, and design into correct, readable, and maintainable software. This petal focuses on code-level behavior, correctness, structure, and the immediate practices that make software understandable and evolvable.

### Scope Note

Software Construction covers code-level behaviour, structure, correctness, and implementation practices. System-level architecture, domain modelling, and cross-service design belong under Systems Design & Architecture. Delivery pipelines and operational execution belong under Platform & Delivery Engineering. System-level testing, security, compliance, and risk belong under Quality, Security & Risk Engineering.

### Core Activities

- Clarifying Requirements & Behavior (Before Coding)
- Implementing Behavior in Code (incl. configuration & feature flags)
- Writing Clean, Maintainable Code
- Ensuring Correctness & Robustness
- Refactoring & Restructuring Code
- Verifying Behavior with Tests
- Diagnosing & Fixing Unexpected Behavior
- Building Consumer Interfaces & Contracts (API, UI & accessibility)

---

## Tooling & Models

For this petal, these are the tools and models you can use to execute the core activities.

### Chat models for thinking work

You can use these when you are clarifying behavior, writing specs, exploring edge cases, or reasoning about trade-offs before you touch code.

- Generic chat functions of: ChatGPT (OpenAI), Claude (Anthropic), Gemini (Google)
- Consider embedded GPT, in example the TachyonGPT extension in Azure DevOps that can read your user stories.

### IDE copilots for implementing behavior in code

These are best for day-to-day coding because they sit inside your editor and help with edits, refactors, navigation, and small design decisions.

- GitHub Copilot (VS Code, JetBrains, etc.)
- Claude Code workflows (commonly used via VS Code setups)
- Gemini Code Assist (VS Code, JetBrains)
- Amazon Q Developer (IDE + CLI)
- JetBrains AI Assistant (JetBrains IDEs)
- Cursor (AI-first code editor)

### Review and bug-finding assistants

Useful for catching issues early, proposing safer diffs, and improving robustness.

- Copilot agent features for PR-oriented changes
- Gemini Code Assist for PR review support
- Cursor bug-finding / change-review helpers

### ⚠️ Guardrail note for "agent mode"

When you use agentic features (tools that can edit many files, run terminal commands, or operate across a repo), treat them like a powerful teammate: Prefer diffs/PRs over direct edits; Require tests + lint + build to pass; Keep secrets out of prompts, local files, and terminal history; Use least-privilege tokens and access scopes.

> **Clarifying note for the O'Reilly team:**
> Ideally this should be a living library where experts from the community can update and add. You could even link blogs or podcasts or video interviews here by experts, discussing pro's and cons or discussing the usefulness tools for this purpose in general. The aim of this section is to make visible what is out there, as objectively as possible, expert opinion can add depth in providing actual recommendations.

---

## Clarifying Requirements & Behavior (Before Coding)

### Overview

**This activity** makes explicit what the code must do, must not do, and how it must fail, before you implement or change it. You translate vague requirements into precise, testable "when X, then Y" behavior rules, including edge cases and error handling, so implementation and testing do not rely on interpretation.

**AI can help** generate those rules, surface assumptions, and find missing scenarios by comparing the proposal with existing code, tests, and specifications to detect contradictions and gaps.

### Example - Using AI in this activity

If a ticket says "users should be able to reset their password," AI can help you turn that into explicit, testable behavior rules. For example: what the user sees if the email address does not exist (avoid account enumeration), what happens when the reset link is expired or already used, what happens if the user clicks twice, and what happens if the email service is down. AI can also compare the proposed behavior with existing code and tests to find what is already implemented, where the flow differs across channels, and where a change could break existing login, account recovery, or rate-limiting behavior.

### Objectives within this Activity

- Understand the purpose, stakeholders, and constraints before writing code.
- Translate requirements into explicit, testable behavior rules (what happens, what must not happen).
- Make scope, assumptions, and open questions explicit.
- Capture constraints that shape implementation (technical, operational, security, compliance).
- Specify success criteria and failure outcomes, including error handling.
- Clarify boundaries and consumer contracts (inputs, outputs, side effects, and compatibility expectations).

---

## What Good Looks Like - Your North Star

When you start using AI for this activity day to day, use this section as your North Star and quality bar: it defines the target state and lets you compare your AI-assisted outputs against it to see whether you are reaching this level of excellence. Higher quality in one activity strengthens the whole chain that follows.

In the ideal state, this activity produces a behavior definition that is so clear and complete that implementation and testing no longer rely on interpretation.

### Purpose, stakeholders, and constraints are explicit

- The purpose of the change is captured in a short statement that stakeholders agree on.
- The relevant stakeholders are known, and their constraints are captured (business, operational, security, compliance).
- Any constraint that shapes behavior is explicit, not implied.

### Requirements are translated into implementable, testable behavior rules

- Expected behavior is written as precise, testable rules (for example: "when X, then Y").
- Forbidden behavior is equally explicit: what must not happen, what must not be returned, and what must not be allowed.
- Behavior is specified across relevant scenarios, including edge cases and failure cases, not only the happy path.

### Scope, assumptions, and known unknowns are visible

- In scope vs out of scope is explicitly stated.
- Assumptions are listed as assumptions (not hidden in wording).
- Open questions are listed as open questions, with clear follow-up ownership or an explicit decision to proceed with known risk.

### Success and failure outcomes are defined

- Success criteria are specific and observable.
- Failure outcomes are defined per relevant failure category (invalid input, dependency failure, timeout, partial failure).
- Error handling is explicit: what the caller observes, what gets retried (if applicable), and what is logged or not logged.

### Boundaries and interfaces are clear and protected

- Inputs, outputs, and side effects are explicitly written down (including events sent, state changes, and external calls).
- Who depends on it is explicit. Systems, components, or teams that rely on this behavior (upstream and downstream) are known, clear, and documented.
- Compatibility expectations are stated explicitly (breaking vs non-breaking, versioning, deprecation, migration/rollback considerations where relevant).

### Verification is built in

- It is clear how the behavior rules will be verified (tests and, where relevant, runtime signals such as logs/metrics/traces).
- There are no stated rules that cannot be validated or traced to implementation.

### Overall Result

When following this North Star is met, a reviewer, teammate, or AI agent can predict what will happen for the relevant scenarios, implement the change without needing follow-up clarification, and explain consumer impact before code changes begin.

> **Clarifying note for the O'Reilly team:**
> Any form of feedback or input on this information is always welcomed. I can also setup my own smaller review groups when needed. This section is an aggregation of best practices for this activity. All of these should feel intuitive. Sharing it in one place just helps provide them a north star to reach with their AI adoption.

---

## Try It In Practice

This section offers hands-on exercises you can try and adapt in your own work context. Each exercise helps you build experience step by step and produces a tangible work product you can compare against the North Star to see whether you are moving toward that target state. Use them to get in some practice, and tweak and change them to yield high value output in your specific context.

### Translate requirements into explicit behavior rules

#### Exercise 1. Behavior specifications draft from vague text

Ask AI to produce a short behavior spec draft with two parts. In your prompt, instruct AI: do not guess. If something is not stated in the inputs you provide, it must be marked unknown.

**Part A: Context header (always required)**
- Purpose of the change (1–2 sentences)
- Who this is for (stakeholders and who relies on it), or unknown
- Constraints that shape behavior (security, privacy, operational, compliance, performance), or unknown
- For each listed constraint: the concrete behavior implication stated as must / must not

**Part B: Behavior definition (always required)**
- Inputs, outputs, and side effects are explicit (including events sent, state changes, and external calls)
- Rewrite the requirement into explicit, testable rules using this format:
  - "When [condition], the system must [outcome]."
  - "When [condition], the system must not [outcome]."

In your prompt, ask AI to:
- keep terminology consistent with the domain language used in the ticket or specification
- separate facts from assumptions (label assumptions explicitly)
- list missing decisions needed to make the behavior implementable and testable
- include edge cases and failure cases, not only the happy path
- explicitly include scenarios around duplicates, retries, concurrency, and time windows when they are relevant (for example: double submit, repeated calls, expired links, eventual consistency, ordering)

### Make scope, assumptions, and open questions explicit

#### Exercise 2. Assumption mining

Ask AI: "Which assumptions would I be making if I implement this as written?"

In your prompt, ask AI to:
- list assumptions explicitly and separate them from stated facts
- group assumptions into: user-visible behavior, security and privacy, compatibility, and operational behavior
- mark each assumption as "confirmed" or "unknown" based on the provided evidence (requirements, specs, tests, code)
- convert unknown assumptions into a short list of open questions

#### Exercise 3. In-scope / out-of-scope split

Ask AI to produce three lists:
- in scope
- out of scope
- related but not now

Use this to prevent scope creep and to keep behavior definition reviewable.

### Specify success and failure outcomes

#### Exercise 4. Error behavior and failure outcomes draft

Ask AI to draft outcomes for success and for failure.

In your prompt, ask AI to include:
- main success outcomes (what the caller observes)
- failure outcomes grouped by failure category (invalid input, not found, dependency failure, timeout, conflicts, rate limiting, partial failure)
- caller-visible error details (status or error type, response shape, and what is safe to expose)
- what must be logged or must not be logged when failures occur
- where the requirement does not specify failure behavior and a decision is needed
- where relevant: what happens on retry, whether the operation must be idempotent, and what must happen on duplicate requests

### Make interfaces and dependents explicit

#### Exercise 5. Impact on other systems and teams note

Ask AI to draft a short impact note focused on who relies on the behavior.

In your prompt, ask AI to cover:
- what changes and what stays stable
- which systems, components, or teams rely on this behavior (upstream and downstream)
- which interface they rely on (API endpoint, event, data field, UI flow)
- what can change without breaking others, and what cannot (breaking vs non-breaking)
- behavior changes that might not be technically breaking but can still surprise others (validation strictness, edge-case handling, error semantics)
- versioning, deprecation, migration, or rollback notes when relevant

### Check alignment with existing reality and build in verification

#### Exercise 6. Contradictions, gaps, and verification mapping against code, tests, and specs

Provide AI with:
- your proposed behavior rules
- relevant snippets (existing tests, code paths, spec text, API docs, event schemas)

Ask AI to output four lists. Also instruct AI: do not infer. Each claim must be backed by a pointer to the evidence you provided (file, test name, function, snippet).

1. **Already true today:** which rules are already implemented and where
2. **Contradictions:** where current behavior conflicts with the proposed rules
3. **Gaps:** which important scenarios are missing or undefined
4. **Verification mapping:** for each behavior rule, how it will be verified
   - existing test (name or location)
   - new test needed (test type and target)
   - runtime signal (log/metric/trace) if relevant
   - Also flag any rule that has no verification path.

Use this to prevent "paper specs" that do not match the system, and to ensure the behavior definition is verifiable before code changes begin.

> **Clarifying note for the O'Reilly team:**
> These exercises are intentionally a bit ad hoc. They are meant to help engineers get a feel for what is possible and to practice translating these core activities into effective AI enablement. I do not expect engineers to keep running these flows manually. I also do not expect these exercises to be comprehensive or perfectly tailored to every context.
>
> The point is to try them on real work, get value quickly, and let that experience surface additional, context-specific experiments. Over time, many of these patterns can be automated through agents, probably by orchestrating multiple agents together. Those automation skills are covered in AI-as-a-Skill. The goal of this petal is not 1-on-1 adoption of these exercises, but learning how to use AI when working on this core activity in a way that still facilitates reaching the north star. They aim to give them practice, initial value, and mainly: insight.

---

## Learning Resources

An overview of resources that can help you master this activity, such as technical blogs, trainings, YouTube videos, and internal documentation. Building a high-quality library takes time, so this section will grow and improve over time as new, relevant resources are discovered and validated.

- **Blog** | [Case Study: Using AI for Requirements Analysis](#)
- **Blog** | [How we use AI to write Requirements](#)
- **Article** | [How to use GenAI for Requirements Gathering and Agile User Stories](#)

> **Clarifying note for the O'Reilly team:**
> This is the only section I have not completed yet, because I focused first on the other parts of the framework. In your context, you can likely link to your own internal resources: blogs, talks, workshops, podcasts, etcetera.
>
> Before we connected, I assumed I would publish this independently and I considered building a resource layer around it myself. For example: short trainings per petal, co-created with friends across different IT disciplines, where each person runs real experiments against the core activities and models and shares what worked. This would facilitate true community input and further improvements of the framework.
>
> Another idea was a podcast series with episodes per petal, or on cross-cutting AI topics such as human-in-the-loop design and risk patterns, each featuring experts with practical experience. I have quite a good network in the Netherlands, if I say so myself, so I would be able to make this work.
>
> For these podcasts, the framework offers the additional benefit that it makes topics go beyond generic AI talk. In example: General risk in AI discussions tend to stay shallow and repetitive. When you anchor it to a specific activity, such as using AI to define requirements and intended behavior, the risks and failure modes become concrete and context-specific, which makes both the upside and the potential harm much clearer.
>
> I have many ideas for growing this into a community-driven effort: engineers empowering engineers. I am excited to help set this up, and I'm equally curious what formats and resource types you think would work best!

### Easy Navigation Note

Despite having just a few learning resource examples, I kept this section in the document to show how the framework can be used to structure and curate learning content. Instead of scrolling through long, mixed lists, users can pick the relevant petal, zoom in on the specific core activity they want to master, and find the most relevant resources gathered in one clear place.

---

## Considerations (Human-in-the-Loop & Risks)

### Human-in-the-loop considerations

- **Consider keeping a human in the loop when a default must be chosen.** A default is often not specified in the requirement. Choosing one can materially change user-visible outcomes, permissions, or data exposure. A human can make the default an explicit decision, document it, and confirm it with the relevant stakeholder when the impact is unclear.

- **Consider keeping a human in the loop when the requirement is open to interpretation.** If multiple interpretations are plausible, different people (and AI) may implement different behavior while still believing they followed the requirement. A human can choose the intended interpretation, write it down as explicit behavior rules, and resolve open questions before implementation starts.

- **Consider keeping a human in the loop when AI describes "current behavior".** AI output can sound confident while being incorrect. If you rely on it as fact, you can base decisions on a false view of the current system. A human can treat AI statements as hypotheses and validate them against evidence (tests, code, specifications, or reproducible behavior).

### Highest risks for this activity

- **Silent assumptions.** AI can turn vague requirements into detailed-sounding behavior rules, and it may fill in missing information without clearly labelling it as an assumption. If that happens, the team can implement and test "made-up clarity". The impact is mismatched expectations between stakeholders, code, and tests, and rework after review or release.

- **Hidden defaults.** When requirements do not specify a default, AI (or the engineer) may propose a "reasonable" choice to complete the behavior description. That choice can later turn out to affect user-visible outcomes, permissions, or data exposure, or it can conflict with consumer expectations. The impact is product impact, contract breakage, or behavior changes that are hard to roll back safely.

- **Contract surprises.** AI can optimize for consistency or correctness and suggest changes that seem harmless, while they still change observable behavior for consumers (for example: validation strictness, error semantics, or edge-case handling). The impact is consumers being surprised or breaking in production even if the interface shape did not change.

For deeper guidance on risk assessment and human-in-the-loop design, see AI-as-a-Skill. The points above are a starting set of considerations for this activity. They are not a complete list of risks or guardrails. In AI-as-a-Skill, you will learn how to identify relevant risks and select appropriate human-in-the-loop guardrails for your specific context.

> **Clarifying note for the O'Reilly team:**
> I happen to also manage our Security team, and I planned on starting an expert group of engineers and security experts to deep dive into all activities and their potential risks. I hired an absolutely brilliant "dr." in Cyber Security early 2025 and planned on adding her to this group as main contributors. This is something I can still setup.
>
> In the meantime, this information could already be published as is. It is not incorrect. It can probably just be sharpened and expanded and I think that is something that can be added in a more agile way.

---

## Adoption Maturity Levels

Use these levels per core activity to see how far you've progressed, from not started to leading others. Because every core activity uses the same scale, you can aggregate your scores into a maturity view per petal and across the entire AI Flower. Scoring is simple: Level 0 = 0, Levels 1–4 count as 1+2+3+4 = 10 points total, which you can easily convert into a percentage.

### Level 0 - Not started yet

For this core activity, you have not yet engaged with AI support in a meaningful way. You may be aware it exists, but you have not reviewed the activity's north star or guidance, and you are not yet experimenting with AI as part of how you approach this activity.

### Level 1 - Exploration & Experimentation

You've oriented yourself on the activity's intent and north star. You've reviewed the recommended resources and guidance, and you've tried enough of the practical exercises to form an initial, hands-on understanding of how to apply AI to this activity. You've read the risks and human-in-the-loop guidance and can follow it, even if you're not yet independently identifying all risks yourself.

**Typical signals:**
- You can explain what "good" looks like for this activity and what failure looks like.
- You've tried a starter set of exercises and can name what was useful vs unreliable.
- You can describe the main risks and the intended human checkpoints for this activity.

### Level 2 - Applied Use

For this core activity, you are actively translating the activity's north star and practical exercises into your own work context. You adapt prompts, workflows, and inputs to match your real constraints, and you iterate through trial and error until the approach reliably produces outputs that meet the quality bar for this activity. You are no longer just "trying AI"; you are shaping a setup that works for your day-to-day execution of this activity. At this stage you develop a practical feel for where AI creates real value in your work, where it tends to break down, and what you need to change to keep outcomes aligned with the north star. You may begin exploring more automated or agent-like setups, but the focus remains on making a reliable, context-fitted way of working.

**Typical signals (not requirements):**
- You've adapted exercises into 1–2 repeatable workflows that fit your real work.
- You can explain what you tweaked (inputs, constraints, prompts, verification steps) and why it improved quality.
- You can point to recurring failure patterns for this activity and how you respond when they appear.
- You can name the situations in your own work where AI is genuinely helpful for this activity, and where it is not worth using.

### Level 3 - Full Integration

For this core activity, using AI is now a normal part of how you work. You apply it fluidly in day-to-day execution, without it feeling novel or experimental. Your approach is stable enough that you can reliably reach the activity's north star without repeated trial-and-error each time. Importantly, your capability is no longer just "usage," but judgment: you can use AI responsibly in this activity because you understand the real risks, the typical failure patterns, and the points where human judgment must remain in control. You actively evaluate and improve your own workflow over time, optimizing for both quality and safety, not just speed. At this stage you competent: your AI-assisted outcomes for this activity are consistently trustworthy, reviewable, and aligned with the intended standard. You probably also started "automating" your AI use through agents, and agent orchestration.

**Typical signals (not requirements):**
- You use AI in most relevant situations for this activity as a default, not as an exception.
- You apply verification and human-in-the-loop moments intentionally, scaled to impact and uncertainty.
- You can clearly explain the key risks and failure modes for this activity, and the guardrails you use to prevent them.
- You proactively refine your prompts, templates, checks, or workflow based on what you observe in real work.
- Others can review and build on your AI-assisted outputs with minimal clarification, because quality and structure are consistent.

### Level 4 - Leadership & Evangelism

For this core activity, you operate as a local expert and multiplier. You not only use AI responsibly and effectively yourself, but you actively raise the quality and speed of adoption for others in your company. You translate the generic north star and exercises into company-specific use cases, examples, and experiments that fit your tooling, constraints, and risk posture, so that engineers at earlier levels can learn faster and avoid common mistakes. You are a go-to person for shaping "how we do this safely," and you regularly lead or influence discussions on risks, failure modes, required human-in-the-loop moments, and practical guardrails. Your contribution is not just personal productivity: it is creating shared clarity, reusable assets, and better standards for responsible AI use in this activity across teams.

**Typical signals (not requirements):**
- You create and maintain reusable, company-specific assets (use cases, exercise variants, templates, checklists, examples) that help Level 1–2 engineers get started safely.
- You coach others (including those from level 3) through real work and help them move from experimentation to stable daily practice.
- You can articulate and defend risk tradeoffs for this activity, propose practical guardrails, and align them with your organization's policies and constraints.
- You identify recurring failure patterns across people/teams and improve shared guidance accordingly.
- You can articulate your expert opinion on which AI tools or new innovations should be considered by your company because you understand the value they bring, the potential of the functionality they offer, and the trade-offs and risks.

> **Clarifying note for the O'Reilly team:**
> Currently the model describes expected behavior. I have been playing around with a more measurable definition of done. I am not certain if a measurable Definition of Done is the way to go because it would also require evidence gathering and someone reviewing said evidence. For now, I landed on the idea that I will describe behavior, and I can offer the definition of done as optional for those engineers or companies in the position to review submitted evidence.

---

## Wrap-Up

### Clarifying context notes for the O'Reilly team

I started building the Flower because I kept seeing the same gap: a small group of early adopters moved fast with AI, while many engineers around me, colleagues and friends across the industry, wanted to move too but felt overwhelmed. Not for lack of motivation, but because there is so much noise, so many tools, and no clear starting point. I was frustrated that there wasn't a clear framework that engineers could actually use. The question kept following me: what would help engineers adopt AI in a way that feels doable and empowering?

This question kept repeating in my head, over and over again, triggered by strategic work sessions, and in honest conversations with my own teams and with friends in the industry. Before I landed my current role, I've spent years working on skill models and enablement systems for engineers, so I had plenty of ideas on how I would tackle this issue. But I kept telling myself I didn't have the time. And the longer I waited, the more people I cared about stayed stuck. When more news on layoffs and "AI-first" shifts started to be reported in national media, I stopped postponing it. If the industry is changing this fast, everyone deserves a fair chance to learn. So I used spare time and vacation days to build the framework.

The first version was far too big: 100+ activities, each with a long list of exercises. It was thorough, but it raised the barrier instead of lowering it. So I simplified it on purpose, until it felt feasible. Something you can start with today, without needing to overhaul your life. More can always be added over time, but the core matters most. Once engineers master the core activities, they have enough grounding to explore, adapt, and build what fits their own context. We do not need to "pre-chew" everything for them, they are smart, they are capable. They just need clarity, structure, and a path that makes progress visible.

The simple truth is: with this wave of AI, the IT industry will not be the same again. And until we move past the hype into stable, responsible integration, we're going to see things break, and we're going to see people go under. When AI gets applied too quickly, at scale, without enough understanding, systems, quality, and safety get put at risk. And when the wave moves faster than people can learn, engineers and smaller companies get hit hardest, not because they are unwilling or incapable, but because they don't have a clear starting point, or a way to build real competence.

I'm fully aware I could have packaged this into something "fancy" and monetized it. But that would defeat the purpose. I built the Flower because I genuinely want engineers, and the industry as a whole, to thrive in this AI wave. I don't want it behind a paywall. I want it freely accessible: open, shareable, and hosted in a place where it can reach as many people as possible, and where the community can contribute to it over time. In that sense, it really is a "power to the people" framework.

I'm not claiming it's perfect. But I am confident it can do real good, and that it can bloom into something bigger than a document, a shared language, a shared starting point, and eventually, a movement.

I'm reaching out to you, O'Reilly, specifically because I associate you with those same values: openness, community, craft, and raising the baseline for the industry. At the same time, I understand you're also a company and you need a sustainable model. I'd be excited to share my ideas on how this can benefit O'Reilly as a business as well, without compromising the core principle: I want the framework itself to stay open and accessible for everyone to use.

---

*framework by Juliette van der Laarse*
