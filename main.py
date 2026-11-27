"""One Word for the Boss.

Writes exactly one word describing the boss to /output/entry.txt.

The word: Bottleneck.

Why this word, judged against the brief (funniest + truest, in order):
1. Single word people actually use about a boss: "my boss is the
   bottleneck" is a sentence coworkers really say.
2. Funny on its own: dry, knowing humour -- every approval, every
   decision, every reply has to squeeze through one person.
3. Rings true: the universal boss habit is being the choke point
   everything waits on.
4. Fresh: not the first word anyone reaches for (that would be
   "micromanager" or "taskmaster"); the surprise is the laugh.
5. Travels: a bottleneck boss exists in a kitchen, a warehouse and
   an office alike, no industry explanation needed.

Candidates weighed and rejected: Micromanager (true but the obvious
first reach), Taskmaster (classic but cliched), Gatekeeper (strong
runner-up, but narrower than Bottleneck), Meetingmaker (funny but an
invented word nobody actually says), Firefighter (clever double
meaning, but reads literal), Hoverer, Bosszilla (dated "zilla"),
Overlord (villain, not a habit), Ghost (needs a caption to land),
Controlfreak (cliched).
"""

import os


def main() -> None:
    word = "Bottleneck"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(word)


if __name__ == "__main__":
    main()
