"""Check the reading of the Enola Holmes "ivy leaf" card.

    python3 verify.py              # pair-by-pair check of the reading
    python3 verify.py book.txt ... # also a chance control: every 30-letter stretch of the given English texts,
                                   # prepared the same way, scored against the card
"""
import re, sys
from collections import Counter

SQUARE = ["IVYLE", "AFBCD", "GHKMN", "OPQRS", "TUWXZ"]          # printed on the card (no J)
CARD = "OD BQ IE EO HP ZC FW UP ZX TL TL QD IZ ZL SX".split()    # the 15 pairs on the card
POS = {c: (r, k) for r, row in enumerate(SQUARE) for k, c in enumerate(row)}

def at(r, k): return SQUARE[r % 5][k % 5]

def encipher(a, b):
    """Standard Playfair: same row -> letter to the right, same column -> letter below, else rectangle."""
    (r1, k1), (r2, k2) = POS[a], POS[b]
    if r1 == r2: return at(r1, k1 + 1) + at(r2, k2 + 1)
    if k1 == k2: return at(r1 + 1, k1) + at(r2 + 1, k2)
    return at(r1, k2) + at(r2, k1)

def column_shifted_right(a, b):
    """The maker's slip in pairs 5 and 8: a same-column pair moved one step right (the row rule)."""
    (r1, k1), (r2, k2) = POS[a], POS[b]
    return at(r1, k1 + 1) + at(r2, k2 + 1) if k1 == k2 else None

# The maker's text: SAY WEL IS GOXD BUT O X WELX IS BETXER + Z pad
# (a letter repeating the previous one becomes X; an X pause stands before the second WELL; the D of DO is missing)
PLAIN = "SA YW EL IS GO XD BU TO XW EL XI SB ET XE RZ".split()
assert encipher("S", "B") == "QD" and encipher("E", "L") == "IE" and encipher("G", "O") == "OT"  # rectangle, row, column

def check():
    exact = 0
    print("pair plain  clean  card")
    for i, (p, c) in enumerate(zip(PLAIN, CARD), 1):
        e = encipher(*p)
        if e == c: note = "exact"; exact += 1
        elif column_shifted_right(*p) == c: note = "slip: column pair shifted right"
        elif i == 10 and c == CARD[10]: note = "slip: next pair (TL) written twice"
        elif sum(x != y for x, y in zip(e, c)) == 1: note = "slip: one letter wrong"
        else: note = "UNEXPLAINED"
        print(f"{i:4} {p:5}  {e:5}  {c:4}  {note}")
    print(f"{exact}/15 pairs exact")
    return exact

def prepare(words):
    out = ""
    for ch in "".join(words):
        out += "X" if out and ch == out[-1] else ch
        if len(out) >= 30: break
    return out

def control(paths):
    hist, n = Counter(), 0
    for path in paths:
        words = re.sub("[^A-Z ]", " ", open(path, errors="ignore").read().upper().replace("J", "I")).split()
        for k in range(len(words)):
            t = prepare(words[k:k + 20])
            if len(t) < 30: continue
            m = sum(t[2*i] != t[2*i+1] and encipher(t[2*i], t[2*i+1]) == CARD[i] for i in range(15))
            hist[m] += 1; n += 1
    print(f"control: {n} stretches; exact-pair matches histogram {sorted(hist.items())}")

if __name__ == "__main__":
    assert check() == 11
    if len(sys.argv) > 1: control(sys.argv[1:])
