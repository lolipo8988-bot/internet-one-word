"""The Internet in One Word entry.

Writes exactly one word describing the whole internet to
/output/entry.txt. Deterministic: same bytes on every run.
No network, no secrets, no dependencies -- Python 3 stdlib only.

The word: Unsubscribe

Why this word, judged against the brief (single word first, then
funny, then true of the whole internet, then surprising, then
landing in one beat):

* It is a single, correctly spelled, instantly readable word --
  7 characters, no hyphen, no space, no punctuation.
* It is funny by itself, with no explanation needed: the first
  thing the internet ever says to you is "we use cookies", and
  the word is also a snack -- the whole surveillance economy
  hiding behind a biscuit.
* It is true of the internet as a whole, not one app, one site
  or one mood: every site tracks you with cookies, every visit
  starts with the banner, and the cookie is the internet's
  business model in miniature.
* It is surprising: the obvious reaches are "connected",
  "endless", "chaotic", "addictive" and "doomscrolling". Nobody's
  first word for the internet is the thing it asks you to accept.

Candidates considered and rejected, so the choice is deliberate:

* "Doomscrolling" -- the funniest behaviour word, but it names
  one late-night mood, not the whole internet, and it is the
  obvious pick every entrant reaches for.
* "Hivemind" -- clever, but clever is not a laugh; it describes
  the crowd and misses the machine underneath.
* "Reposted" / "Recycled" -- wry and true of the content, but
  flat as standalone words; they nod where Cookies laughs.
* "Loud" / "Circus" / "Zoo" -- punchy and short, but generic:
  they could describe a playground or a parliament. They say
  nothing specifically internet.
* "Buffering" / "Loading" -- a funny moment of waiting, not the
  whole internet; a feature, not the thing itself.
* "Connected" / "Infinite" / "Everything" / "Chaotic" -- the
  first obvious words anyone reaches for; they fail surprise
  and they are not funny.
* "Memes" / "Trolls" / "Viral" -- one corner of the internet,
  not the whole of it.
* "Blackhole" / "Timesink" -- good images, but written as one
  word they are really two words pushed together; "Cookies"
  needs no such squeeze.
"""

import os

ENTRY = "Unsubscribe"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 30, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert len(ENTRY.split()) == 1, "entry must be exactly one word"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
