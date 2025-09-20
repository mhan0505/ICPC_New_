Southeastern European Regional Programming Contest 2021
November 21, 2021
Problem A. King of String Comparison
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
256 megabytes
You are given two strings s, t of length n. Find the number of pairs (l, r) of integers such that 1 ≤ l ≤ r ≤ n
and the substring slsl+1sl+2 . . . sr is lexicographically smaller than tltl+1tl+2 . . . tr.
A string a is lexicographically smaller than a string b if and only if one of the following holds:
• a is a preﬁx of b, but a (cid:54)= b;
• in the ﬁrst position where a and b diﬀer, the string a has a letter that appears earlier in the alphabet
than the corresponding letter in b.
Input
The ﬁrst line of the input contains a single integer n (1 ≤ n ≤ 200 000).
The second and the third lines of the input contain strings s, t of length n correspondingly, each consisting
only of lowercase Latin letters.
Output
Output a single integer — the number of pairs (l, r) of integers such that 1 ≤ l ≤ r ≤ n and the substring
slsl+1sl+2 . . . sr is lexicographically smaller than tltl+1tl+2 . . . tr.
standard input
standard output
Examples
3
aab
aba
4
icpc
cool
4
zyzz
life
7
trivial
problem
18
goodluckandhavefun
letthestrongestwin
Note
4
4
0
16
112
In the ﬁrst sample, there are 4 such pairs: (1, 2), (1, 3), (2, 2), (2, 3).
1
Southeastern European Regional Programming Contest 2021
November 21, 2021
Problem B. New Queries On Segment Deluxe
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
3 seconds
1024 megabytes
You know those problems where you are given an array of length roughly 105 and you have to process
roughly 105 queries about something on a segment? Yes, this is one of those problems. And it should be
persistent, because why not.
i=1 Aij.
Consider k × n matrix A (with k rows and n columns). For a given matrix we can construct the array B
as follows: Bj = (cid:80)k
There will be up to q + 1 versions of the matrix. The j-th element in i-th row of t-th version of A is
denoted as A(t)
ij
You are given the 0-th version of the matrix A. You have to process q queries of 3 types:
. The j-th element of the array B corresponding to t-th version of A is denoted as B(t)
j
.
• 1 t p l r x : add x to A(t)
pi
for l ≤ i ≤ r, thus creating a new version of the matrix
• 2 t p l r y : set A(t)
pi
• 3 t l r : print minr
i=l B(t)
i
to be equal to y for l ≤ i ≤ r, thus creating a new version of the matrix
The version of the matrix A created after the i-th query will be called the i-th version. Thus version
numbers can be from 0 to q inclusive, but some of the integers from 0 to q may not have the correspondent
version.
Input
The ﬁrst line of input contains 3 integers k, n, q (1 ≤ k ≤ 4, 1 ≤ n ≤ 250 000, 1 ≤ q ≤ 20 000) — the
dimensions of the matrix and the number of queries respectively.
i2 , . . . , A(0)
i1 , A(0)
The i-th of the next k lines contains n integers A(0)
The next q lines describe the queries in the format explained earlier. It is guaranteed that t refers to a
valid already existing version of the matrix, 1 ≤ p ≤ k, 1 ≤ l ≤ r ≤ n, |x| ≤ 104, |y| ≤ 108.
It is guaranteed that there exists at least one query of type 3.
ij | ≤ 108).
(|A(0)
in
Output
Print the answers to the queries of type 3 in the order in which the queries were given, on separate lines.
Example
2 5 8
1 2 3 4 5
10 8 6 4 2
3 0 2 5
2 0 2 1 5 0
3 2 2 5
1 0 1 3 5 5
3 4 2 5
1 2 2 1 3 2
3 0 2 5
3 6 2 5
standard input
standard output
7
2
10
7
4
2
Southeastern European Regional Programming Contest 2021
November 21, 2021
Note
Here is how the versions of the matrix will look like:
The number in a circle is the version, the numbers in rhombuses are queries of type 3.
3
Southeastern European Regional Programming Contest 2021
November 21, 2021
Problem C. Werewolves
standard input
standard output
2 seconds
512 megabytes
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
You are given a colored tree on n nodes, node i has color ci. As a reminder, a tree on n nodes is a
connected graph with n − 1 edges.
Compute the number of connected subgraphs of this tree, for which there exists some color (majority
color), such that strictly more than half of the nodes of this subgraph have this color.
Since the answer can be quite large, compute it modulo 998 244 353.
Input
The ﬁrst line of input contains one integer n (1 ≤ n ≤ 3000) — the number of nodes in the tree.
The second line contains n integers c1 c2 . . . cn (1 ≤ ci ≤ n) — the colors of the nodes.
The i-th of next n − 1 lines contains 2 integers ui, vi (1 ≤ ui, vi ≤ n, ui (cid:54)= vi), representing the edge (ui, vi)
of the tree. It is guaranteed that the given graph is a tree.
Output
Print a single integer — answer to the problem modulo 998 244 353.
standard input
standard output
5
8
Examples
3
2 3 3
1 2
2 3
4
1 1 3 3
1 2
1 3
1 4
Note
In the following pictures, we use blue for color 1, red for color 2, and yellow for color 3. The ﬁrst example
looks as follows:
4
Southeastern European Regional Programming Contest 2021
November 21, 2021
The tree has a total of 6 non-empty connected subgraphs: 3 of size 1, 2 of size 2 and 1 of size 3, the latter
in fact being the whole tree. All such subgraphs of sizes 1 and 3 have a majority color. For those of size
2 only the subgraph induced by vertices 1 and 2 does not have a majority color (red and yellow both
appear equally often in it). Therefore, there are 6 − 1 = 5 connected subgraphs with a majority color.
The second example looks as follows, and it has 8 connected subgraphs with a majority color:
5
Southeastern European Regional Programming Contest 2021
November 21, 2021
Problem D. Many LCS
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
4 seconds
256 megabytes
Given K, construct two non-empty binary strings S and T of length at most 8848 such that they
have exactly K diﬀerent longest common subsequences. More formally, if L is the length of the longest
common subsequence of S and T , there should exist exactly K distinct binary strings of length L which
are subsequences of both S and T .
It is guaranteed that under the constraints of this problem such strings always exist.
Input
The only line of input contains a single integer K (1 ≤ K ≤ 109).
Output
Print non-empty binary strings S and T on separate lines. The length of each of them should not exceed
8848. They can have diﬀerent lengths.
If there is more than one solution, you can print any one of them.
Examples
1
2
3
100
Note
standard input
standard output
1111
00
10
01
010
1001
10001000001011100001010100011
11000010001010101001010011100
In the ﬁrst example, the longest common subsequence of 1111 and 00 has length 0, and there exists only
one string of length 0 which is a subsequence of both of them — the empty string.
In the second example, the length of the longest common subsequence of strings 10 and 01 is 1, and there
are 2 strings of length 1 which are subsequences of both S and T : 0 and 1.
In the second example, the length of the longest common subsequence of strings 010 and 1001 is 2, and
there are 3 strings of length 2 which are subsequences of both S and T : 00, 01, and 10.
It would be disrespectful to make strings longer than Everest. . .
6
Southeastern European Regional Programming Contest 2021
November 21, 2021
Problem E. Replace Sort
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
3 seconds
256 megabytes
Consider an array A and a set B of integers such that all numbers in A and B are distinct. Your
task is to turn A into a sorted array. To do this you can take any number from B and replace any element
of A with it. You can perform this operation any number of times, but each element of B can be used at
most once.
Determine the minimum number of operations needed to turn A into a sorted array, or determine that it
is impossible.
Input
The ﬁrst line of input contains two integers N and M (1 ≤ N, M ≤ 5 · 105) — the sizes of A and B
respectively.
The second line contains N integers A1, A2, . . . , AN .
The third line contains M integers B1, B2, . . . , BM .
All the (N + M ) elements are distinct, positive and do not exceed 109.
Output
If it is impossible to turn A into a sorted array, print −1. Otherwise, print the minimum number of
operations needed.
standard input
standard output
-1
2
1
Examples
4 1
2 6 13 10
5
4 2
2 6 13 10
5 4
4 3
2 6 13 10
5 4 19
Note
In all three examples, the issue is that 13 > 10, so we have to change at least one of them.
In the ﬁrst one, we can decrease 13 by replacing it with 5, but it breaks the other side, so there is no
solution.
In the second one, we also have 4, which we can use to ﬁx the broken side. It is impossible to do with less
than 2 operations.
In the third example we can ﬁnally increase the last element, thus ﬁxing A in 1 operation.
7
Southeastern European Regional Programming Contest 2021
November 21, 2021
Problem F. to Pay Respects
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
256 megabytes
You are playing a game, and you are going to ﬁght the secret boss. In this game, the boss doesn’t attack
you, but they can cast regeneration spells.
The ﬁght consists of exactly N rounds, in each round the following actions can happen, in this order:
1. The boss can choose to cast the “Regeneration” spell.
2. You can choose to cast the “Poison” spell if you have any mana left.
3. You attack with a sword, dealing X damage.
4. All the passive eﬀects are applied.
There are two types of passive eﬀects: regeneration and poison. The eﬀects stack, which means that the
current state of the boss can be described with three integers: current health points (hp), current poison
stacks (p) and current regeneration stacks (r). At the beginning of the ﬁght, there are no poison stacks
and no regeneration stacks (p = r = 0). Each poison stack deals P damage, each regeneration stack heals
R health points.
Spells have the following eﬀects:
“Regeneration”: increase the number of regenerations stacks r by 1.
“Poison”: increase the number of poison stacks p by 1. If the number of regeneration stacks is strictly
positive (r > 0), then decrease it by 1.
After the round the hp will decrease by X + P · p − R · r (this value can be negative if the boss heals faster
than you deal damage).
For each round you know if the boss will cast “Regeneration”. You have enough mana to cast “Poison”
K times (you don’t have to use all of your mana). What’s the largest total damage you can deal to the
boss, in other words, what is the maximum value of hpstart − hpend? Assume that hpstart = 101000, so
you can’t actually kill the boss in N rounds. Boss hp can go higher than the initial value (see the third
sample case).
Input
The ﬁrst line of the input contains 5 integers N , X, R, P , K (1 ≤ N, X, R, P ≤ 106, 0 ≤ K ≤ N ).
The second line of the input contains a binary string of length N . The i-th character of this string is 1,
if the boss casts “Regeneration” at the beginning of the i-th round, and 0 otherwise.
Output
Output a single integer — the largest total damage you can deal during the ﬁght.
Examples
standard input
standard output
2 1010 1 1 1
01
3 2 1 1 1
001
10 1 10 40 1
1111111111
2021
8
-40
8
Southeastern European Regional Programming Contest 2021
November 21, 2021
Note
Let’s look at the ﬁrst sample. We can cast the “Poison” spell at most once. Let’s look at what will happen
if we cast this spell during the ﬁrst round.
• During the ﬁrst round, we apply a “Poison” spell, so at the end of this round there will be 0
regeneration stacks, and 1 poison stack. Therefore, the hp will decrease by X + P · 1 − R · 0 = 1011
this round.
• At the beginning of the second round, the boss will cast the “Regeneration” spell, so there will be 1
regeneration stack and 1 poison stack at the end of the second round. So, the hp will decrease by
X + P · 1 − R · 1 = 1010 this round. Overall, the health of the boss decreased by 1011 + 1010 = 2021.
Now let’s look at what will happen if we cast this spell during the second round.
• During the ﬁrst round, no spells are applied, so at the end of this round there will be 0 regeneration
stacks, and 0 poison stacks. Therefore, the hp will decrease by X + P · 0 − R · 0 = 1010 this round.
• At the beginning of the second round, the boss will cast the “Regeneration” spell, so that there will
be one regeneration stack after that. Then, we will we apply a “Poison” spell, decreasing the number
of regeneration stacks by one. So, there will be 0 regeneration stacks and 1 poison stack at the end
of the second round. Therefore, the hp will decrease by X + P · 1 − R · 0 = 1011 this round. Overall,
the health of the boss decreased by 1010 + 1011 = 2021 again.
So, no matter when we cast the “Poison” spell in this sample, we will still decrease the hp by 2021.
9
Southeastern European Regional Programming Contest 2021
November 21, 2021
Problem G. Max Pair Matching
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
256 megabytes
You are given 2n pairs (ai, bi) of integers. Consider a complete graph on 2n vertices and deﬁne the weight
of the edge (ij) to be wij = max(|ai − aj|, |ai − bj|, |bi − aj|, |bi − bj|).
Determine the maximum weight of the matching in this graph.
In other words, consider all ways to select n edges of this graph such that no two chosen edges have a
common endpoint. What is the maximum possible total weight of these edges?
Input
The ﬁrst line of the input contains a single integer n (1 ≤ n ≤ 105).
The i-th of the next 2n lines contain two integers ai and bi (0 ≤ ai, bi ≤ 109).
Output
Print a single integer — the maximum weight of the matching in this graph.
standard input
standard output
18
Example
2
0 10
7 7
9 4
2 15
Note
Adjacency matrix:
0
7
9
15
7
0
3
8
9
3
0
11
15
8
11
0
10
Southeastern European Regional Programming Contest 2021
November 21, 2021
Problem H. Colourful Permutation Sorting
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
2 seconds
256 megabytes
You are given a permutation p1, p2, . . . , pn of integers from 1 to n. Each position from 1 to n is colored in
one of k colors. We want to sort the permutation, and for that, we can apply any number of operations
of the following types:
• Swap any two elements. This operation costs S coins;
• Choose any color i, and permute the elements on positions of color i as you wish. This operation
costs Ci coins.
Note that the positions are colored, not the elements, so when you swap two elements, the positions won’t
change their colors.
Find the minimum number of coins you need to spend to sort the permutation.
Input
The ﬁrst line of the input contains a single integer T (1 ≤ T ≤ 103) — the number of independent test
cases you need to process. The description of the test cases follows.
The ﬁrst line of each test case contains two integers n and k (1 ≤ n ≤ 105, 1 ≤ k ≤ 5) — the size of the
permutation and the number of colors.
The second line of each test case contains (k + 1) integers S, C1, C2, . . . , Ck (0 ≤ S, Ci ≤ 109) — the costs
of the operations.
The third line of each test case contains n integers p1, p2, . . . , pn (1 ≤ pi ≤ n, all pi are distinct) — the
permutation.
The fourth line of each test case contains n integers coli (1 ≤ coli ≤ k) — the colors of the positions.
The sum of n over all test cases in one ﬁle does not exceed 105.
Output
For each test case print a single integer — the minimum number of coins you need to spend to sort the
permutation.
11
Southeastern European Regional Programming Contest 2021
November 21, 2021
standard input
standard output
3
1
12
0
Example
4
4 1
1 10
2 3 4 1
1 1 1 1
4 1
10 1
2 3 4 1
1 1 1 1
6 2
10 1 1
5 2 4 6 1 3
1 2 1 2 1 2
4 3
6 7 8 9
1 2 3 4
2 2 3 2
Note
In the ﬁrst test case, we can sort the permutation by applying the “Swap” operation 3 times:
(2, 3, 4, 1) → (4, 3, 2, 1) → (4, 2, 3, 1) → (1, 2, 3, 4). This way you will spend 3 coins.
Another way to sort it would be to permute all elements on positions of color 1, but this would cost 10
coins, and we can do cheaper.
In the second test case (which diﬀers from the ﬁrst one only in the costs of operations), however, it’s
cheaper to just permute all elements on positions of color 1, spending 1 coin on this.
In the third test case, one of the optimal sequences of operations would be the following:
• Permute the elements on positions of color 2 to obtain the permutation (5, 2, 4, 3, 1, 6). This operation
costs 1 coin.
• Swap elements p3, p4. The permutation is now (5, 2, 3, 4, 1, 6). This operation costs 10 coins.
• Permute the elements on positions of color 1 to obtain the permutation (1, 2, 3, 4, 5, 6). This operation
costs 1 coin.
In total, we spent 12 coins.
In the fourth test case, the permutation is already sorted, so we don’t have to spend anything.
12
Southeastern European Regional Programming Contest 2021
November 21, 2021
Problem I. Flood Fill
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
2 seconds
256 megabytes
Given are two black and white N × M images A and B.
The “ﬂood ﬁll” tool works as follows: you choose any cell (x, y), locate its connected component and
ﬂip the colors of all the cells in the component (if the cell was black, it becomes white, and if it was
white, it becomes black). The connected component of the cell is the set of cells you can reach by going
up/down/left/right without changing color.
You can apply the “ﬂood ﬁll” tool to image A any number of times. What is the minimum number of cells
in which A can be diﬀerent from B after some sequence of operations?
Input
The ﬁrst line of input contains two integers N and M (1 ≤ N, M ≤ 100) — the dimensions of the images.
Each of the next N lines contains a binary string of length M , describing the corresponding row of the
image A.
Each of the next N lines contains a binary string of length M , describing the corresponding row of the
image B.
Here 0 corresponds to the cell colored white, 1 corresponds to the cell colored black.
Output
Output a single integer — the minimum possible number of cells in which A can be diﬀerent from B after
some sequence of operations.
standard input
standard output
1
7
Examples
1 3
101
010
4 4
0001
0101
0101
0111
0000
1110
1110
1110
Note
In the ﬁrst example, you can apply the tool to the middle cell twice. This way, two images will diﬀer only
in 1 cell.
13
Southeastern European Regional Programming Contest 2021
November 21, 2021
In the second example, you can just make the entire image black. This way, two images will diﬀer in 7
cells.
14
Southeastern European Regional Programming Contest 2021
November 21, 2021
Problem J. ABC Legacy
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
256 megabytes
You are given a string S of length 2n, consisting of the characters A, B and C. Determine if S can be
split into n non-intersecting subsequences, each of which forms one of the strings “AB”, “AC”, “BC”. If it is
possible, ﬁnd such a splitting.
Input
The ﬁrst line of input contains one integer n (1 ≤ n ≤ 105).
The second line of input contains a string S of length 2n, consisting of the characters A, B and C.
Output
If the splitting is not possible, print “NO” (without quotes).
If the splitting is possible, print “YES” (without quotes), followed by n lines, each describing two indices
for the i-th subsequence (1 ≤ li < ri ≤ 2n).
Examples
3
BABBCC
2
CBAC
1
AA
3
ABCACB
standard input
standard output
YES
3 5
1 6
2 4
NO
NO
YES
2 3
4 6
1 5
15
Southeastern European Regional Programming Contest 2021
November 21, 2021
Problem K. Amazing Tree
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
256 megabytes
Consider an undirected tree. The following algorithm constructs a post-order traversal of the tree:
fun dfs(v):
mark v as used
for u in neighbours(v):
if u is not used:
dfs(u)
append v to order
The post-order traversal will be in the list order.
You are allowed to choose the order of neighbors for each vertex as well as the starting vertex. What is
the lexicographically minimal order you can get?
Input
The ﬁrst line of input contains one integer T (1 ≤ T ≤ 105) — the number of test cases you need to
process. Description of the test cases follows.
The ﬁrst line of each test case contains a single integer n (2 ≤ n ≤ 2 · 105) — the number of vertices in
the tree.
The i-th of the next n − 1 lines contains two integers ui, vi (1 ≤ ui, vi ≤ n, ui (cid:54)= vi), meaning that there
is an undirected edge (ui, vi) in the tree. It is guaranteed that the given graph is a tree.
The sum of n over all test cases in one test ﬁle does not exceed 2 · 105.
Output
For each test case print the lexicographically minimal order on a separate line.
standard input
standard output
1 2 3
2 1 3
4 5 2 1 6 3 7
Example
3
3
1 3
3 2
3
2 1
1 3
7
1 2
1 3
2 4
2 5
3 6
3 7
Note
The ﬁrst test looks as follows:
16
Southeastern European Regional Programming Contest 2021
November 21, 2021
By starting in vertex 1 we can only get order 2 3 1. By starting in vertex 2 we can only get order 1 3 2.
By starting in vertex 3 we can get two orders: 1 2 3 and 2 1 3. The lexicographically minimal of the four
orders is 1 2 3.
The second test looks as follows:
By starting in vertex 1 we can get two orders: 2 3 1 and 3 2 1. By starting in vertex 2 we can only get
order 3 1 2. By starting in vertex 3 we can only get order 2 1 3. The lexicographically minimal of the four
orders is 2 1 3.
The third test looks as follows:
The lexicographically minimal order is 4 5 2 1 6 3 7 it can be obtained by starting in node 7.
17
Southeastern European Regional Programming Contest 2021
November 21, 2021
Problem L. Jason ABC
standard input
standard output
1 second
256 megabytes
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
You are given a string S of length 3n, consisting of the characters A, B and C. You are allowed to perform
the following operation:
• Select some subsegment of this string and a character c (one of A, B and C). Then, replace all the
characters on the subsegment with c.
Find the smallest number of times that you would have to apply the operation above to get a string which
contains each of characters A, B and C exactly n times. It can be shown that it is always possible to get
such a string.
In addition, ﬁnd a sequence of operations of the smallest possible length. If there are many such sequences,
you can output any of them.
Input
The ﬁrst line of input contains a single integer n (1 ≤ n ≤ 3 · 105).
The second line of the input contains a string S of length 3n, consisting of the characters A, B and C.
Output
In the ﬁrst line print the minimum number of operations k.
In the i-th of the next k lines print 2 integers li, ri and a character ci (1 ≤ li ≤ ri ≤ 3n, ci ∈ {A, B, C}),
denoting that in the i-th operation you will replace each of the characters Sli, Sli+1, . . . , Sri
If there is more than one solution with a minimum number of operations, you can print any one of them.
with ci.
Examples
1
AAA
1
CAB
3
ABABCABAB
Note
standard input
standard output
2
2 3 B
3 3 C
0
1
1 2 C
In the ﬁrst sample, the string will undergo the following transformations:
AAA → ABB → ABC.
In the second sample, the string already contains exactly one A, one B and one C.
In the third sample, the string will undergo the following transformation:
ABABCABAB → CCABCABAB. Now, it contains each letter 3 times.
18
Southeastern European Regional Programming Contest 2021
November 21, 2021
Problem M. Counting Phenomenal Arrays
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
2 seconds
256 megabytes
Let’s call an array [a1, a2, . . . , ak] of positive integers phenomenal, if the product of its elements is equal
to the sum of its elements (i.e. if a1a2 . . . ak = a1 + a2 + . . . + ak) .
For example, the array [2, 2] is phenomenal, because 2 · 2 = 2 + 2 = 4, and [3, 1, 2] is phenomenal, because
3 · 1 · 2 = 3 + 1 + 2 = 6, but the array [2, 3] is not phenomenal, as 2 · 3 (cid:54)= 2 + 3.
Let f (i) denote the number of phenomenal arrays of size i. It can be shown that for any ﬁxed i ≥ 2 there
is only a ﬁnite number of phenomenal arrays of size i.
You are given an integer n. Find f (2), f (3), . . . , f (n). As these numbers can be very big, output them
modulo P , where P is a given prime number.
Input
The only line of the input contains two integers n, P (2 ≤ n ≤ 2 · 105, 108 ≤ P ≤ 109, P is prime).
Output
Output n − 1 integers — the values f (2), f (3), . . . , f (n) modulo P .
Example
standard input
standard output
7 804437957
1 6 12 40 30 84
19
Southeastern European Regional Programming Contest 2021
November 21, 2021
Problem N. A-series
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
256 megabytes
There are N + 1 diﬀerent sizes of paper: A0, A1, A2, . . ., AN , where each size is twice larger than the
next one.
You have a0 pieces of paper of size A0, a1 of size A1, . . ., aN pieces of size AN . You want to obtain at
least b0 pieces of size A0, b1 of size A1, . . ., bN pieces of size AN . At any point you can fold and cut a
paper in half, obtaining two pieces of smaller size (e.g. A4 → A5 × 2). What is the minimum number of
cuts needed to obtain the required pieces?
Input
The ﬁrst line contains a single integer N (1 ≤ N ≤ 2 · 105).
The second line contains N + 1 integers a0, a1, . . . , aN (0 ≤ ai ≤ 109).
The third line contains N + 1 integers b0, b1, . . . , bN (0 ≤ bi ≤ 109).
Output
Output a single integer — the minimum number of cuts needed to obtain the required pieces, or −1, if
it’s not possible to obtain them.
Examples
standard input
standard output
1
10 0
0 19
1
10 0
0 21
3
2021 11 21 10
10 21 11 2021
10
-1
1758
20
