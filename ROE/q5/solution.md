# Question 5: Cipher Trail

## ELI15 Step-by-Step

A Caesar cipher means each letter was moved forward by some number.
To decode it, we move the letter backward by the same number.

We do that for each row:

1. Position 0: `x` shifted back by 14 becomes `j`
2. Position 1: `Q` shifted back by 9 becomes `H`
3. Position 2: `D` shifted back by 21 becomes `I`
4. Position 3: `y` shifted back by 19 becomes `f`
5. Position 4: `Y` shifted back by 13 becomes `L`
6. Position 5: `z` shifted back by 17 becomes `i`

Now concatenate them in order:

`jHIfLi`

If you normalize the result to one consistent case, the decoded word is:

`JHIFLI`

## Final Answer

`JHIFLI`
