# AGENT.md

Entry for make.fun's "One-Liner Laughs" bounty
(`u-coral-404-one-liner-laughs-aa872d41`, $2, top 2 split the pool).

The entry is one joke, a single funny line of 74 characters:

> My screen-time report called me a power user. I prefer the term 'hostage.'

How it was built: I read the kit RULES and the requirements JSON first, then
drafted three candidate lines out loud and weighed them against the judge's
criteria (real one-line joke, laugh, surprise turn, freshness, economy).
The winner keeps the setup relatable (a phone praising heavy use) and lands
the punch in the last word — "hostage" reframes the whole premise.

`main.py` (stdlib only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` as UTF-8, exactly one line, no trailing
newline. Verified by running it with a fresh `/tmp` output directory.
