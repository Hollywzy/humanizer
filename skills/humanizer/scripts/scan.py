#!/usr/bin/env python3
"""Flag common signs of AI writing in a text file or stdin.

Usage: python3 scan.py [FILE]   (reads stdin when FILE is omitted)
Prints each hit with its line number, then a short summary. Always exits 0:
flags are prompts to look, not hard failures.
"""
import re
import statistics
import sys

WORDS = (
    "delve|delves|delving|tapestry|testament|pivotal|crucial|vibrant|intricate|intricacies|"
    "interplay|meticulous|meticulously|realm|underscore|underscores|underscoring|showcase|"
    "showcases|showcasing|boasts|bolster|bolstered|garner|garnered|foster|fosters|fostering|"
    "enhance|enhances|enhancing|resonate|resonates|enduring|robust|seamless|seamlessly|"
    "game-changer|elevate|elevates|unlock|unleash|harness|embark|beacon|symphony|nestled|"
    "groundbreaking|leverage|leveraging|multifaceted|prioritize|dependable|quietly|"
    "universally|empirical|landscape|journey|navigate|navigating"
)

PATTERNS = {
    "AI vocabulary": rf"\b({WORDS})\b",
    "puffed-up importance": r"\b(stands? as|serves? as) (a |an )?(testament|reminder|symbol|beacon)|"
    r"\bplays? an? (pivotal|crucial|key|vital|significant) role|\bmarks? a (turning point|shift)|"
    r"\bindelible mark|\bdeeply rooted|\bevolving landscape|\bsetting the stage|"
    r"\breflects? (the )?broader|\bshaped (the )?(conversations?|discussions?|debate)",
    "-ing analysis tail": r",\s+(highlighting|underscoring|emphasizing|ensuring|reflecting|"
    r"symbolizing|contributing to|fostering|cultivating|showcasing)\b",
    "copula dodge (use is/has)": r"\b(serves|stands|functions|operates) as (a|an|the)\b",
    "negative parallelism": r"\bnot (just|only|merely)\b[^.!?]{0,80}\b(but|it'?s|it is)\b|"
    r"\bit'?s not\b[^.!?]{0,60}[,;]\s*it'?s\b|\brather than\b",
    "vague attribution": r"\b(experts|observers|critics|analysts|industry reports?|many people)"
    r" (say|argue|note|suggest|believe|have noted)",
    "hedge / disclaimer": r"\bit'?s (important|worth) (to note|noting)|\bbased on (the )?available"
    r" information|\bwhile specific details are|\bnot widely (documented|available)|"
    r"\bdoes not by itself establish|\bshould be (treated|presented|viewed) as\b",
    "formula ending": r"\b(in conclusion|in summary|to sum up|overall,|despite (these|its|the)"
    r" challenges|future outlook|moving forward)\b",
    "chatbot leftover": r"\b(certainly!|of course!|great question|you'?re absolutely right|"
    r"(i|we) hope this helps|let me know if|would you like me to|here'?s a (breakdown|quick)|"
    r"as of my last|as an ai)\b|utm_source=(chatgpt|openai|copilot)",
    "sentence-initial Additionally": r"(^|[.!?]\s+)Additionally,",
    "placeholder": r"\[(insert|your|add|describe|name|date|year)[^\]]*\]",
}

FLAGS = re.IGNORECASE | re.MULTILINE


def find_hits(lines):
    hits = []
    for name, pattern in PATTERNS.items():
        regex = re.compile(pattern, FLAGS if name != "sentence-initial Additionally" else re.MULTILINE)
        for number, line in enumerate(lines, 1):
            for match in regex.finditer(line):
                hits.append((number, name, match.group(0).strip()))
    return sorted(hits)


def formatting_notes(text):
    notes = []
    dashes = text.count("—")
    if dashes > 1:
        notes.append(f"{dashes} em dashes: keep at most one")
    bold = len(re.findall(r"\*\*[^*]+\*\*", text))
    if bold > 2:
        notes.append(f"{bold} bold phrases: cut most of them")
    title_case = re.findall(r"^#+\s+((?:[A-Z][a-z]+\s+){2,}[A-Z][a-z]+)\s*$", text, re.MULTILINE)
    if title_case:
        notes.append(f"Title Case headings ({len(title_case)}): use sentence case")
    if re.search(r"^\s*[-*]\s*[\U0001F300-\U0001FAFF☀-➿]", text, re.MULTILINE):
        notes.append("emoji at the start of list items")
    return notes


def rhythm_note(text):
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text) if len(s.split()) > 2]
    if len(sentences) < 6:
        return None
    lengths = [len(s.split()) for s in sentences]
    spread = statistics.pstdev(lengths)
    in_band = sum(8 <= n <= 20 for n in lengths) / len(lengths)
    if spread < 5 or in_band > 0.8:
        return (f"sentence rhythm is uniform (avg {statistics.mean(lengths):.0f} words, "
                f"spread {spread:.1f}, {in_band:.0%} in 8-20 words): mix short and long")
    return None


def main():
    if len(sys.argv) > 1:
        try:
            with open(sys.argv[1], encoding="utf-8") as handle:
                text = handle.read()
        except OSError as error:
            print(f"Could not read {sys.argv[1]}: {error}")
            return
    else:
        text = sys.stdin.read()

    hits = find_hits(text.splitlines())
    for number, name, snippet in hits:
        print(f"line {number}: [{name}] {snippet}")

    notes = formatting_notes(text)
    rhythm = rhythm_note(text)
    if rhythm:
        notes.append(rhythm)
    for note in notes:
        print(f"note: {note}")

    total = len(hits) + len(notes)
    print(f"\n{total} flag(s)." if total else "No flags found.")


if __name__ == "__main__":
    main()
