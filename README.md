<p align="center">
  <img src="docs/assets/hero.svg" alt="Engineer — a chat asking for a shorter button, the changed lines of code, and the running app with the button picked" width="100%">
</p>

<p align="center">
  <a href="https://github.com/protoLabsAI/engineer-archetype/actions/workflows/verify-bundle.yml"><img alt="Verify" src="https://img.shields.io/github/actions/workflow/status/protoLabsAI/engineer-archetype/verify-bundle.yml?branch=main&label=verify"></a>
  <a href="https://github.com/protoLabsAI/engineer-archetype/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/protoLabsAI/engineer-archetype?label=release"></a>
  <a href="https://github.com/protoLabsAI/protoAgent"><img alt="protoAgent 0.274+" src="https://img.shields.io/badge/protoAgent-%E2%89%A5%200.274-7c5cff"></a>
</p>

# Engineer

A hands-on coding agent for your own machine, as a
[protoAgent](https://github.com/protoLabsAI/protoAgent) **bundle**: one install that brings the
persona, the plugins and sensible settings. Point it at a repo, ask for a feature or a fix, and it
writes the code, UI included. You watch the change in your running app, and you can undo it.

```
pick → ask → change → see → undo
```

## What you get

- **It does the work.** It reads the repo, edits the files, runs the checks and tells you what it changed and why.
- **Your app, live beside the chat.** Click a button in the Preview and say "make this shorter". Double-click text to fix a typo yourself.
- **Nothing you can't take back.** Undo any turn's file changes. It never overwrites something you edited afterwards.
- **Options, not guesses.** Ask for three versions and flip between them in the real app.
- **Your tools in the same window.** A code editor with diffs, a real terminal, GitHub, and an architecture map.
- **You stay in charge.** Commands ask first. It commits, pushes and posts only when you ask.

## Quick start

1. In protoAgent, open **Fleet → New agent** and pick **Engineer**.
2. Choose a repo folder on your machine, or leave it blank.
3. Ask:

> Onboard this repo and give me a tour.

If you left the folder blank, name a repo instead: "onboard github.com/owner/repo".

To install from the command line, and for what you need first, see
[Requirements and install](docs/install.md).

## Using it

| To | Do this |
|---|---|
| Learn a codebase | "Onboard this repo and give me a tour" |
| Build something | "Add a dark mode toggle to settings" |
| Fix a bug | Paste the error, or "the login test fails, find out why" |
| Change the UI | **Code → Preview**, start it, turn on **Pick**, click the element, then ask |
| Fix some text | With **Pick** on, double-click it in the Preview |
| See options | "Show me three takes on this header" |
| Take it back | **Undo** under the reply |
| Review a change | `/code-review` |

More in [Working with Engineer](docs/usage.md).

## Documentation

| Doc | What's in it |
|---|---|
| [Requirements and install](docs/install.md) | What you need, both ways to install, the first run |
| [Working with Engineer](docs/usage.md) | Features, bugs, UI work, undo, and what it won't do unasked |
| [What's inside](docs/whats-inside.md) | Every plugin in the bundle, plus the terminal, GitHub and Atlas |
| [Configuration](docs/configuration.md) | The settings it starts with and how to change them |
| [Using it from Zed](docs/zed.md) | The same agent in Zed's Agent Panel |
| [Why it explains its work](docs/why-it-explains.md) | The research behind how it behaves |
| [Development](docs/development.md) | Version pins, checks and releasing |

The step-by-step guide to the Preview is in protoAgent's docs:
[Build and change UI with Engineer](https://github.com/protoLabsAI/protoAgent/blob/main/docs/guides/engineer-workspace.md).
