# Using it from Zed

Talk to Engineer from Zed's Agent Panel. It's the same agent, with the same chats.

It connects through `protoagent-acp`, a small program that `uvx` downloads for you. Add this to
Zed's `settings.json`:

```jsonc
{
  "agent_servers": {
    "Engineer": {
      "type": "custom",
      // Desktop app: strip the frozen server's certificate env so the shim's HTTPS works
      // (Zed launched by the agent can inherit a path that no longer exists).
      "command": "/usr/bin/env",
      "args": [
        "-u", "SSL_CERT_FILE", "-u", "SSL_CERT_DIR",
        "/ABSOLUTE/PATH/TO/uvx",
        "--from", "git+https://github.com/protoLabsAI/protoAgent@vX.Y.Z#subdirectory=integrations/zed-acp",
        "protoagent-acp",
        "--url", "http://127.0.0.1:<port>",
        "--token-file", "<box>/workspaces/.fleet-token"
      ]
    }
  }
}
```

- **`vX.Y.Z`**: pin to your installed protoAgent release (the shim ships in the same repo).
- **`/ABSOLUTE/PATH/TO/uvx`** (`which uvx`): Zed doesn't inherit your shell's PATH.
- **`<port>`**: the agent's port (Fleet shows it). **`<box>`**: the desktop app's data
  directory. On macOS that's `~/Library/Application Support/studio.protolabs.protoagent`;
  write it out in full, since `~` isn't expanded. On a server (not desktop), drop the
  `/usr/bin/env -u …` wrapper and pass `--token-file` or `PROTOAGENT_TOKEN` for the
  instance's bearer, if it has one.

Then pick **Engineer** in the Agent Panel's new-thread menu. What you get:

- **Follow the agent**: tool cards with file locations jump into your files; `show_code`
  and `open_in_editor` cards are followable.
- **Allow once / Allow for this session / Deny** on each `run_command` approval.
- **Send Now** on a queued message steers the running turn.
- **Thread history** lists every chat the agent has, console chats included, and reopening
  one continues the same session.
- **Continue in Zed**: press it in the console (or let the agent run `open_in_editor`), then
  start a thread in Zed within 2 minutes. The new thread *is* that console chat, with its
  history replayed. It never talks over a turn that's still running in the console.

Details and limits: [protoAgent's Zed integration](https://github.com/protoLabsAI/protoAgent/tree/main/integrations/zed-acp).
