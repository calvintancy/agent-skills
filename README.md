# Agent Skills

107 portable skills for coding agents. Start with [Poteto Prompt](skills/poteto-prompt/SKILL.md), pick one of the six swarms, [browse the full catalog](CATALOG.md), or search [catalog.json](catalog.json) by name and description.

The swarm collection draws on [Lauren Tan (@poteto)](https://github.com/poteto) and her work on [pstack](https://github.com/cursor/plugins/tree/main/pstack). Game Swarm adapts her [game development post](https://x.com/poteto/status/2131783153215766591). See [credits and upstream sources](UPSTREAM.md).

## Give an agent this prompt

> Use https://github.com/calvintancy/agent-skills as a skill library. Read catalog.json, choose the skills relevant to my task and open each matching `SKILL.md` at the listed path. Resolve scripts and references relative to that skill folder. Follow the current project rules and permissions. Tell me when a tool or check is unavailable.

Agents with Git access can clone this repository. Agents with only a web reader can start with the [raw catalog](https://raw.githubusercontent.com/calvintancy/agent-skills/main/catalog.json) and resolve each path against the same base URL. For an offline copy, [download the source ZIP](https://github.com/calvintancy/agent-skills/archive/refs/heads/main.zip).

## One command for eight skills

[Poteto Prompt](skills/poteto-prompt/SKILL.md) takes a goal and runs the relevant swarms, [Code 100x](skills/code-100x/SKILL.md) and [Do the Hard Thing](skills/do-the-hard-thing/SKILL.md) together. It works independently of pstack. Use `$poteto-prompt` in Codex, `/poteto-prompt` in Claude Code or `/calvin-skills:poteto-prompt` with the Claude plugin.

```text
$poteto-prompt Fix duplicate orders on reconnect and test whether a broken retry guard would slip through.
$poteto-prompt all audit Check our game for balance issues and frame drops. Leave the project untouched.
$poteto-prompt plan codex100 speed Find out how much faster we can make the importer.
```

Use `all` to consider every applicable skill, `audit` for read-only work or `plan` to see the proposed steps before execution. A bare command continues the current task.

## Choose a swarm

| Skill | Example request |
| --- | --- |
| [App Swarm](skills/app-swarm/SKILL.md) | Test whether an interrupted checkout loses the cart or creates two orders. |
| [Design Swarm](skills/design-swarm/SKILL.md) | Build three ways to browse the same reading list and let me switch between them. |
| [Game Swarm](skills/game-swarm/SKILL.md) | Replay the same seeds across difficulty settings and compare where players get stuck. |
| [Mutation Swarm](skills/mutation-swarm/SKILL.md) | Check whether the tests catch an off-by-one change in the expiry rule. |
| [Research Swarm](skills/research-swarm/SKILL.md) | Reproduce one table cell and explain which sample choices move the estimate. |
| [Review Swarm](skills/review-swarm/SKILL.md) | Review the onboarding flow for a first-time user. Keep the project untouched. |

## Choosing a model for Codex workers

When the active profile permits Codex delegation, these skills use `gpt-6.3-astra`. Choose the effort for each task before dispatch.

| Effort | Examples |
| --- | --- |
| `xhigh` | Implement a variant, run a benchmark, gather sources or replay a test case |
| `max` | Investigate a difficult failure, judge research evidence, decide on architecture or give a final release recommendation |

A single swarm can use both levels. For example, replay an interrupted save at `xhigh` and assess a reproducible data loss bug at `max`. For controlled comparisons, keep each role's settings fixed across variants.

Pass the model and effort explicitly. Keep both on retries. Keep existing Claude assignments. Where a profile replaces Grok roles with Codex, use the same effort rules and leave Grok disabled. Respect provider restrictions and report unavailable roles. Two independent runs on one provider do not count as a cross-provider review.

These instructions guide dispatch. Installing the skills leaves your account, plugin settings and current chat unchanged. See [Codex subagents](https://developers.openai.com/codex/subagents) for model and effort controls.

## Claude Code on the web

1. Sign in to your work account and open [Plugins](https://claude.ai/customize/plugins).
2. Select **Add → Add marketplace** and enter `calvintancy/agent-skills`.
3. Install **calvin-skills** from **calvintancy** and start a new cloud session. Try `/calvin-skills:review-swarm` or ask Claude to use Review Swarm.

If your organization allows file uploads, you can also [download the plugin ZIP](https://github.com/calvintancy/agent-skills/releases/latest/download/calvin-skills.zip) and choose **Add → Upload plugin**. This is a snapshot. A marketplace can track published updates. Neither method needs a change to your work repository.

Organization settings can restrict installation. For project-specific use, an authorized maintainer can copy selected folders into the project’s `.claude/skills/` and commit them. See [Claude Code cloud configuration](https://code.claude.com/docs/en/cloud-environments), [plugin installation](https://code.claude.com/docs/en/plugins/install) and [account plugin options](https://claude.com/docs/plugins/overview).

For local Claude Code, use the plugin command in a session that supports marketplace installation.

```text
/plugin install calvin-skills --marketplace calvintancy/agent-skills
```

## Codex, Claude Code and other agents

Every directory under [skills/](skills/) contains an [Agent Skills](https://agentskills.io/) entry point and its supporting files. Any agent that can read Markdown can use the instructions. Automatic discovery, command names, access to helpers and delegation depend on the client.

```sh
git clone https://github.com/calvintancy/agent-skills.git
cd agent-skills
```

Choose one destination your client reads. The installer uses Python 3 and the local checkout. It copies whole folders, skips existing paths including symlinks, and makes no network calls.

```sh
# Install Poteto Prompt and the eight skills it uses. Existing copies stay in place.
python3 install.py --dest "$HOME/.agents/skills" --only poteto-prompt
python3 install.py --dest "$HOME/.claude/skills" --only poteto-prompt

# Preview all skills for agents that use the shared skills folder
python3 install.py --dest "$HOME/.agents/skills" --all --dry-run

# Install the collection in the shared folder
python3 install.py --dest "$HOME/.agents/skills" --all

# Or install just the six swarms for local Claude Code
python3 install.py --dest "$HOME/.claude/skills" --swarm

# Or select individual skills for a project
python3 install.py --dest /path/to/project/.claude/skills --only review-swarm research-swarm
```

Replace the destination with your client’s skills directory as needed. Reload the client. In Codex, try `$review-swarm`. A standalone Claude Code skill uses `/review-swarm`. Plugin commands include the `calvin-skills:` prefix.

For updates, run `git pull --ff-only` in the checkout. If the histories diverge, clone into a new directory and keep any customizations separate. The installer leaves existing copies alone, so compare changes before replacing a customized skill. Agents reading directly from the checkout see the updated files.

## Scope and requirements

- Each skill explains a reusable method. Adapt illustrative examples, parameters and checks to the task at hand.
- [Upstream sources](UPSTREAM.md) and [upstream.json](upstream.json) point to third-party skills and plugins. Use their official distribution channels. Built-in account tools, subscriptions and permissions stay with the host.
- Some helpers require Python packages, macOS, Swift, a browser, licensed data or other local tools. On Linux, use equivalent host supervision for heavy swarm jobs. Where unavailable, keep to bounded checks and report what could not run.
- Review scripts and follow the active project’s safety and privacy rules. Installing these skills grants no permissions to publish work, send data to a provider, change settings or modify accounts.
