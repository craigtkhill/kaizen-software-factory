# Claude Code Plugin Setup

Kaizen Software Factory installs only as a Claude Code plugin.

## Installation

Run these commands in Claude Code:

```
/plugin marketplace add https://github.com/craigtkhill/kaizen-software-factory
/plugin install kaizen-software-factory@kaizen-software-factory
```

## Auto Update

Every push to `main` bumps the plugin version. Turn on auto update so Claude Code pulls the new version at startup.

In `~/.claude/settings.json`, set `autoUpdate` on the marketplace:

```json
{
  "extraKnownMarketplaces": {
    "kaizen-software-factory": {
      "source": {
        "source": "github",
        "repo": "craigtkhill/kaizen-software-factory"
      },
      "autoUpdate": true
    }
  }
}
```

Or run `/plugin`, open **Marketplaces**, select `kaizen-software-factory`, and enable auto update.

To update a project to follow the new skills, ask your agent to use the `update-factory` skill.
