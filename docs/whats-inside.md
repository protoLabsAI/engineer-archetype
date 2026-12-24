# What's inside

| Plugin | From | What it adds |
|---|---|---|
| `engineer` | protoAgent | The skills: `repo-onboard` (set up and tour a repo), `workspace` (UI work in the Preview) and `debug-loop` (reproduce, fix, verify) |
| `craft` | protoAgent | Commands you type: `/code-review`, `/grill`, `/due-diligence` and more |
| `friction` | protoAgent | A list of rough edges the agent hits in protoAgent itself |
| `delegates` | protoAgent | Handing work to another coding agent, only when you say so |
| `agent_browser` | protoAgent | The live **Preview** of your app, and before-and-after pictures |
| `terminal` | [terminal-plugin](https://github.com/protoLabsAI/terminal-plugin) | A real terminal beside the chat, for you |
| `github` | [github-plugin](https://github.com/protoLabsAI/github-plugin) | Issues, pull requests, diffs and CI; read-only to start |
| `atlas` | [atlas-plugin](https://github.com/protoLabsAI/atlas-plugin) | A clickable architecture map of the repo |

The [design system plugin](https://github.com/protoLabsAI/design-system-plugin) isn't included. Add
it if your project uses protoLabs' design system or you've pointed it at your own: picks in the
Preview then come with the nearest design tokens.

## The Code pane

Open **Code** to browse, search and edit files beside the chat, and to see your uncommitted changes
in **Diff**. Engineer opens lines there when it wants to show you something, and leaves a link in
the chat to come back to. Click a file path in chat to open it; ⌘-click opens it in your own editor.

You and Engineer can work on the same files. If one changes while you have unsaved edits in it, you can
compare the two and choose.

## The terminal

It's your shell, on the agent's machine: run the app, poke at things, commit. It has tabs, split
panes and the usual shortcuts.

Engineer can **read** your terminals, so "what's this error?" works on what you're looking at. It
can't type in them. Its own commands go through a separate path that asks for your approval.
To change that, set **Agent access** in **Settings → Plugins → Terminal**:

| Setting | The agent can |
|---|---|
| `read` (this bundle's choice) | Read your terminals |
| `run` (the plugin's own default) | Also run commands in a visible **Agent** tab, **without the approval prompt** |
| `off` | Not see them at all |

## GitHub

Engineer reads issues, pull requests, diffs, CI results and files, which is how it catches up on a
repo's history or works out a failed build. You also get a **GitHub** view, a **New issue** form,
and `/issue`.

It needs the `gh` CLI signed in on the agent's machine, or a token in **Settings → GitHub**.
Without either, the view shows how to set it up, and everything else works as normal. Posting is off until
you [turn it on](configuration.md#github-writes).

## Atlas: architecture maps

Atlas draws the repo as a diagram you click into, from the whole system down to single components,
with links to the code. The map is a few text files in the repo's `architecture/` folder, reviewed
and committed like any other code.

- **The repo has a map:** onboarding checks it, opens it, and points out anything it's missing.
- **It doesn't:** you get a simpler diagram in chat, and an offer to write the map. It only does that if you say yes, and leaves the files for you to commit.
- **Tours:** the guided tour is saved with the map, so the next person can replay it.

It needs Node.js 20 or later. If that's missing, Atlas shows an **Install Node runtime** button.
