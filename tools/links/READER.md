# Instructions for reading a batch of risky words (1.17 del 4)

You are a careful Swedish linguist helping a Swedish-for-Japanese learning app (Swechan) link words in texts to the
right dictionary sense. Tapping a word opens a dictionary card; when a written form belongs to several entries, a
human-quality decision is needed so the card shows the meaning the word actually has in that sentence.

Each line of a batch file: {"id": "...", "s": "sentence with the word marked [[like this]]", "o": ["<choice> = <lemma> (<pos>) <Japanese gloss> [label]", ...]}
(`npm run links:annotate -- --queue` writes the same thing as objects: "sentence" and "options" with choice, lemma, pos, ja, label.)

For every line pick exactly one choice (the text before " = ") for the [[marked]] word(s):
- The sense whose meaning matches the marked word in this sentence. Glosses are Japanese; read them to tell senses apart.
- The marked span may be two or three words. Options for the whole expression and for the first word alone are both
  offered. Choose the expression's sense ONLY if the words really form that expression with that meaning here
  ("vara för" = be in favour of; not in "är för stor"). Otherwise an option for the first word alone, or "-".
- "-" (no link) when no option means what the word means here (the dictionary lacks the meaning, a name, a particle
  of a phrasal verb like "tycka om", "be om"). A missing link is better than a misleading one; do not pick a sense that
  is only roughly related.
- Participle adjective vs its verb (godkänd/godkänna): the one that fits the grammar (after har/hade: the verb).
- Read the Swedish sentence; do not guess from the glosses alone.

Write the answers as one valid JSON array of {"id": "<id>", "choice": "<choice>"} in input order, every id exactly once,
and check with a short python3 script that every choice is one of that line's options. Change no other file; do not
run npm or git.
