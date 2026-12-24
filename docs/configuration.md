# Configuration

Installing Engineer in the app applies these settings. From the command line they're printed for you
to add. They're starting points: change any of them, any time.

| Setting | Starts as | What it means | Change it in |
|---|---|---|---|
| `filesystem.enabled` | on | The agent can use files in your projects | Settings → Tools → Filesystem |
| `filesystem.allow_run` | on | It can run commands | same |
| `filesystem.run_requires_approval` | on | Each command asks first, except those below | same |
| `filesystem.run_auto_approve` | read-only git | Commands that don't ask: `git status`, `diff`, `log`, `show` and `branch --show-current` | same |
| `filesystem.code_pane` | on | The **Code** pane, Preview and undo | same |
| `filesystem.editor_command` | `zed` | Your own editor. Use `code -g` for VS Code, `cursor -g` for Cursor, or leave it empty for none | same |
| `onboarding.enabled` | on | It can set up new repos from chat | Settings → Capabilities → Project onboarding |
| `onboarding.root` | `~/code` | Where cloned repos go | same |
| `onboarding.allow` | any GitHub repo | Which repos it may clone. Narrow it to `github.com/your-org/*` if you like | same |
| `onboarding.write_default` | on | New projects can be edited, not just read | same |
| `terminal.agent_access` | `read` | It can read your terminals but not type in them ([more](whats-inside.md#the-terminal)) | Settings → Plugins → Terminal |
| `github.write` | off | It can read GitHub but not post | Settings → GitHub |
| `friction.issue_repo` | empty | Where notes about protoAgent itself get filed. Never your project | Settings → Plugins → Friction |
| `friction.escape_hatch_exempt` | `run_command` | Running a command doesn't count as a rough edge | YAML |
| `atlas.model_dir` | `architecture` | The folder that holds a repo's architecture map | Settings → Plugins → Atlas |

There is no model setting here: Engineer uses the connection your protoAgent already has.

## Commands that skip approval

Tests and builds run the repo's own code, so they ask too. Once you trust a repo, add the ones you
use all the time:

```yaml
filesystem:
  run_auto_approve:
    - git status
    - git diff
    - git log
    - git show
    - git branch --show-current
    - npm test
    - npx tsc --noEmit
    - uv run pytest
```

Each entry matches the start of a command, word by word, so `npm test` also covers
`npm test -- --watch`. Entries that are too broad, such as `npm` alone, or that contain shell
characters are ignored with a warning. If your repo uses `mise`, include the prefix:
`mise exec -- npm test`.

To skip approvals for everything in one chat tab, type `/bypass`; it stays on until you type it
again. In Zed, choose **Allow for this session** on the first prompt.
Permanently deleting a file always asks.

## GitHub writes

Turn on **Settings → GitHub → Allow write tools**, or:

```yaml
github:
  write: true
```

Engineer can then open, comment on, label and merge issues and pull requests, but still only when you ask.
Merging asks you to confirm.

## A coding delegate

Engineer writes code itself, so you don't need one. If you want it to hand a well-defined job to
another coding agent, add it in **Settings → Delegates**, for example Claude Code through
`claude-agent-acp`.

- Use the full path to the program. The agent may not see your shell's `PATH`.
- Set its working folder to where your projects are.
- Engineer only uses it when you tell it to.
