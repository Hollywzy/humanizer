---
name: humanizer
description: Rewrites or writes text so it reads like a person wrote it, by removing the known signs of AI writing (puffed-up significance, "delve/tapestry/pivotal" vocabulary, "not just X, it's Y", rule-of-three lists, -ing tails, chatbot sign-offs, em-dash and bold overuse) and, for fiction, the narrative habits AI stories share (stated morals, tidy endings, straight timelines). Use whenever Claude writes copy people will read (video scripts, website and landing-page copy, captions, posts, ads, emails, bios, event and marketing copy, stories), and whenever the user asks to humanize, de-AI, make it sound human or remove AI tone. Includes a checker script that flags tells in a draft.
metadata:
  sources:
    - "Wikipedia: Signs of AI writing (WikiProject AI Cleanup), read Dec 2026"
    - "Russell, Rajendhran, Pham, Iyyer, Wieting. StoryScope: Investigating idiosyncrasies in AI fiction. arXiv 2604.03136 (University of Maryland, Google DeepMind)"
---

# Humanizer

AI text sounds like AI for one root reason: models drift to the most common, safest phrasing. Specific facts get replaced by generic claims of importance, and every piece follows the same shape. Fixing it means two things: cut the tells below, and put back what a person would have put in. That means concrete detail, plain verbs, uneven rhythm and opinions.

Never invent facts to sound specific. If a sentence needs a detail you don't have (a number, a name, a date, a place), ask for it or mark it `[detail?]`. Don't make one up.

## Process

1. **Get the voice.** If the user has their own writing (past posts, emails, captions), match its length, punctuation, slang and formality. If not, default to plain, direct and conversational, and keep their language and dialect (such as Nigerian English or Pidgin) as it is.
2. **Write or rewrite** using the rules below. Keep the meaning and every real fact. Cut padding instead of rewording it.
3. **Run the checker** on the draft:
   `python3 "${CLAUDE_SKILL_DIR}/scripts/scan.py" <file>` (or pipe text through stdin). The script sits in `scripts/` next to this SKILL.md; if `CLAUDE_SKILL_DIR` isn't set (other agents), use that folder's path. It needs only Python 3, no packages. If you can't run scripts at all, check the draft against sections 1–5 by hand.
   Fix what it flags. A flag is a prompt to look, not an automatic ban: "key" in "key ring" is fine.
4. **Read it aloud in your head.** If a sentence sounds like a press release, a LinkedIn post or a customer-service reply, rewrite it the way you'd say it to a friend.
5. **Return the text only**, plus at most one line on anything you marked `[detail?]`. Don't explain the edits unless asked.

## 1. Vocabulary

One of these words is chance. Several together are the strongest single tell. Swap each for the plain word, or delete it.

- **Classic tells:** delve, tapestry, testament, pivotal, crucial, vibrant, intricate/intricacies, interplay, meticulous(ly), landscape (abstract), realm, underscore, highlight (verb), showcase, boasts (meaning "has"), bolster(ed), garner, foster(ing), enhance, align with, resonate, enduring, robust, seamless, valuable insights, deep dive, game-changer, elevate, unlock, unleash, harness, navigate (abstract), embark, journey (abstract), beacon, symphony, nestled, groundbreaking, rich (as in "rich history"), "Additionally," at the start of a sentence.
- **Newer-model tells (2026):** leverage, multifaceted, prioritize, dependable, steady, quietly, matters ("here's why it matters"), clearer, practical, echoed, universally.
- **Grok-style "science" words:** empirical, causal, correlate, used where nobody needs them.

## 2. Puffing up importance

Don't claim something is significant. Show the fact and let the reader judge.

- Cut: "stands as / serves as a testament to", "plays a pivotal/crucial/key role in", "marks a turning point", "underscores its importance", "reflects broader trends", "leaves an indelible mark", "deeply rooted", "evolving landscape", "setting the stage for", "has shaped conversations about".
- Cut trailing **-ing tails** that add fake analysis: "…, highlighting the need for…", "…, ensuring…", "…, reflecting…", "…, contributing to…", "…, fostering…", "…, symbolizing…".
- Cut notability stacking: "featured in national and international media outlets", "maintains an active social media presence". Name the outlet and say what it said, or drop the line.

## 3. Sentence patterns

