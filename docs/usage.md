# Working with Engineer

Talk to it the way you'd talk to a colleague who has the repo open.

## Learning a codebase

> Onboard this repo and give me a tour.

It reads the README and the manifest, checks the tools, runs the project's own checks, and writes
a short repo card. The tour opens the real lines of code beside the chat as it goes. If the repo has an
[architecture map](whats-inside.md#atlas-architecture-maps), the tour uses it.

## Building a feature

> Add a dark mode toggle to the settings page.

It looks at how the code already does things, makes the change, runs the checks and tells you what
it changed, why, and how it was tested. The changed files are listed under the reply, and each one
opens in **Diff**. If you'd rather drive, say so: "just give me hints", or "review what I wrote".

## Fixing a bug

> The login test fails. Find out why.

It works in order: reproduce it, narrow it down, find the cause, fix it, check it. It ends with
three points: the cause, the fix, and how that was verified.

## Changing the UI

Open **Code**, then **Preview**, and start it. That needs your approval, because it runs your
project's own dev command.

- **Pick an element.** Turn on **Pick** and click. A numbered tag appears above the message box, so you can write "make 1 match 2".
- **Pick an area.** Drag a rectangle when no single element fits.
- **Fix text yourself.** Double-click it, type, press Enter. That's a direct edit, with no message to the agent.
- **Ask for options.** "Show me three takes on this header." Flip between them above the message box, compare them side by side, then press **Use this**.

The full walkthrough, including phones, keyboards and what each marker means, is in
[Build and change UI with Engineer](https://github.com/protoLabsAI/protoAgent/blob/main/docs/guides/engineer-workspace.md).

## Taking it back

Press **Undo** under a reply to put back the files that turn changed. **Undo to here** on an older reply also
undoes the ones after it.

Undo won't overwrite your work. If a file changed after that turn, it leaves the file alone, names
it, and offers to undo the others. It can't undo commits, or things a command changed outside the project
or in folders like `node_modules`.

## What it won't do unless you ask

- **Run commands without asking.** Read-only git is the exception. You can [allow more](configuration.md#commands-that-skip-approval).
- **Commit, push, or open or merge a pull request.** You have to ask in that message; an earlier request doesn't carry over.
- **Post to GitHub.** It can't at all until you [turn writes on](configuration.md#github-writes).
- **Hand work to another agent.** See [coding delegates](configuration.md#a-coding-delegate).

## Commands you can type

`/code-review`, `/grill` (questions your plan until it holds up) and `/due-diligence` come from the
`craft` plugin. `/issue` files a GitHub issue. `/friction` lists rough edges the agent has noted
about protoAgent itself.
