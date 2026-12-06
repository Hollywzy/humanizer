# Humanizer

A skill that makes Claude, and other AI agents, write like a person.

It's built on two sources. The first is Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), the guide its editors rely on to catch AI-generated articles. The second is [StoryScope](https://arxiv.org/abs/2604.03136), a 2026 study from the University of Maryland and Google DeepMind that compared about 10,000 human stories with 50,000 AI versions of the same premises.

Ask Claude for a caption, an email or a landing page and you can usually tell a model wrote it. It says something "stands as a testament" to something else, a tool is "not just a tool, it's a revolution", everything comes in threes and the ending wraps up with a neat lesson. Humanizer teaches Claude to stop doing that, and ships a small checker that flags what slipped through.

## What it fixes

- The vocabulary: delve, tapestry, pivotal, vibrant, meticulous, leverage, and the rest of the list.
- Puffed-up importance: "plays a crucial role in", "marks a turning point", "…, highlighting the need for".
- Sentence habits: "it's not X, it's Y", groups of three, "serves as" instead of "is", "experts say".
- Chatbot leftovers: "Certainly!", "I hope this helps", "In conclusion", placeholder brackets.
- Formatting: em dashes everywhere, bold in every sentence, Title Case headings, emoji bullets.
- Stories: stated morals, tidy endings, timelines that never jump, feelings shown only through a tight chest.

It also tells Claude never to invent facts to sound specific. When copy needs a real number or name, Claude asks or leaves `[detail?]`.

## Install

You need [Claude Code](https://claude.com/claude-code). Pick one option.

**As a plugin** (gets updates):

```
/plugin marketplace add Hollywzy/humanizer
/plugin install humanizer@hollywzy
```

**With the install script** (macOS and Linux):

```bash
curl -fsSL https://raw.githubusercontent.com/Hollywzy/humanizer/main/install.sh | bash
```

**With the skills CLI:**

```bash
npx skills add Hollywzy/humanizer -a claude-code -g
```

**By hand:** copy `skills/humanizer` into `~/.claude/skills/`.

Then start a new Claude Code session.

### Other AI tools

The skill is a plain `SKILL.md` in the open Agent Skills format, so it isn't tied to Claude Code.

- **Codex, Cursor, Gemini CLI, OpenCode, GitHub Copilot and other coding agents:** `npx skills add Hollywzy/humanizer -a <agent>`. Run `npx skills --help` for the agent names.
- **Claude.ai:** zip the `skills/humanizer` folder and upload it in Claude.ai's Skills settings.
- **ChatGPT, Gemini or any chat app without skills:** paste the body of `SKILL.md` (everything after the `---` header) into custom instructions, a custom GPT or a Gem. The checker won't run there, but the rules still apply.
- **Always on in other agents:** paste `rules/humanizer.md` into that tool's instruction file, such as `AGENTS.md` (Codex, OpenCode), `GEMINI.md` or `.cursor/rules/`.

The checker is plain Python 3 with no packages, so it runs on macOS, Linux and Windows.

## Use it

Say "humanize this" and paste your text, or ask for copy as usual: "write a caption for…", "rewrite this landing page". To check a draft yourself:

```bash
python3 ~/.claude/skills/humanizer/scripts/scan.py draft.txt
```

## Make it automatic

By default Claude uses the skill when your request sounds like it needs it. To have every caption, script, email and page humanized without asking, add the always-on rule:

```bash
curl -fsSL https://raw.githubusercontent.com/Hollywzy/humanizer/main/install.sh | bash -s -- --always
```

or copy `rules/humanizer.md` into `~/.claude/rules/`. Plugins can't add rules, so this step is separate even if you installed the plugin.

## Uninstall

```bash
curl -fsSL https://raw.githubusercontent.com/Hollywzy/humanizer/main/install.sh | bash -s -- --uninstall
```

For the plugin, run `/plugin uninstall humanizer`.

## Where the rules come from

- Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), the guide editors use to spot AI-generated articles.
- Russell, Rajendhran, Pham, Iyyer and Wieting, [StoryScope: Investigating idiosyncrasies in AI fiction](https://arxiv.org/abs/2604.03136) (University of Maryland and Google DeepMind). They compared about 10,000 human stories with AI versions written to the same premises, and found the differences go deeper than word choice.

The rules are paraphrased from these sources, not copied.

## A fair warning

This makes writing read better. It doesn't guarantee anything gets past an AI detector, and those detectors get it wrong in both directions anyway. Real details that only you know do more than any rule here.

## License

MIT
