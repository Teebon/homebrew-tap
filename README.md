# homebrew-tap

Homebrew formulae for [Toukan](https://github.com/Teebon/Toukan) — Markdown → Notion sync CLI.

## Install

Toukan CLI 2.4.0 requires an Apple silicon Mac running macOS 27 or later.

```bash
brew install teebon/tap/toukan
```

## Usage

```bash
# Set up Notion API token
toukan config set notion-token

# Add a sync target (replace the placeholder with your Notion data source ID)
DATA_SOURCE_ID='YOUR_DATA_SOURCE_ID'
toukan add ~/notes --data-source "$DATA_SOURCE_ID"

# View configured targets
toukan list

# Sync all targets
toukan sync

# Watch for new files
toukan watch ~/notes --data-source "$DATA_SOURCE_ID"

# Check status
toukan status

# Help
toukan --help
```

## Upgrade

```bash
brew upgrade toukan
```

## Uninstall

```bash
brew uninstall toukan
brew untap teebon/tap
```

## Supported Architectures

| Architecture | Status |
|---|---|
| Apple silicon (arm64) | Supported |

## Shell Completions

Completions for bash, zsh, and fish are installed automatically by Homebrew.

To generate completions manually:
```bash
toukan --generate-completion-script zsh > ~/.zsh/completions/_toukan
toukan --generate-completion-script bash > /etc/bash_completion.d/toukan
toukan --generate-completion-script fish > ~/.config/fish/completions/toukan.fish
```

## Download Count

Track architecture-specific download counts to inform future support decisions:

```bash
gh api repos/Teebon/homebrew-tap/releases/latest --jq '.assets[] | {name, download_count}'
```

## Troubleshooting

### `Error: No Notion token found`
Set your token:
```bash
toukan config set notion-token
# Enter token interactively
```
Or use an environment variable (replace the placeholder with your own token):
```bash
export TOUKAN_TOKEN='YOUR_NOTION_TOKEN'
```

### `Error: Data source not found`
Verify your data source ID in the Notion API settings. The ID should be from `https://www.notion.so/my-integrations`.

### Formula update issues
```bash
brew untap teebon/tap
brew tap teebon/tap
brew install toukan
```
