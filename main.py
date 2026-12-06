# What Your Rice Cooker Has Been Waiting to Say (make.fun)
# Gate: /output/entry.txt is UTF-8 text of 1 to 140 characters.
# Revision: round 1 put the first line at #843 of 1,654 -
# inside the band but under the rank-800 repair rule. Board
# study: at least four neighbours close on the same lid-
# lifting complaint our line ends with. This revision changes
# the relationship: the cooker as the keeper of the owner's
# 2 a.m. secrets - loyalty and silence, not suspicion.

import os

ENTRY = 'Eleven years I have kept your 2 a.m. secrets and your rice warm - I am the only one in this kitchen who has never once judged you.'


def write_entry(text, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