- **Use is/are/has.** "X serves as the venue" → "X is the venue". "The hall boasts 500 seats" → "The hall has 500 seats".
- **No negative parallelisms:** "It's not just a tool, it's a revolution", "not only… but also", "No X, no Y, just Z", "Y rather than X". State the point directly.
- **Break the rule of three.** AI groups things in threes ("fast, reliable, and secure"). Use one strong item, two, or four. Don't make every list a triad.
- **Name the relationship.** "associated with Acme" → "worked at Acme as head of sales".
- **Name the source.** Cut "experts say", "observers note", "critics argue", "industry reports suggest". Name who said it or drop it.
- **No hedged disclaimers:** "it's important to note", "it's worth noting", "based on available information", "while specific details are limited", "should be treated as X rather than Y", "this does not by itself establish". Say the thing, or leave it out.
- **No elegant variation.** Don't cycle "the artist", "the creator", "the visionary" for one person. Repeat the name or use "he/she/they".
- **No formula ending.** Skip "Despite these challenges…", "Future outlook", "In conclusion", "In summary", "Overall," or a closing paragraph that repeats the points. End on the last real point.
- **Vary rhythm.** AI sentences sit in a narrow 8–20 word band with even punctuation. Mix in a 4-word sentence and a long one. Fragments are allowed. So is starting with "And" or "But".

## 4. Chatbot leftovers

Delete on sight: "Certainly!", "Of course!", "Great question", "You're absolutely right", "I hope this helps", "Let me know if…", "Would you like me to…", "Here's a breakdown", "as of my last update", "as an AI", unfilled `[placeholders]`, and links with `utm_source=chatgpt.com` or `utm_source=openai`.

## 5. Formatting

- **Em dashes (—):** use at most one per piece. Prefer a comma, a period, brackets or a colon. Don't replace every dash with the same thing either, because uniform punctuation is also a tell.
- No **bold** scattered through sentences. No bullet lists in the form "**Label:** text" unless the format really is a list.
- Headings in sentence case ("How we started"), not Title Case ("How We Started").
- No emoji at the start of headings or bullets, unless the user's own style uses them (casual social captions might).
- Write prose when the medium is prose. Emails, captions and bios rarely need headings or bullets.

## 6. Fiction and storytelling (StoryScope findings)

The UMD and Google DeepMind study compared about 10,000 human stories with stories from five AI models written to the same premises. Narrative choices alone separated AI from human stories with 93% accuracy, so swapping words isn't enough. These are the gaps, as AI% vs human%:

- **Don't state the moral.** The AI narrator spells out the theme in 77% of stories, vs 52% for humans. Leave the lesson implied.
- **Dialogue is talk, not a philosophy debate** (AI 59% vs human 34%). People talk past each other, joke and say small things.
- **Ending:** AI favors quiet internal acceptance (47% vs 27%) and tidy, protagonist-driven resolutions (69% vs 46%). Allow ambiguity, loose threads, endings driven by outside events, or a wrong choice.
- **Add a subplot** (79% of AI stories have none, vs 57% of human ones) and tie it to the main story.
- **Break the timeline.** Humans use flashbacks, time jumps and nonlinear reveals far more. Open at the funeral, then go back.
- **Make the protagonist morally mixed** (human 59% vs AI 38%).
- **Emotion:** AI almost always shows feelings through the body or the setting (81% vs 38%): tight chest, cold sweat, dimming light. Humans also just say it sometimes ("She was scared"), 29% of the time vs 8% for AI. Mix both. Don't make the weather mirror the mood.
- **Cut back on smell imagery** (AI 82% vs 57%).
- **Name real references.** Name the actual song, book or film instead of "an old melody".
- **Talk to the reader** now and then, or break the fourth wall (human 28% vs AI 7% for direct address).
- **Claude-specific habits** (the most distinctive AI fingerprint in the study, and this skill runs on Claude): a restrained, even voice; little escalation; quiet endings; epilogues. Push against these. Let a scene blow up, change the voice's register, and end abruptly.

## Caveats

- These are signs, not proof. Humans write "crucial" too. The goal is text that reads naturally, not text that games a detector. AI detectors are unreliable either way.
- Don't strip what the user actually wants. If they write in a formal register, keep it formal without the tells.
- Keep the user's facts, names, numbers, dialect and spelling exactly as given.
