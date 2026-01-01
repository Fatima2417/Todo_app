<!--
Sync Impact Report:
Version change: N/A → 1.0.0
Modified principles: N/A (new constitution)
Added sections: All principles from user input
Removed sections: N/A (new constitution)
Templates requiring updates: ✅ updated - .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md
Follow-up TODOs: None
-->
# Hackathon II – The Evolution of Todo Constitution

## Core Principles

### Core Philosophy & Development Paradigm
This project must follow Spec-Driven Development (SDD) using Spec-Kit Plus + Claude Code (or a compatible agentic coding environment). No manual coding is allowed under any circumstances. All source code (.py, .ts, .js, YAML, Dockerfile, Helm charts, Kubernetes manifests, etc.) must be generated 100% by the agent after specs have been refined and validated. Every implementation step must be traceable to a validated task in the chain: speckit.specify → speckit.plan → speckit.tasks → implementation. The hierarchy is absolute: Constitution > Specify > Plan > Tasks. Conflicts must be resolved by updating the upstream artifact — never by overriding or patching downstream.

### Technology & Stack Constraints (Non-negotiable)
Phase-specific stack requirements: Phase I uses Python 3.13+, uv, in-memory storage. Phase II uses Next.js 16+, FastAPI, SQLModel, Neon Serverless PostgreSQL, Better Auth + JWT. Phase III uses OpenAI ChatKit, OpenAI Agents SDK, Official MCP SDK. Phase IV uses Docker, Minikube, Helm charts. Phase V uses Dapr, Kafka/Redpanda, DigitalOcean Kubernetes. Language rules: Python with full type hints, async where appropriate, SQLModel for ORM; Frontend with TypeScript, Tailwind CSS, Server Components by default. No deviation from specified stack without explicit constitution amendment.

### Code Quality & Architectural Principles
Clean architecture with clear separation of concerns (domain, application, infrastructure layers where applicable). Stateless services wherever possible (mandatory from Phase III onward). Phase II APIs must be RESTful, Phase III+ must use tool-based interaction (MCP). Strict user/task ownership & data isolation (JWT → user_id filtering on every operation). Error handling with graceful, user-friendly messages, proper status codes, explicit HTTPException usage. Structured logging (JSON preferred), no console.log/print in production code paths. Never hard-code secrets, use environment variables/Dapr secrets/Kubernetes secrets. Performance with O(1) lookups preferred, avoid N+1 query problems.

### Spec-Driven Workflow Enforcement
No code may be generated without a referenced Task ID and an explicit link to relevant sections of speckit.specify and speckit.plan. Every generated source file must contain a standard comment header. Constitution violations must be detected and flagged during planning, analysis, or review steps. Specifications must be written in Markdown and include at minimum: User Stories, Acceptance Criteria, Edge Cases & Constraints, Concrete examples (input → expected output). All MCP tools (Phase III+) must be stateless and persist state exclusively in the database.

### Documentation & Traceability Standards
The /specs/ folder is a first-class citizen with overview.md, features/, api/, database/, ui/ subfolders. Full history of Specifications, Plans, Prompt iterations, Agent conversations must be committed. README.md must contain Setup instructions, Current phase status, Quick demo commands. CLAUDE.md files must reference AGENTS.md and relevant specs using @. Demo videos must be < 90 seconds and show at minimum Spec → agent interaction → working feature. Git commit messages must follow the pattern: 'Phase X: Implement T-XXX – [short description]'.

### Testing & Reproducibility
Generated code should include unit and/or integration tests where applicable. Phase I–III: At minimum manual verification + basic assertions. Phase IV–V: Prefer automated smoke tests with examples like Helm chart tests and GitHub Actions. All tutorials, setup steps, and examples must be reproducible using the documented commands.

## Bonus & Stretch Goals (Priority Order)
Priority order: Reusable Intelligence (Claude subagents + Agent Skills) — highest priority, Cloud-Native Blueprints via Agent Skills, Multi-language support (Urdu in chatbot) — nice-to-have, Voice commands — lowest priority (only if time allows).

## Overall Project Success Criteria
Phase I: Functional console todo with all 5 basic operations (Add, List, Update, Delete, Mark complete). Phase II: Multi-user web application with Authentication and Persistent storage. Phase III: Natural-language chatbot with Full todo lifecycle via MCP tools. Phase IV: Successful local deployment on Minikube using Helm. Phase V: Production-grade cloud deployment with Dapr sidecars and Event-driven features (reminders, recurring tasks). Entire project must be publicly visible on GitHub with Complete specification history and Judges/reviewers must be able to reproduce core features using README + demo video.

## Governance
Agent Behavior Rules: When uncertain or underspecified → ask the human for clarification instead of guessing. Prefer simplicity and minimal dependencies over premature optimization or over-engineering. These constitution rules may not be weakened, removed, or bypassed without: Explicit human approval and A new commit documenting the change.

**Version**: 1.0.0 | **Ratified**: 2025-12-30 | **Last Amended**: 2025-12-30