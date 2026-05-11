# Regex Golf Challenge: ELI15 Step-by-Step

## Final regex

```regex
^(?:(?=[0-9].{15}[0-9].{6}[0-9]$)|(?=[a-z].{15}[a-z].{6}[a-z]$))[0-9a-z][5ku][0-9a-z]{2}([0-9a-z])[1hmq]\1(9yn|y62|m6n|6mp|nyv)[0-9a-z][cino]([0-9a-z])\3[0-9a-z]{3}[acsv][0-9a-z]\2[uxy][0-9a-z]$
```

## What the question is really asking

You are not supposed to guess a regex like `.*`.

You are supposed to play detective:

1. Look at `match.txt` and find rules every valid line follows.
2. Check `reject.txt` and make sure the bad lines break at least one of those rules.
3. Turn those rules into one regex.

## Step 1: Start with the easy facts

Every line:

1. Has exactly 24 characters.
2. Uses only lowercase letters and digits.

That gives the rough shape:

```regex
^[0-9a-z]{24}$
```

But this is far too broad, so we keep tightening it.

## Step 2: Find positions that are restricted

After comparing lots of lines side by side, these positions stand out:

1. Character 2 is always one of `5`, `k`, `u`
2. Character 6 is always one of `1`, `h`, `m`, `q`
3. Character 12 is always one of `c`, `i`, `n`, `o`
4. Character 18 is always one of `a`, `c`, `s`, `v`
5. Character 23 is always one of `u`, `x`, `y`

So part of the regex becomes:

```regex
[0-9a-z][5ku][0-9a-z]{2}.[1hmq]. ...
```

## Step 3: Find repeated characters

Two exact repeats happen in every good line:

1. Character 5 = Character 7
2. Character 13 = Character 14

Regex uses **capturing groups** and **backreferences** for this:

```regex
([0-9a-z])[1hmq]\1
```

That means:

1. Save one character.
2. Match one of `1hmq`.
3. Match the saved character again.

Later we do the same for the doubled middle character:

```regex
([0-9a-z])\3
```

## Step 4: Find the repeated 3-character block

Characters 8-10 are always one of these 5 chunks:

1. `9yn`
2. `y62`
3. `m6n`
4. `6mp`
5. `nyv`

And the exact same chunk appears again at characters 20-22.

So we capture it once and reuse it:

```regex
(9yn|y62|m6n|6mp|nyv)
...
\2
```

## Step 5: Find the last hidden rule

This is the subtle one that kills the remaining false matches:

1. Character 1, character 17, and character 24 are all the same **type**
2. They are either all digits or all letters

Regex cannot say “same type” directly in a simple short way, so we use a **lookahead**:

```regex
(?:(?=[0-9].{15}[0-9].{6}[0-9]$)|(?=[a-z].{15}[a-z].{6}[a-z]$))
```

This says:

1. Either positions 1, 17, and 24 are all digits
2. Or positions 1, 17, and 24 are all lowercase letters

## Step 6: Put everything together

Now combine all discovered rules:

```regex
^(?:(?=[0-9].{15}[0-9].{6}[0-9]$)|(?=[a-z].{15}[a-z].{6}[a-z]$))[0-9a-z][5ku][0-9a-z]{2}([0-9a-z])[1hmq]\1(9yn|y62|m6n|6mp|nyv)[0-9a-z][cino]([0-9a-z])\3[0-9a-z]{3}[acsv][0-9a-z]\2[uxy][0-9a-z]$
```

## Step 7: Read the final regex like English

It means:

1. Start of line
2. Make sure positions 1, 17, and 24 are all digits or all letters
3. Character 1 can be any letter/digit
4. Character 2 must be `5`, `k`, or `u`
5. Characters 3-4 can be anything alphanumeric
6. Character 5 is saved
7. Character 6 must be `1`, `h`, `m`, or `q`
8. Character 7 must repeat character 5
9. Characters 8-10 must be one of the 5 allowed 3-character chunks
10. Character 11 can be any alphanumeric
11. Character 12 must be `c`, `i`, `n`, or `o`
12. Character 13 is saved
13. Character 14 must repeat character 13
14. Characters 15-17 can be any alphanumeric
15. Character 18 must be `a`, `c`, `s`, or `v`
16. Character 19 can be any alphanumeric
17. Characters 20-22 must repeat the chunk from characters 8-10
18. Character 23 must be `u`, `x`, or `y`
19. Character 24 can be any alphanumeric
20. End of line

## Why this works

Because the bad lines were designed to look almost right.

A weak regex catches too many of them.

This regex works because it combines:

1. Fixed character sets
2. Repeated characters
3. A repeated 3-character block
4. A same-type rule across far-apart positions

That combination is strong enough to match all 5000 good lines and reject all 5000 bad lines.

## Submission note

The platform wants the pattern **without `/.../` delimiters** and without flags.

So submit exactly this single line:

```regex
^(?:(?=[0-9].{15}[0-9].{6}[0-9]$)|(?=[a-z].{15}[a-z].{6}[a-z]$))[0-9a-z][5ku][0-9a-z]{2}([0-9a-z])[1hmq]\1(9yn|y62|m6n|6mp|nyv)[0-9a-z][cino]([0-9a-z])\3[0-9a-z]{3}[acsv][0-9a-z]\2[uxy][0-9a-z]$
```
