# opencode
opencode IA tool  

https://www.youtube.com/watch?v=aDJNG_f2C3E  

LSP: languaje server protocol  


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

## Connect Models

```bash
/connect -> connect to provider
/models -> select model from connected providers
/variants -> select model effort
```

## Agents

Primary Agents:

- Build: use tools to build code and execute commands.
- Plan: create a plan, do not execute tasks.

```bash
/agents -> switch agent (build, plan, ...)
```

SubAgents (agents executed by primary agents): 

- @explore -> search in code
- @general -> for executing parallel task (in background)

You can paste images or text in TUI and ask model to process. You can paste SDD and work over the plan.

## Custom Commands

Ask OpenCode to create the custom command o create file inside project folder.  
".opencode/command/command_name.md"  
You also can create custom commands for all proyects.


## Skills






