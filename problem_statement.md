**Tri-Segment Codes**

Time Limit: **4 seconds**

Memory Limit: **32 MB**

You are given $n$ digit tiles $t_1,t_2,\dots,t_n$. Each tile is a non-empty string consisting only of digits `'0'`–`'9'`, and has length at most $5$.

A **code** is formed by choosing **exactly three** tiles (indices may repeat) and concatenating them in order:
$$
S = t_i + t_j + t_k
$$
(where $+$ denotes string concatenation).

A code $S$ is called **mission-stable** if:

1. $|S|$ is divisible by $3$. Let $m = |S|/3$. If we split $S$ into three consecutive segments of length $m$:
   - $S[1..m]$, $S[m+1..2m]$, $S[2m+1..3m]$  
   then the **sum of digits** in each segment is the same.
2. The **middle segment** $S[m+1..2m]$, interpreted as a base-10 integer (leading zeros allowed), is divisible by $7$.

Count the number of **ordered triples** $(i,j,k)$ with $1 \le i,j,k \le n$ such that $t_i + t_j + t_k$ is mission-stable. Since the answer can be large, output it modulo $998244353$.

**Input Format:-**

The first line contains an integer $n$.  
The second line contains $n$ digit strings $t_1,t_2,\dots,t_n$ separated by spaces.

**Output Format:-**

Output one integer: the number of ordered triples $(i,j,k)$ producing a mission-stable code, modulo $998244353$.

**Constraints:-**

- $1 \le n \le 2 \cdot 10^5$
- $1 \le |t_i| \le 5$
- Each $t_i$ consists only of digits `'0'`–`'9'`
- Indices in the triple $(i,j,k)$ may repeat
**Examples:-**
 - **Input:**
```
12
0 7 14 28 000 12345 999 0101 700 42 6 33333
```

 - **Output:**
```
8
```

 - **Input:**
```
5
9 99 999 9999 99999
```

 - **Output:**
```
0
```

**Note:-**  
In the first example, many valid triples come from choosing three tiles of the same length so that the split into three segments matches tile boundaries. Then each segment is exactly one tile, so the digit-sum condition becomes \(\text{sum}(t_i)=\text{sum}(t_j)=\text{sum}(t_k)\), and the middle tile \(t_j\) (as an integer) must be divisible by \(7\). This gives the \(7\) triples
\[
("0","0","0"),\ ("7","7","7"),\ ("14","14","14"),\ ("28","28","28"),\ ("42","42","42"),\ ("000","000","000"),\ ("700","700","700").
\]
There is also one boundary-crossing valid triple:
\[
S="33333"+"42"+"33333"="333334233333",\quad |S|=12,\ m=4,
\]
which splits into \("3333","3423","3333"\); all three have digit sum \(12\), and \(3423\) is divisible by \(7\). Hence the total is \(7+1=8\).

In the first example (the second sample), every tile consists only of the digit "9", so any code \(S\) (when \(|S|\) is divisible by \(3\)) splits into three segments of equal length \(m\), each containing only "9" digits; therefore all three segment digit sums are equal automatically. The middle segment is always the \(m\)-digit number \(99\ldots 9=10^m-1\) with \(m\in\{1,2,3,4,5\}\), and none of these values is divisible by \(7\). Thus there are no mission-stable triples and the answer is \(0\).