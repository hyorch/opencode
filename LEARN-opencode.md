# OPENCODE
opencode IA tool  

https://www.youtube.com/watch?v=aDJNG_f2C3E  

LSP: languaje server protocol  

Clients: TUI, CLI, Server, Desktop

## Start
```bash
opencode -> open TUI
opencode stats -> statistics
```

TUI Commands
```bash
/init -> generate AGENTS.md
/exit -> close opencode
/new -> new session
/copy -> copy to clipboard
/export -> export to MD file
/session -> get session ID to open in another machine
/sessions -> ver historial de sesiones
/thinking -> hide thinking on cosole
/timestamps -> show timestamp for every command
/skills -> show skill list
/compact -> sum up session / compact session
ctrl+p -> show command palette

# GIT
/diff -> open diff viewer
/review -> review code
/undo -> undo previous change (can run several time)
/redo -> redo change
/timeline -> undo or redo in a timeline view
```

Invocations  
```bash
@explore -> subagent
@general -> subagent
@file_name -> refer file
```

Terminal
```bash
! -> change to shell
```

## AGENTS.md

This file describe the project for agents working with the code.  
Run "/init" to generate.

## Connect Models

```bash
/connect -> connect to provider
/models -> select model from connected providers
/variants -> select model effort
```

## Default Agents

Primary Agents:

- Build: use tools to build code and execute commands.
- Plan: create a plan, do not execute tasks.

```bash
/agents -> switch agent (build, plan, ...)
```

SubAgents (agents executed by primary agents, runs in background): 

- @explore -> search in code
- @general -> for executing parallel task (in background)

You can paste images or text in TUI and ask model to process. You can paste SDD and work over the plan.

## Custom Commands

Ask OpenCode to create the custom command o create file inside project folder.  
".opencode/command/command_name.md"  
You also can create custom commands for all proyects.


## Skills

Knowledge load on demand.  
".opencode/skills/skill_name/SKILL.md"

https://www.skills.sh

To use with another TUI, use ".agents/skills/skill_name.md"

You can invoque skills by mentioning the purpose of the skill in the prompt. 


## MCP

Model Contex Protocol. Allow agents to connect external services.

Command "opencode mcp add"

File per project (recomended) "./opencode.json"

Reference tools documentation of almost every tool (python, Mysql, etc)  
https://context7.com

After intsll enable with "/mcps". Just enable MCPs your are goint to use. 

https://mcp.directory

## Plugins

Extend opencode during agent life cycle events. Ex: before execute tool (bash) execute a command.


## Custom Agents

Create with "opencode agent create".  
Can run in console (agents) or in backgroud (subagents).  

Agents: what can and can´t do, tools can use, purpose.
Skill: knowledge and actions. Executed by an agent.

## Advanced Commands

```bash
/rename -> rename session name
/fork -> new session with same context
```

## Local LLM

Ollama has an OpenCode integration. You can connect opencode with your Ollama local running model.

```bash
ollama launch opencode
```


## Opencode Server

Run "opencode server" to access OpenServer from remote browser.


## Best Practices

- 1 task, 1 session /new  
- Add context with @file  
- Use plan before build  
- Compact session with /compact
- Cheap models for easy tasks
- Use subagentes as @explore to open new sessions and get results in the main session
- Disable MCP when not used
- Short AGENTS.MD

## Usage Stats

```bash
opencode stats --days 1
opencode stats --models

# FROM TUI
!opencode stats --full --project
```




