# The Enola Holmes "ivy leaf" cipher card, read

Early in the Netflix film *Enola Holmes* (2020), Enola holds a small printed card: an ivy leaf behind a 5x5 letter square, and 15 letter pairs below it. The card plays no part in the plot and the film never decodes it. Klaus Schmeh listed it as an unsolved film cryptogram in 2020 and again in 2021 ([2020 post](https://scienceblogs.de/klausis-krypto-kolumne/2020/10/05/the-cryptograms-appearing-in-the-movie-enola-holmes/), [2021 post](https://scienceblogs.de/klausis-krypto-kolumne/2021/08/29/noch-ein-cold-case-das-enola-holmes-kryptogramm/)).

**It reads: "SAY WELL IS GOOD, BUT DO WELL IS BETTER"**, an old English proverb (for example in F. Edward Hulme, *Proverb Lore*, 1902). The cipher is ordinary Playfair with the square printed on the card. 11 of the 15 pairs match exactly; the other four are small slips by the maker, each of a kind that can be named.

## The card

```
square:   I V Y L E        pairs:   OD BQ IE EO HP ZC
          A F B C D                 FW UP ZX TL TL QD
          G H K M N                    IZ ZL SX
          O P Q R S
          T U W X Z
```

The first letter is half under Enola's thumb in most frames; one frame shows it whole: O. The second letter of pair 2 is read as Q (it has a tail in Schmeh's photo; in a sharper frame it may be an O, which changes nothing below).

## How the maker prepared the text

- The first WELL is written WEL.
- A letter that repeats the one before it becomes X: GOOD = GOXD, the second WELL = WELX, BETTER = BETXER. (This is not the textbook Playfair rule, which only splits a doubled letter that falls inside one pair: in "S BE TT ER" the two T's fall in different pairs, so textbook Playfair would need no X there.)
- An X stands before the second WELL, like a pause or comma, and the D of DO is missing.
- Z pads the end.

```
SA YW EL IS GO XD BU TO XW EL XI SB ET XE RZ
```

## The check

`python3 verify.py` enciphers the text with standard Playfair and the card's square, and compares pair by pair:

```
pair plain  clean  card
   1 SA     OD     OD    exact
   2 YW     BY     BQ    slip: one letter wrong
   3 EL     IE     IE    exact
   4 IS     EO     EO    exact
   5 GO     OT     HP    slip: column pair shifted right
   6 XD     ZC     ZC    exact
   7 BU     FW     FW    exact
   8 TO     IT     UP    slip: column pair shifted right
   9 XW     ZX     ZX    exact
  10 EL     IE     TL    slip: next pair (TL) written twice
  11 XI     TL     TL    exact
  12 SB     QD     QD    exact
  13 ET     IZ     IZ    exact
  14 XE     ZL     ZL    exact
  15 RZ     SX     SX    exact
11/15 pairs exact
```

The slips:

- **Pair 2.** W is at the bottom of its column and should wrap round to Y; the maker wrote Q, the letter above it.
- **Pairs 5 and 8.** G-O and T-O are both pairs in the first column of the square. Both times the maker moved them one step right (the rule for a row) instead of one step down.
- **Pair 10.** The maker wrote the next pair, TL, twice; EL should give IE (as it does in pair 3).

**Chance control.** `python3 verify.py book1.txt book2.txt ...` prepares every 30-letter stretch of the given English texts the same way and scores it against the card. On five Project Gutenberg books (454,790 stretches), the best was 3 of 15 exact pairs (histogram: 0 pairs 431,540; 1 pair 22,605; 2 pairs 622; 3 pairs 23). The proverb gives 11.

## What was known before

The plain Playfair decrypt of the card, `SA YK EL IS FH XD BU PH XW XI XI SB ET XE RZ`, was found by readers of Schmeh's 2021 post. It already begins "SAY WEL(L) IS" with one wrong letter and ends "...IS BETXER Z". Bernd Adameit proposed the shape "... is good but ... is better" ("Asking is good but taking is better") and Geoffrey Caveney read HP as GO. The words were the missing piece.

## How it was found

The tail of the plain decrypt fixes the frame "... IS GOOD BUT ... IS BETTER". A search of proverb and quotation collections for sayings of that shape, scored against the card while allowing the maker's slips, gave "Say well is good, but do well is better". The open pairs 8 and 9 were closed by trying an X pause before the second WELL.

## Open

- Why DO became O plus an X (a comma after "but", or a dropped D with an X as a pause).
- Whether the card was enciphered by hand or with a program. The film's other ciphers (a reversed sentence, a transposition with two letters swapped, a Polybius square with an extra letter) show the same pattern of textbook methods with small slips.

## Credit

Anton Zaytsev, December 2026. Worked out with Claude (Anthropic) and Python. Thanks to Klaus Schmeh for collecting the film's cryptograms and to the commenters on his 2021 post.
