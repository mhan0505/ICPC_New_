The 2021 ICPC Asia Shenyang Regional Contest
Northeastern University, November 21, 2021
Problem A. A Bite of Teyvat
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
2 seconds
512 megabytes
Xiangling, one of the greatest chef in Teyvat, is preparing for the Moonchase banquet. Xiangling has
bought n round plates and her friend and companion Guoba will help place these n plates on the table
in a line. The i-th plate placed has radius ri and the center of this plate locates at (xi, 0) on the table.
However, Paimon the emergency food has been tired of waiting for the banquet a long time and begins
ﬁnding the total area covered by the plates on the table after each placement.
Pixiv ID: 93526437
Input
The ﬁrst line contains an integer n (1 ≤ n ≤ 105), indicating the number of plates Xiangling has bought.
Then follow n lines, the i-th of which contains two integers xi (−105 ≤ xi ≤ 105) and ri (1 ≤ ri ≤ 106),
indicating that the i-th plate placed by Guoba has radius ri and the center of this plate locates at (xi, 0)
on the table.
Output
Output n lines, the i-th of which contains a real number, indicating the total area covered by the plates
on the table after Guoba places the ﬁrst i-th plates.
Your answer is acceptable if its absolute or relative error does not exceed 10−9. Formally speaking, suppose
max(1,|y|) ≤ 10−9.
that your output is x and the jury’s answer is y, your output is accepted if and only if
|x−y|
Example
4
0 1
2 1
3 1
1 1
standard input
standard output
3.141592653589793
6.283185307179586
8.196408262160623
8.881261518532902
Page 1 of 17
The 2021 ICPC Asia Shenyang Regional Contest
Northeastern University, November 21, 2021
Note
In the sample case:
1. The total area covered by the ﬁrst plate is π;
2. The total area covered by the ﬁrst two plates is 2π;
3. The total area covered by the ﬁrst three plates is 14π+3
6
√
3
;
4. The total area covered by all the four plates is 4π+3
2
√
3
.
Page 2 of 17
The 2021 ICPC Asia Shenyang Regional Contest
Northeastern University, November 21, 2021
Problem B. Bitwise Exclusive-OR Sequence
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
512 megabytes
AAA has a nonnegative integer sequence a1, a2, . . . , an with m constraints, each of which is described
as au ⊕ av = w, where ⊕ denotes the bitwise exclusive-OR operation.
More precisely, the bitwise exclusive-OR operation is a binary operation which is equivalent to applying
logical exclusive-OR to every pair of bits located on the same positions in binary notation of operands.
In other words, a binary digit of the result is equal to 1 if and only if bits on the respective positions
in the operands are diﬀerent. For example, if X = 10910 = 11011012 and Y = 4110 = 1010012, then
X ⊕ Y = 10001002 = 6810.
Now AAA wants to ﬁnd out the minimum sum of all the elements in the sequence, or determine that the
sequence meets all the constraints does not exist.
Input
The ﬁrst line contains two integers n (1 ≤ n ≤ 105) and m (0 ≤ m ≤ 2 × 105), denoting the length of
sequence and the number of conditions.
The follow m lines, each of which contains three integers u, v (1 ≤ u, v ≤ n) and w (0 ≤ w < 230),
indicating a constraint that au ⊕ av = w.
Output
Output a line containing a single integer, indicating the minimum sum of all the elements in the sequence
or −1 if the sequence meets all the constraints does not exist.
standard input
standard output
1
-1
Examples
3 2
1 2 1
2 3 1
3 3
1 2 1
2 3 1
1 3 1
Note
In the ﬁrst sample case, the sequence [a1, a2, a3] = [0, 1, 0] meets all the constraints and has the minimum
sum of all the elements.
Page 3 of 17
The 2021 ICPC Asia Shenyang Regional Contest
Northeastern University, November 21, 2021
Problem C. Cards of Magic
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
512 megabytes
Raiden Shogun, the ruler of Inazuma, is playing a new card game invented by her friend Yae Miko.
Pixiv ID: 93716380
The player needs to defeat a monster of health point (HP) n by using magic cards properly.
Speciﬁcally, there are three kinds of magic cards:
1. Waterman: Summon the Waterman on the ﬁeld and the Waterman will stay on the ﬁeld forever.
Each time when you cast a magic card and the Waterman has been on the ﬁeld, it will reduce the
monster’s HP by 1. Note that if you cast another Waterman card when the Waterman has already
been on the ﬁeld, nothing will happen except the monster’s HP decresing by 1;
2. Fireball: Reduce the monster’s HP by 2;
3. Copy: Copy any card casted before this card and receive a copy of the copied card.
At the beginning of each turn, the player receives a new card from one of the three kind in equal possibility
of 1
. Then the player can choose to cast some magic cards in his hand one by one and the casted cards
3
will take eﬀect respectively. Since there is no limitation for the number of cards in hand, the player can
choose to keep cards and do nothing in the turn.
The monster will be defeated if its HP becomes nonpositive. Now Raiden Shogun hopes you can calculate
the expected number of turns to defeat the monster if she plays optimally to minimize the expected
number of turns.
Input
The only line contains a single integer n (1 ≤ n ≤ 2 × 105), indicating the monster’s HP.
Output
Output a line containing an integer, indicating the expected number of turns to defeat the monster modulo
998 244 353 if playing optimally.
Page 4 of 17
The 2021 ICPC Asia Shenyang Regional Contest
Northeastern University, November 21, 2021
More precisely, if the reduced fraction of the answer is p
, what you should provide is the minimum
q
nonnegative integer r such that qr ≡ p (mod 998 244 353). You may safely assume that such r always
exists.
Examples
1
5
Note
standard input
standard output
831870296
835978299
In the ﬁrst sample case:
• If receiving a Waterman card in the ﬁrst turn, just cast it and the monster will be defeated no
matter receiving which kind of magic card in the next turn;
• If receiving a Fireball card in the ﬁrst turn, just cast it and defeat the monster immediately;
• If receiving a Copy card in the ﬁrst turn, do nothing in the following turns until receiving a Waterman
card or a Fireball card. Once receiving a Waterman card, the monster will be defeated by casting
the Waterman card and then casting any card in hand. Once receiving a Fireball card, the monster
will be defeated by casting the Fireball card immediately.
In all, the expected number of turns to defeat the monster of HP 1 is 11
6
if playing optimally.
Page 5 of 17
The 2021 ICPC Asia Shenyang Regional Contest
Northeastern University, November 21, 2021
Problem D. Cross the Maze
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
512 megabytes
“Ad astra abyssoque.”
The adventurers from Teyvat are trapped in a rectangular maze of a × b square cells, which is surrounded
by walls from the outside. The ﬂoorboards of the maze are so fragile that no two adventurers are allowed
moving to or staying in the same cell of the maze anytime.
When they are trying to cross the maze, they ﬁnd n escape ropes in the maze and realize that the number
of the escape ropes in the maze is exactly the same as the number of the adventurers trapped in the maze.
However, the escape ropes are of low quality that a rope breaks immediately when an adventurer escape
from the maze with it.
In every second, each of the adventurers can independently and simultaneously move from the cell (x, y)
to left cell (x, y − 1), the right cell (x, y + 1), the upper cell (x − 1, y), the lower cell (x + 1, y) in the maze,
or just stay in place. When reaching a cell contains an intact escape rope after moving, an adventurer can
decide to get out of the maze with the help of the escape rope immediately and then the rope breaks, or
stay in the maze and leave the escape rope for others. Note that an adventurer can also leave the maze
before moving if the adventurer has already located at a cell contains an escape rope.
Lumine the traveller wants to guide all the trapped adventurers cross the maze as soon as possible that
she can continue searching for her family.
Input
The ﬁrst line contains three positive integers n (1 ≤ n ≤ 100), a and b (1 ≤ a, b ≤ 100, 1 ≤ a × b ≤ 100),
denoting the number of the adventurers trapped in the maze as well as the number of the escape ropes
in the maze and the number of rows and columns in the maze.
Then follow n lines, each of which contains two integers sx (1 ≤ sx ≤ a) and sy (1 ≤ sy ≤ b), denoting
an adventurer located at the cell (sx, sy) in the maze initially. All the adventurers are located at diﬀerent
cells initially.
Then again follow n lines, each of which contains two integers ex (1 ≤ ex ≤ a) and ey (1 ≤ ey ≤ b),
denoting an escape rope located at the cell (ex, ey) in the maze. All the escape ropes are located at
diﬀerent cells.
It is guaranteed that at least one adventurer located at the cell without escape ropes initially.
Output
The ﬁrst line contains an integer t, denoting the minimum time in seconds needed for all the trapped
adventurers crossing the maze.
Then output n lines, each of which contains four integers sx, sy, ex and ey, followed by a string of length
t. It means that an adventurer located at the cell (sx, sy) initially will get out of the maze with the escape
rope located at the cell (ex, ey) by taking actions according to the string. The i-th character in the string
points out the action taken in the i-th second, where L means going to the left cell, R means going to the
right cell, U means going to the upper cell, D means going to the lower cell, S means staying in place, and
P means the adventurer has left the maze and never goes back.
If there are multiple solutions, you may output any.
Page 6 of 17
The 2021 ICPC Asia Shenyang Regional Contest
Northeastern University, November 21, 2021
Examples
standard input
standard output
3 4 4
1 1
1 4
4 4
1 3
2 3
2 4
3 2 2
1 1
1 2
2 2
1 1
2 1
2 2
2 3 3
1 1
1 3
1 2
2 2
2
1 1 1 3 RR
1 4 2 3 DL
4 4 2 4 UU
1
1 1 1 1 P
1 2 2 2 D
2 2 2 1 L
2
1 1 2 2 DR
1 3 1 2 LP
Page 7 of 17
The 2021 ICPC Asia Shenyang Regional Contest
Northeastern University, November 21, 2021
Problem E. Edward Gaming, the Champion
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
512 megabytes
On November 6, 2021, the Chinese team Edward Gaming (EDG) defeated the South Korea team DWG
KIA (DK) to win the 2021 League of Legends World championship in Reykjav´ık, Iceland, lifting the
Summoner’s Cup for the ﬁrst time in their history.
While both teams had looked dominant throughout the competition, DK arguably had the advantage.
The team hadn’t lost a single game until they reached the semi-ﬁnals and was the only team to make it
out of the Group Stage without a single defeat. They were clearly the team to beat.
EDG had given them a hit at the very ﬁrst game of the ﬁnal. The game started with a well-executed
gank in the bot lane by EDG for the ﬁrst blood. Later, EDG took every single Drake and the Baron, and
ultimately destroyed the DK’s Nexus after 35 minutes.
But DK wouldn’t leave it unanswered. They maintained an advantage throughout the second game. Not
even the incredible Baron steal by EDG’s legendary jungler, Jiejie, could help the team.
The third game turned out to be a diﬃcult one. EDG seems to have control over more resources during
the ﬁrst 30 minutes. However, DK constantly killed every single dragon, and they ﬁnally took down the
Nexus with the Hand of Baron.
In the fourth game, EDG had rethought their approach and took higher precedence in the control over
dragons. The strategy had immediately taken eﬀect, and they won the game after 33 minutes.
All things came down to the last game of the ﬁnals. Initially, DK took up the ﬁrst dragon without much
resistance from EDG. Shortly after, EDG picked ﬁrst blood as DK took the Herald. Everything was fairly
even at that moment. The balance ﬁnally started to tip in EDG’s favor during a team ﬁght in the mid-
lane, with EDG killing DK’s midlaner Showmaker before they had a chance to respond. The ﬁght ﬁnally
ended up with four kills and one death for EDG. They snowballed their advantage and ﬁnally secured the
trophy.
The triumph of the Worlds 2021 made EDG the ﬁrst team from LPL to win both the Mid-Season
Invitational and the World Championship. You have just written a long string to celebrate this great
victory. How many occurrences of edgnb as a continuous substring are there in the long string? Please
write a program to count the number.
Input
The only line contains a nonempty string, which consists of no more than 200 000 lowercase Latin letters,
a to z.
Output
Output a line containing a single integer, indicating the number of occurrences of edgnb in the given
string.
Example
edgnb
standard input
standard output
1
Page 8 of 17
The 2021 ICPC Asia Shenyang Regional Contest
Northeastern University, November 21, 2021
Problem F. Encoded Strings I
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
512 megabytes
Tommy has just invented an interesting string encoding algorithm, which is described below.
• For every string S, we may deﬁne a character-mapping function FS, which maps every character
occurring in S to a lowercase letter, as below
FS(c) = chr(G(c, S))
where chr(i) is the (i + 1)-th lowercase Latin letter, and G(c, S) is the number of diﬀerent characters
after the last occurrence of c in S.
• To encode a string S by Tommy’s algorithm, replace every character c in S by FS(c) simultaneously.
For example, the encoded string of abc is cba, and the encoded string of cac is aba.
You are given a string of length n and then encode all the n nonempty preﬁxes. Your task is to ﬁnd
the encoded string that has the greatest lexicographical order among all the encoded strings.
Input
The ﬁrst line contains an integer n (1 ≤ n ≤ 1 000).
The second line contains a string of length n, which consists of only the ﬁrst 20 lowercase letters, a to t.
Output
Output the encoded string that has the greatest lexicographical order among all the encoded strings.
Examples
4
aacc
3
aca
Note
standard input
standard output
bbaa
ba
In the ﬁrst sample case, the four nonempty preﬁxes a, aa, aac and aacc will be encoded to a, aa, bba and
bbaa respectively, where bbaa has the greatest lexicographical order.
In the second sample case, the three nonempty preﬁxes a, ac and aca will be encoded to a, ba and aba
respectively, where ba has the greatest lexicographical order.
Page 9 of 17
The 2021 ICPC Asia Shenyang Regional Contest
Northeastern University, November 21, 2021
Problem G. Encoded Strings II
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
2 seconds
512 megabytes
Tommy has just invented an interesting string encoding algorithm, which is described below.
• For every string S, we may deﬁne a character-mapping function FS, which maps every character
occurring in S to a lowercase letter, as below
FS(c) = chr(G(c, S))
where chr(i) is the (i + 1)-th lowercase Latin letter, and G(c, S) is the number of diﬀerent characters
after the last occurrence of c in S.
• To encode a string S by Tommy’s algorithm, replace every character c in S by FS(c) simultaneously.
For example, the encoded string of abc is cba, and the encoded string of cac is aba.
You are given a string of length n and then encode all the 2n − 1 nonempty subsequences. Your task
is to ﬁnd the encoded string that has the greatest lexicographical order among all the encoded strings.
Input
The ﬁrst line contains an integer n (1 ≤ n ≤ 1 000).
The second line contains a string of length n, which consists of only the ﬁrst 20 lowercase letters, a to t.
Output
Output the encoded string that has the greatest lexicographical order among all the encoded strings.
Examples
4
aacc
4
acac
standard input
standard output
bbaa
bba
Page 10 of 17
The 2021 ICPC Asia Shenyang Regional Contest
Northeastern University, November 21, 2021
Problem H. Line Graph Matching
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
512 megabytes
In the mathematical discipline of graph theory, the line graph of a simple undirected weighted graph G is
another simple undirected weighted graph L(G) that represents the adjacency between every two edges
in G.
Precisely speaking, for an undirected weighted graph G without loops or multiple edges, its line graph
L(G) is an undirected weighted graph such that:
• Each vertex of L(G) represents an edge of G;
• Two vertices of L(G) are adjacent if and only if their corresponding edges share a common endpoint
in G, and the weight of such edge between this two vertices is the sum of the weights of their
corresponding edges.
A maximum weighted matching in a simple undirected weighted graph is deﬁned as a set of edges where
no two edges share a common vertex and the sum of the weights of the edges in the set is maximized.
Given a simple undirected weighted connected graph G, your task is to ﬁnd the sum of the weights of the
edges in the maximum weighted matching of L(G).
Input
The ﬁrst line contains two integers n (3 ≤ n ≤ 105) and m (n − 1 ≤ m ≤ min( n(n−1)
the number of vertices and edges in the given graph G.
Then follow m lines, the i-th of which contains three integers u, v (1 ≤ u, v ≤ n) and w (1 ≤ w ≤ 109),
indicating that the i-th edge in the graph G has a weight of w and connects the u-th and the v-th vertices.
It is guaranteed that the graph G is connected and contains no loops and no multiple edges.
, 2 × 105)), indicating
2
Output
Output a line containing a single integer, indicating the sum of the weights of the edges in the maximum
weighted matching of L(G).
Page 11 of 17
The 2021 ICPC Asia Shenyang Regional Contest
Northeastern University, November 21, 2021
Examples
standard input
standard output
5 6
1 2 1
1 3 2
1 4 3
4 3 4
4 5 5
2 5 6
6 5
1 2 4
2 3 1
3 4 3
4 5 2
5 6 5
5 5
1 2 1
2 3 2
3 4 3
4 5 4
5 1 5
21
12
14
Page 12 of 17
The 2021 ICPC Asia Shenyang Regional Contest
Northeastern University, November 21, 2021
Problem I. Linear Fractional Transformation
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
2 seconds
512 megabytes
The linear fractional transformations are the functions f (z) = az+b
the extended complex plane C ∪ {∞} onto itself.
Given f (z1) = w1, f (z2) = w2 and f (z3) = w3, where z1, z2 and z3 are pairwise distinct complex numbers
and w1, w2 and w3 are also pairwise distinct complex numbers, your task is to calculate f (z0) for a certain
complex number z0. It can be shown that the answer is always unique to the given contraints.
cz+d (a, b, c, d ∈ C, ad − bc (cid:54)= 0) mapping
Input
The input contains several test cases, and the ﬁrst line contains an integer T (1 ≤ T ≤ 105), indicating
the number of test cases.
To clarify the input format, we denote z0 = p0 +q0i, z1 = p1 +q1i, z2 = p2 +q2i, z3 = p3 +q3i, w1 = r1 +s1i,
w2 = r2 + s2i and w3 = r3 + s3i, where i is the imaginary unit that i2 = −1.
Then for each test case, the ﬁrst line contains four integers p1, q1, r1 and s1, the second contains four
integers p2, q2, r2 and s2, the third line contains four integers p3, q3, r3 and s3, and the fourth line contains
only two integers p0 and q0. It is guaranteed that all these integers are in the range [−100, 100] and the
answer f (z0) satisﬁes |f (z0)| < 106, where |z| = |p + qi| = (cid:112)p2 + q2 (p, q ∈ R) is the modulus of the
complex number z.
Output
For each test case, output a line containing two real numbers c0 and d0, indicating the real part and the
imaginary part of f (z0).
Your answer is acceptable if the absolute or relative errors of both the real part and the imaginary part
do not exceed 10−6. Formally speaking, suppose that your output is x and the jury’s answer is y, your
output is accepted if and only if
|x−y|
max(1,|y|) ≤ 10−6.
standard input
standard output
1.000000000000000 0.000000000000000
0.000000000000000 1.000000000000000
Example
2
-1 0 0 -1
0 1 -1 0
1 0 0 1
0 -1
-1 0 -1 0
0 1 0 -1
1 0 1 0
0 -1
Note
In the ﬁrst sample case we have f (z) = iz, and in the second sample case we have f (z) = 1/z.
Page 13 of 17
The 2021 ICPC Asia Shenyang Regional Contest
Northeastern University, November 21, 2021
Problem J. Luggage Lock
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
512 megabytes
Eileen has a big luggage and she would pick a lot of things in the luggage every time when A-SOUL goes
out for a show. However, if there are too many things in the luggage, the 4-digit password lock on the
luggage will be hard to rotate.
The state of lock is the four digits on the lock. In one step, she can choose consecutive digits to rotate up
by one simultaneously or down by one simultaneously. For example, she can rotate 0000 to 0111
or 0900 in one step because the rotated digits are consecutive, but she can’t rotate 0000 to 0101 in one
step. Since she has little strength, she wants to rotate the lock as few times as possible.
Now the lock is at state a0a1a2a3 and the password is b0b1b2b3. As a fan of A-SOUL, you are asked to
help Eileen ﬁnd out the optimal plan to unlock but you only need to tell Eileen how many times she has
to rotate.
Input
The ﬁrst line contains one integer T (1 ≤ T ≤ 105), denoting the numer of test cases.
Each of the test cases contains a line containing the initial state a0a1a2a3 and the target state b0b1b2b3.
Output
For each test case, output a line containing a single integer, denoting the minimum steps needed to unlock.
Example
6
1234 2345
1234 0123
1234 2267
1234 3401
1234 1344
1234 2468
standard input
standard output
1
1
4
5
1
4
Page 14 of 17
The 2021 ICPC Asia Shenyang Regional Contest
Northeastern University, November 21, 2021
Problem K. Matrix Operations
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
15 seconds
512 megabytes
Given an n × n matrix where each element ai,j (1 ≤ i, j ≤ n) in the matrix is 0 initailly, you are asked to
successively perform n groups of operations on the matrix.
For each group of operations, you are given six parameters x, y, z1, z2, z3 and z4 and need to do the
following operations in order:
1. Find the maximum element among ai,j (1 ≤ i < x, 1 ≤ j < y), denoted by w1;
2. Find the maximum element among ai,j (1 ≤ i < x, y ≤ j ≤ n), denoted by w2;
3. Find the maximum element among ai,j (x ≤ i ≤ n, 1 ≤ j < y), denoted by w3;
4. Find the maximum element among ai,j (x ≤ i ≤ n, y ≤ j ≤ n), denoted by w4;
5. Increase each element ai,j (1 ≤ i < x, 1 ≤ j < y) by z1;
6. Increase each element ai,j (1 ≤ i < x, y ≤ j ≤ n) by z2;
7. Increase each element ai,j (x ≤ i ≤ n, 1 ≤ j < y) by z3;
8. Increase each element ai,j (x ≤ i ≤ n, y ≤ j ≤ n) by z4.
After performing each group of operations, you need to output the values of w1, w2, w3 and w4.
Input
The ﬁrst line contains an integer n (2 ≤ n ≤ 105), indicating the number of rows as well as columns in
the matrix as well as the number of groups of operations.
Then follow n lines, each of which contains contains six integers x, y (1 < x, y ≤ n), z1, z2, z3 and z4
(1 ≤ z1, z2, z3, z4 ≤ 109), indicating the parameters of a group of operations as described above.
Output
For each operation, output a line containing four integers, indicating the values of w1, w2, w3 and w4.
Example
3
3 3 1 2 3 4
2 3 1 2 3 4
3 2 1 2 3 4
standard input
standard output
0 0 0 0
1 2 3 4
4 6 6 8
Page 15 of 17
The 2021 ICPC Asia Shenyang Regional Contest
Northeastern University, November 21, 2021
Problem L. Perfect Matchings
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
512 megabytes
AAA gets a complete graph of 2n vertices, where every pair of distinct vertices is connected by a unique
edge, as a birthday present. However, AAA thinks the complete graph is not that beautiful and he decides
to delete 2n − 1 edges that form a tree.
Now he wonders the number of diﬀerent perfect matchings in the remaining graph. Note that a perfect
matching is a set of n edges where no two edges share a common vertex. Since the answer may be very
large, you only need to output the answer modulo 998 244 353.
Input
The ﬁrst line contains a single integer n (2 ≤ n ≤ 2 000).
Each of the next 2n − 1 lines contains two integers u and v (1 ≤ u, v ≤ 2n), representing an edge deleted
from the complete graph. It is guaranteed that the given edges form a tree of 2n vertices.
Output
Output a line containing a single integer, representing the answer modulo 998 244 353.
standard input
standard output
1
5
Examples
2
1 2
1 3
3 4
3
1 2
2 3
3 4
4 5
5 6
Page 16 of 17
The 2021 ICPC Asia Shenyang Regional Contest
Northeastern University, November 21, 2021
Problem M. String Problem
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
2 seconds
512 megabytes
JB hates solving string problems. Therefore, when his friend Potato gives him a string problem to solve,
he immediately gives it to you and continues playing Genshin Impact, the greatest game in the world.
You are given a string and then for each nonempty preﬁx, you need to ﬁnd the largest substring in
lexicographical order and point out the leftmost occurrence of the largest substring.
Input
The only line contains a string S (1 ≤ |S| ≤ 106), which consists of lowercase Latin letters, a to z.
Output
Output |S| lines, the i-th of which contains two integers li and ri, indicating the leftmost occurrence of
the largest substring in the preﬁx of length i.
Examples
potato
pbpbppb
standard input
standard output
1 1
1 2
3 3
3 4
3 5
5 6
1 1
1 2
1 3
1 4
1 5
5 6
5 7
Page 17 of 17
