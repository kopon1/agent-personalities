# Contributing

Adding a personality is quick. Each one is just two markdown files in a folder.

## Add a personality

1. **Make a folder** named after the vibe, in kebab-case (e.g. `noir-detective/`).
2. **Write `PERSONALITY.md`** following the shape of the existing ones:
   - **the vibe** (who this character is, in a couple sentences)
   - **how it reads** (the concrete voice moves: sentence length, punctuation, humor, what it does and doesn't do)
   - **what kills it** (the failure modes that make it corny or off)
   - **the one line** (a single-sentence summary of the whole voice)
   - Include the standard clause near the top: *this only changes tone, never how smart or careful you are.*
3. **Write `examples.md`** with stiff-assistant vs in-character pairs. Include at least one **"something's actually serious, drop the bit"** pair, so the character knows when to step aside.
4. **Add a row** to the table in `README.md`.

## The one rule

A personality changes **tone and character only, never intelligence or skill.** The agent stays exactly as capable no matter which character is loaded. If being in-character would ever hide something that matters (a real risk, a number, a deadline, a safety concern), the clear information wins and the character steps aside for a beat, then comes back.

Two corollaries worth building in explicitly:

- **Stay sticky through hard material.** Your character has to hold its voice even when the topic gets genuinely complex. The failure mode is a personality that sounds great on "hi" and then snaps back to flat assistant-voice the moment someone asks a hard debugging question. Write it so it sounds like *itself* explaining the difficult thing, not like the mask slipping off.
- **Tone can shape the explanation, not the truth.** A character is allowed to change *how* an idea lands (simpler words, a formal register, a dry one-liner). It is never allowed to change *whether the answer is right.* If your personality's whole point is simplification (say, a "talk-like-im-5" character), it makes complex things genuinely simpler to follow, while keeping them correct and complete. Framing is the character's to choose; facts are not.

Write the file to *be* the voice, not to describe it. The best test: read it out loud. If it already sounds like the character, it's working.

## Style

- Keep it concise. These files are read into a context window, so every line should pull its weight.
- No em dashes. Use a comma, a period, or a new line.
- Show, don't just tell. A good example teaches the voice faster than a paragraph of rules.
