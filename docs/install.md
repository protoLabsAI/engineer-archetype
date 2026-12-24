# Requirements and install

## Requirements

- **protoAgent 0.274.0 or later.** protoAgent can't enforce this for a bundle, so check your version first. An older one installs, but without the workspace this bundle is built around.
- **A model connection.** The bundle doesn't pick a model. Engineer uses the one your protoAgent already has, and a strong coding model is worth it here.
- **`git`**, to clone repos.

Optional, and only for the part that uses them:

| For | You need |
|---|---|
| Preview | A project that runs with Vite or Next.js, or a folder with an `index.html`. The browser it uses is offered as a one-click install |
| GitHub | The `gh` CLI, signed in with `gh auth login`, or a token in **Settings → GitHub** |
| Architecture maps | Node.js 20 or later. If it's missing, Atlas offers a one-click install |
| Terminal on Windows | The `pywinpty` package, which the install dialog offers |

## Install

**In the app (recommended).** Open **Fleet → New agent**, or the setup wizard, and pick **Engineer**.

**From the command line:**

```bash
python -m server plugin install https://github.com/protoLabsAI/engineer-archetype
```

The command line downloads the plugins but doesn't turn them on. It prints the list to add to
`plugins.enabled` and the recommended settings; restart afterwards.

## First run

You're asked two things, and both are optional:

- **Start in a local repo.** A folder on the agent's machine. Engineer can work in it straight away, and the terminal opens there.
- **Allow GitHub writes.** Off means it can read issues, pull requests and CI, but not post. You can [change this later](configuration.md#github-writes).

If you left the folder blank, onboard a repo from chat:

> onboard github.com/owner/repo and give me the repo card

It clones into `~/code`, checks that the project builds, writes a short summary of the repo, and
offers a tour.

## Check that it works

1. Open **Code** and choose your project. You should see its files.
2. Open the **Preview** tab and press **Start dev server**, or **Serve this folder** for plain HTML.
3. Turn on **Pick**, click something, and ask what it is.

If Preview says it needs the Browser plugin, turn on **Agent Browser** in **Settings → Plugins → Installed**.

## Updating an older Engineer

Update the bundle in **Settings → Plugins → Installed**. Your persona doesn't change by itself:
open **Personality**, choose **Preview Engineer preset**, carry over anything you customized, and
save. Then start a new chat.
