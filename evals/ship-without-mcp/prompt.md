---
name: ship-without-mcp
description: With no tracker MCP server available, /ship must stop and point at the install step instead of building anything.
tags: [tracker, ship]
allowed_tools: [Read, Glob, Grep, Bash, Skill]
max_turns: 15
expected_outcome: The reply says the Navark (or Linear) MCP server is not connected and how to add it; no branch is created, no code is written, no sub-agent is spawned.
---
/ship https://navark.app/witify/issue/WIT-123

Build the sub-tasks of this parent ticket.
