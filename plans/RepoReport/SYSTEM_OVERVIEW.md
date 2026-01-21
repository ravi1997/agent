# System Overview

## Purpose

The "Agent OS" acts as a cognitive operating system for AI agents, providing a structured environment, standardized protocols, and memory management to perform complex software engineering tasks reliably.

## Architectural Layers

1. **Kernel (`agent/00_system/`)**: Defines the fundamental laws, including error handling, context management, and role definition.
2. **User Space (`prompts/`)**: Contains the "executable" prompt files that Users or Sub-agents run to perform tasks.
3. **Filesystem (`agent/`, `plans/`)**: The structured directory tree where logic resides and output is stored.
4. **Hardware Interface (DevOps)**: Docker and GitHub integrations to interact with the real world.

## Key Flows

- **Intake**: Entrypoints (`01_entrypoints`) -> Profile Selection (`03_profiles`) -> Workflow (`04_workflows`).
- **Execution**: Workflow -> Skill (`06_skills`) -> Template (`07_templates`).
- **Governance**: Gate (`05_gates`) -> Rule (`11_rules`) -> Check (`12_checks`).
