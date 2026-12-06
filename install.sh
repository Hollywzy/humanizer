#!/usr/bin/env bash
# Install the humanizer skill for Claude Code.
#
#   ./install.sh            install the skill (Claude uses it when relevant)
#   ./install.sh --always   also add a rule so Claude humanizes all copy automatically
#   ./install.sh --uninstall
#
# Works from a cloned repo, or piped: curl -fsSL <raw url>/install.sh | bash -s -- --always
set -euo pipefail

REPO="${HUMANIZER_REPO:-Hollywzy/humanizer}"
CLAUDE_DIR="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
SKILL_DEST="$CLAUDE_DIR/skills/humanizer"
RULE_DEST="$CLAUDE_DIR/rules/humanizer.md"

mode="install"
always="no"
for arg in "$@"; do
  case "$arg" in
    --always) always="yes" ;;
    --uninstall) mode="uninstall" ;;
    -h|--help) sed -n '2,8p' "$0" 2>/dev/null || true; exit 0 ;;
    *) echo "Unknown option: $arg" >&2; exit 1 ;;
  esac
done

if [ "$mode" = "uninstall" ]; then
  rm -rf "$SKILL_DEST"
  rm -f "$RULE_DEST"
  echo "Removed humanizer from $CLAUDE_DIR"
  exit 0
fi

# Find the repo files: next to this script, or download them.
src=""
script_dir="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" 2>/dev/null && pwd || true)"
if [ -n "$script_dir" ] && [ -f "$script_dir/skills/humanizer/SKILL.md" ]; then
  src="$script_dir"
else
  tmp="$(mktemp -d)"
  trap 'rm -rf "$tmp"' EXIT
  echo "Downloading $REPO ..."
  curl -fsSL "https://github.com/$REPO/archive/refs/heads/main.tar.gz" | tar -xz -C "$tmp" --strip-components=1
  src="$tmp"
fi

if [ -e "$SKILL_DEST" ]; then
  # Keep backups outside skills/ so Claude Code doesn't load them as a second skill.
  backup="$CLAUDE_DIR/humanizer-backups/humanizer-$(date +%Y%m%d%H%M%S)"
  mkdir -p "$CLAUDE_DIR/humanizer-backups"
  mv "$SKILL_DEST" "$backup"
  echo "Existing humanizer moved to $backup"
fi
mkdir -p "$CLAUDE_DIR/skills"
cp -R "$src/skills/humanizer" "$SKILL_DEST"
echo "Installed skill to $SKILL_DEST"

if [ "$always" = "yes" ]; then
  mkdir -p "$CLAUDE_DIR/rules"
  cp "$src/rules/humanizer.md" "$RULE_DEST"
  echo "Installed always-on rule to $RULE_DEST"
fi

echo "Done. Start a new Claude Code session, then ask: \"humanize this\"."
