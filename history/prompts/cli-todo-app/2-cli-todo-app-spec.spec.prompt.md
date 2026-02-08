---
id: 2
title: "cli-todo-app-spec"
stage: "spec"
date_iso: "2026-02-05"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "cli-todo-app"
branch: "001-cli-todo-app"
user: "user"
command: "/sp.specify"
labels: ["spec", "todo", "cli", "python"]
links:
  spec: "specs/001-cli-todo-app/spec.md"
  ticket: null
  adr: null
  pr: null
files_yaml:
  - "specs/001-cli-todo-app/spec.md"
  - "specs/001-cli-todo-app/checklists/requirements.md"
tests_yaml:
  - "none"
---

# Prompt
```
Build a basic command-line todo app with in-memory storage using
Agentic Dev Stack (spec → plan → tasks → Claude Code).
No manual coding allowed.

Core features:
- Add todo
- View todos
- Update todo
- Delete todo
- Mark todo complete

Success criteria:
- All 5 features work in one runtime session
- Runs fully offline
- Clean Python project structure
- Readable, testable code
- Compatible with Python 3.13+

Constraints:
- Python only (3.13+)
- In-memory storage only
- Console-based UI
- No external DB, files, web, or GUI
- Use UV for environment

Not building:
- Persistence
- Auth or multi-user support
- Advanced todo features
- Web/API/AI components
```

# Response
Created a comprehensive specification for the CLI Todo Application based on the provided feature description. The specification includes:

1. Overview of the command-line application with in-memory storage
2. User scenarios and testing considerations
3. Five functional requirements covering all core features:
   - Add Todo Feature
   - View Todos Feature
   - Update Todo Feature
   - Delete Todo Feature
   - Mark Todo Complete Feature
4. Non-functional requirements covering performance, usability, compatibility, and technical constraints
5. Key entities (Todo Entity) with attributes defined
6. Assumptions about user environment and application behavior
7. Success criteria aligned with the specified requirements

Additionally, created a quality checklist to validate the specification completeness. The specification adheres to all constraints specified in the original request and focuses on user value without implementation details. The feature is now ready for the planning phase (/sp.plan).