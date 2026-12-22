# Nice Number
Normal people think numbers like 10, 50, 100 are *nice numbers*, because they do arithmatic in base 10 and numbers with factors of 10 are easy to calculate. But we ain't normal people. We are Computer Scientists who speak in binary. In base 2, numbers with factors of 2 are considered nice numbers. How nice a number is is just how many factors of 2 a number have.
For example, for number $64$, it has 6 factors of $2$, therefore it's *nice score* is `6`. For number $39$, it has 0 factors of $2$, therefore it's *nice score* is `0`. *Note that the almighty $0$ is the nicest number in the world, because doing arithmatic with 0 is exceptionally easy. Therefore the nice score of $0$ is infinity.*
For any given range, it's nice score is the sum of the nice score of all numbers in the range, inclusive.
You are provided with a list of number ranges, and you were to find the sum of all nice scores of these ranges.

## Input
The first line contains a single integer $N$ ($1 \le N \le 10^5$) — the number of ranges.
Each of the next $N$ lines contains two space-separated integers $L_i$ and $R_i$ ($0 \le L_i \le R_i \le 10^{18}$), representing the inclusive range $[L_i, R_i]$.

## Output
Output a single integer — the sum of the nice scores of all $N$ ranges, **modulo $3939393939$**.
If the total nice score is infinite (i.e., at least one range includes $0$), output `INFINITY` instead.
