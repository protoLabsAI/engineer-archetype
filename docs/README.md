# Documentation

Start with the [README](../README.md) for the short version. This directory has the rest.

| Doc | What's in it |
|---|---|
| [install.md](install.md) | Requirements, install, first run |
| [usage.md](usage.md) | Everyday work: features, bugs, UI, undo |
| [whats-inside.md](whats-inside.md) | The plugins, and more on the terminal, GitHub and Atlas |
| [configuration.md](configuration.md) | Starting settings, commands that skip approval, GitHub writes, delegates |
| [zed.md](zed.md) | Using Engineer from Zed's Agent Panel |
| [why-it-explains.md](why-it-explains.md) | The research behind the behavior |
| [development.md](development.md) | Pins, the weekly bump, verification, releasing |

`scripts/check_docs.py` runs on every pull request. It fails when the plugin table or the settings
table no longer matches `protoagent.bundle.yaml`, or when a link points at nothing.
