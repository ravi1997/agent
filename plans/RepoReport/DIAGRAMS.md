# Diagrams

## Architecture Overview

```mermaid
graph TD
    User[User] --> Entry[Entrypoints]
    Entry --> Router[Prompt Router]
    Router --> Workflow[Workflow Engine]
    Workflow --> Skills[Skills Library]
    Skills --> Gates[Gates]
    Gates --> Output[Final Artifact]
    
    subgraph "Agent OS Core"
        Entry
        Router
        Workflow
        Skills
        Gates
    end
    
    subgraph "Memory"
        State[State Files 09]
        KnownIssues[Known Issues 14]
    end
    
    Workflow <--> State
    Workflow <--> KnownIssues
```

## Data Flow: Issue Fix Loop

```mermaid
sequenceDiagram
    participant GH as GitHub
    participant Agent as Agent OS
    participant Dev as Sub-Agent
    participant Test as Test Runner
    
    GH->>Agent: New Issue (P0)
    Agent->>Agent: Check Known Issues
    Agent->>Dev: Spawn Fixer
    Dev->>Dev: Reproduce & Fix
    Dev->>Test: Run Tests
    Test-->>Dev: Pass/Fail
    alt Pass
        Dev->>GH: Open PR
        Agent->>GH: Close Issue
    else Fail
        Dev->>Dev: Retry Fix
    end
```
