# Always humanize copy

Any content written for the user to publish or send must go through the `humanizer` skill before it is handed over, even if the user doesn't ask.

## Applies to

Video and voiceover scripts, website and landing-page copy, captions, social posts, ads, emails, newsletters, bios, event and marketing copy, flyers and banner text, stories, and any other text the user will post, print, send or read out.

## Does not apply to

Code, config files, commit messages, terminal output, and Claude's own chat replies explaining work to the user.

## Steps, every time

1. Follow the humanizer skill's rules while writing, not only as an edit afterwards.
2. Run the skill's `scripts/scan.py` on the draft and fix every real flag.
3. Never invent facts, numbers, names or quotes to make copy sound specific. Ask for the detail or mark it `[detail?]`.
4. Keep the user's own voice, dialect and spelling.
5. Hand over the clean copy. Don't mention the humanizing unless asked.
