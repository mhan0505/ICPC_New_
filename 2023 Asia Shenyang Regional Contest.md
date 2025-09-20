The 2023 ICPC Asia Shenyang Regional Contest
Northeastern University, Shenyang, China, Sunday, November 12, 2023
Problem A. Intro: Dawn of a New Era
Input ﬁle:
Output ﬁle:
standard input
standard output
Dear friends from across China, welcome to Shenyang! As the problem setters, along with the entire
staﬀ, we are deeply honored to have all of you here to enjoy a well-prepared event and witness the ninth
consecutive year that Northeastern University (NEU) has hosted the ICPC Shenyang Regional Contest.
The past years have been challenging for most individuals. Human society underwent the COVID-19
pandemic, yet we fought against it and triumphed. Humanity continues to be tested when it seems like
the Night Howlers have eroded some people’s minds. And for the lovely university where we are currently
situated, it has just successfully concluded its centennial celebration, turning over a new page for the
next century. So, those are what inspired us to name this intro problem. We sincerely hope one can strive
constantly for dreams rather than being willing to become the tears of the times. We also hope one can
heal the world with new-age technologies, not to steer our civilization to a sunset!
As an integral part of Northeastern University’s centennial celebration, the drone display utilized various
colors to illuminate the night sky, creating pieces of stunning aerial artwork. In the intro problem, you
are going to meet with a seemingly NP-hard task related to it.
Drone Display by Northeastern University
Suppose that there are n scenes in the drone display. The palette of each scene can be described by a set
of integers identifying diﬀerent colors, and we say the main color of a scene is the color with the largest
integer in its palette.
The drone operator intends to arrange the orders of the scenes. For each pair of adjacent scenes after
the reordering, if the main color of the previous scene is one of the colors present in the palette of the
following scene, a transition will be contributed. Can you help construct an arrangement of scenes such
that the number of transitions is maximized?
More formally, let Si be the set of integers which describes the palette of the i-th scene. You need
(f) is maximized among all
to construct a permutation p1, p2, . . . , pn such that (cid:80)n−1
i=1
the permutations of length n, where fimax{Spi} ∈ Spi+1
and 0 when
max{Spi} /∈ Spi+1
Recall that a permutation of length n is a sequence of n integers in which every integer from 1 to n
appears exactly once.
fimax{Spi} ∈ Spi+1
(f) is 1 when max{Spi} ∈ Spi+1
.
Input
The ﬁrst line contains an integer n (2 ≤ n ≤ 105), denoting the number of scenes in the drone display.
In the i-th of the next n lines, an integer mi (mi ≥ 1) comes ﬁrst, denoting the number of colors in
Page 1 of 20
The 2023 ICPC Asia Shenyang Regional Contest
Northeastern University, Shenyang, China, Sunday, November 12, 2023
the palette of the i-th scene. Then mi distinct integers ai,1, ai,2, . . . , ai,mi
identifying a color in the palette.
(0 ≤ ai,j ≤ 109) follow, each
It is guaranteed that the sum of mi over i = 1, 2, . . . , n does not exceed 2 × 105.
Output
In the ﬁrst line, output an integer indicating the maximum attainable number of transitions among all
arrangements of scenes.
In the second line, output a permutation p1, p2, . . . , pn denoting that the pi-th scene is played during the
i-th period of time in chronological order. Your construction should maximize the number of transitions.
If there are multiple arrangements of scenes that maximize the number of transitions, you may choose
any to output its corresponding permutation.
standard input
standard output
3
4 2 3 1 5
0
1 2 3
Examples
5
3 1 2 4
2 2 3
2 1 3
1 2
2 4 5
3
1 1
1 2
1 3
Note
In the ﬁrst sample case, scene 4 to scene 2, scene 2 to scene 3, scene 1 to scene 5 can all contribute a
transition.
In the second sample case, no scenes share the common color. Thus, any permutation of length 3 will be
acceptable.
Page 2 of 20
The 2023 ICPC Asia Shenyang Regional Contest
Northeastern University, Shenyang, China, Sunday, November 12, 2023
Problem B. Turning Permutation
Input ﬁle:
Output ﬁle:
standard input
standard output
A permutation of length n is a sequence of n integers in which every integer from 1 to n appears exactly
once. For a permutation p1, p2, . . . , pn of length n, let qi denote the position where i appears, i.e., pqi = i.
If for every i = 2, 3, . . . , n − 1 we have (qi − qi−1)(qi − qi+1) > 0, then the permutation p1, p2, . . . , pn is
called a turning permutation.
Now given n and k, you need to ﬁnd the k-th lexicographically smallest turning permutation of length n,
or report that the number of turning permutations of length n is less than k.
To determine which of the two permutations of length n is lexicographically smaller, we compare their
ﬁrst elements. If they are equal, we compare the second, and so on. If we have two diﬀerent permutations
x and y of length n, then x is lexicographically smaller if xi < yi, where i is the ﬁrst index at which the
permutations x and y diﬀer.
Input
The only line contains two integers n (3 ≤ n ≤ 50) and k (1 ≤ k ≤ 1018), denoting the length of the
permutation and the ranking position of the desired turning permutation in the lexicographically sorted
list of all the turning permutations of length n, respectively.
Output
If the number of turning permutations of length n is less than k, output −1 in one line. Otherwise, output
the k-th lexicographically smallest turning permutation of length n in one line.
Examples
3 2
3 5
4 6
4 11
Note
standard input
standard output
2 1 3
-1
3 1 2 4
-1
There are a total of 4 turning permutations of length 3, arranged in lexicographically ascending order:
[1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2]. Therefore, for the ﬁrst sample case, the 2nd lexicographically smallest
turning permutation is [2, 1, 3], and for the second sample case, the answer is −1.
There are a total of 10 turning permutations of length 4, arranged in lexicographically ascending order:
[1, 3, 2, 4], [1, 3, 4, 2], [2, 1, 4, 3], [2, 4, 1, 3], [2, 4, 3, 1], [3, 1, 2, 4], [3, 1, 4, 2], [3, 4, 1, 2], [4, 2, 1, 3], [4, 2, 3, 1].
Therefore, for the third sample case, the 6th lexicographically smallest turning permutation is [3, 1, 2, 4],
and for the fourth sample case, the answer is −1.
Page 3 of 20
The 2023 ICPC Asia Shenyang Regional Contest
Northeastern University, Shenyang, China, Sunday, November 12, 2023
Problem C. Swiss Stage
Input ﬁle:
Output ﬁle:
standard input
standard output
After ﬁve years, the League of Legends World Championship (Worlds) returns to South Korea. This
pinnacle event of the LoL esports season is scheduled to take place from October to November in the
Land of the Morning Calm.
Worlds 2023 brings forth an exciting new format, featuring the Swiss Stage, along with new qualiﬁcation
paths for teams.
The Swiss Stage of Worlds 2023
(Credit: Riot Games)
In the Swiss Stage of Worlds 2023, there are 5 rounds in total for the 16 participating teams. In each
round, the teams will be paired based on each team’s win-loss record, where the teams with the same
number of wins and losses will play each other. Rounds related to advancement and elimination, i.e.,
rounds for the teams accumulating two wins or two losses, will adopt the best-of-three rule, where the
team who ﬁrst defeats the other team in two out of three games wins the round, and the other loses (If
one team defeats the other team consecutively in the ﬁrst game and the second game, there will be no
need for the third game). Other rounds will adopt the best-of-one rule, where the team who defeats the
other team in the only game wins the round, and the other loses. The teams accumulating three wins
advance to the next stage, while those accumulating three losses bid farewell to the tournament.
Now team HCG has x wins and y losses, and you, the coach of team HCG, would like to know the
minimum number of additional games that team HCG needs to play to advance to the next stage.
Input
The only line contains two integers x and y (0 ≤ x, y ≤ 2), denoting the current number of wins and
losses of team HCG.
Output
Output a single integer, denoting the minimum number of additional games that team HCG needs to play
to advance to the next stage.
Page 4 of 20
The 2023 ICPC Asia Shenyang Regional Contest
Northeastern University, Shenyang, China, Sunday, November 12, 2023
standard input
standard output
4
4
Examples
0 1
1 2
Note
In the ﬁrst sample case, team HCG can win two rounds with the best-of-one rule and one round with the
best-of-three rule to advance, with at least 4 additional games.
In the second sample case, team HCG must win two rounds with the best-of-three rule consecutively to
advance, with at least 4 additional games.
Page 5 of 20
The 2023 ICPC Asia Shenyang Regional Contest
Northeastern University, Shenyang, China, Sunday, November 12, 2023
Problem D. Dark LaTeX vs. Light LaTeX
Input ﬁle:
Output ﬁle:
standard input
standard output
In the not-so-distant future, LaTeX, the venerable typesetting system that had been a staple of academia
and publishing for decades, found itself evolving into a couple of derivatives — “Dark LaTeX” and “Light
LaTeX”. These derivatives primarily optimized the appearance from diﬀerent angles to adapt to screenless
display technology.
For compatibility trial, the LaTeX lab has obtained two non-empty strings containing only lowercase
English letters through analysis — the Dark LaTeX string S = s1s2 · · · s|S| and the Light LaTeX string
T = t1t2 · · · t|T |, where |S| denotes the length of S, and |T | denotes the length of T . An integer
quadruple (p, q, u, v) is considered transferrable if and only if 1 ≤ p ≤ q ≤ |S|, 1 ≤ u ≤ v ≤ |T |,
and spsp+1 · · · sqtutu+1 · · · tv is a square string.
Your task is to help the lab ﬁnd out the number of transferrable quadruples.
Recall that a square string is a string of even length in which the ﬁrst half is identical to the second half.
For example, “aaaa” and “abcabc” are square strings, while “aaa” and “abcabd” are not.
Input
The input consists of two lines, where the ﬁrst line contains the Dark LaTeX string S, and the second
line contains the Light LaTeX string T .
It is guaranteed that both S and T consist only of lowercase English letters and their lengths do not
exceed 5 000.
Output
Output an integer in one line, indicating the number of transferrable quadruples.
Examples
abab
ab
abab
abaaab
Note
standard input
standard output
8
29
In the ﬁrst sample case, the transferrable quadruples are (1, 1, 1, 1), (1, 2, 1, 2), (1, 3, 2, 2), (2, 2, 2, 2),
(2, 4, 1, 1), (3, 3, 1, 1), (3, 4, 1, 2), (4, 4, 2, 2).
Page 6 of 20
The 2023 ICPC Asia Shenyang Regional Contest
Northeastern University, Shenyang, China, Sunday, November 12, 2023
Problem E. Sheep Eat Wolves
Input ﬁle:
Output ﬁle:
standard input
standard output
Farmer John has x sheep and one day, y wolves came to the river where he was herding the sheep.
For safety reasons, Farmer John wants to immediately transport all x sheep back to his house on the
other side of the river. There is a boat on the riverbank that Farmer John can use to transport up to
p animals with him at a time. Farmer John can only use this boat to transport animals back and forth
between the two riverbanks.
However, if there is a group of animals that are not under Farmer John’s supervision, and this group
includes both wolves and sheep, and the number of wolves is strictly greater than the number of sheep
plus q, the wolves will eat the sheep. A group of animals can be under Farmer John’s supervision if and
only if they are on the boat or on the same side of the river as Farmer John.
Now Farmer John wants to know the minimum number of trips required to safely transport all the sheep
back to his house on the other side of the river, or determine if it is impossible.
Input
The only line contains four integers, x (1 ≤ x ≤ 100) denoting the number of sheep, y (1 ≤ y ≤ 100)
denoting the number of wolves, p (1 ≤ p ≤ 100) denoting the maximum number of animals that can
be transported in one trip with Farmer John, and q (0 ≤ q ≤ 100) denoting the threshold at which the
wolves will eat the sheep when the number of wolves in a group not under Farmer John’s supervision is
strictly greater than the number of sheep plus q.
Output
Output a line containing a single integer, indicating the minimum number of trips required to safely
transport all x sheep back to Farmer John’s house on the other side of the river. If it is impossible to
safely transport all x sheep back home, output −1 in one line.
Examples
4 4 3 1
3 5 2 0
2 5 1 1
Note
standard input
standard output
3
5
-1
Figure: One possible solution for the ﬁrst sample case
Page 7 of 20
The 2023 ICPC Asia Shenyang Regional Contest
Northeastern University, Shenyang, China, Sunday, November 12, 2023
Problem F. Ursa Minor
Input ﬁle:
Output ﬁle:
standard input
standard output
Pixel Art: Ambition, Sulfox, and Charles
Sulfox the fennec fox celebrated his 20th birthday with great joy as he received a special gift — a pixel
game named World Rebuilder. In this game, he plays the role of an interstellar explorer who journeys
toward Polaris, the brightest star in the constellation Ursa Minor, and terraforms planets along the way.
A game level can be determined by a target sequence a1, a2, . . . , an and a tool sequence b1, b2, . . . , bm. At
the beginning of this level, there are n (the length of the target sequence) continents with initial altitudes
of 0, arranged circularly around the equator of the planet where Sulfox landed.
The “Batch Edit” tool allows Sulfox to modify the altitudes of the continents simultaneously. Whenever he
uses it, he should ﬁrstly select a number k from the tool sequence and choose an arbitrary real number
x. Then, he can select exactly k consecutive continents and add x to each of their altitudes. The level
is cleared when the altitudes of the n continents, starting from some continent in some direction, are
a1, a2, . . . , an in order.
Figure: How to adjust the altitudes with the “Batch Edit” tool
(The selected continents are highlighted)
In fact, the level designer for this game is quite a lazy guy, for he generated each level by selecting
a contiguous subsequence from a global target sequence A1, A2, . . . , AN and a global tool sequence
B1, B2, . . . , BM respectively. What’s worse, he didn’t even bother to check whether each level is possible
to clear, leaving Sulfox stuck at some levels marked as “easy”!
Luckily, as a video game, it certainly has multiple version updates to ﬁx bugs (or maybe introduce new
bugs, who knows?). Now given the global target sequence A1, A2, . . . , AN and the global tool sequence
B1, B2, . . . , BM in the initial version, you need to handle Q events of two kinds:
• Game Update: Change the value of Ap to v in a new version.
• Level Query: Query if Sulfox can clear the level determined by target sequence Al, Al+1, . . . , Ar and
tool sequence Bs, Bs+1, . . . , Bt in the latest version if he can use the tool any number of times.
Page 8 of 20
The 2023 ICPC Asia Shenyang Regional Contest
Northeastern University, Shenyang, China, Sunday, November 12, 2023
Input
The ﬁrst line contains three integers N , M , and Q (1 ≤ N, M, Q ≤ 2 × 105), denoting the length of the
global target sequence, the length of the global tool sequence, and the number of events, respectively.
The second line contains N integers A1, A2, . . . , AN (0 ≤ Ai ≤ 109), denoting the global target sequence
in the initial version.
The third line contains M integers B1, B2, . . . , BM (1 ≤ Bi ≤ N ), denoting the global tool sequence.
Then, each of the next Q lines contains an event in one of the following two formats:
• U p v (1 ≤ p ≤ N , 0 ≤ v ≤ 109), denoting an update that changes the value of Ap to v in a new
version.
• Q l r s t (1 ≤ l ≤ r ≤ N , 1 ≤ s ≤ t ≤ M ), denoting a query of if Sulfox can clear the level
determined by target sequence Al, Al+1, . . . , Ar and tool sequence Bs, Bs+1, . . . , Bt in the latest
version. It is guaranteed that each value of Bs, Bs+1, . . . , Bt does not exceed r − l + 1.
Output
For each query, output “Yes” in one line if Sulfox can clear the level determined by the given target
sequence and the given tool sequence in the latest version, or otherwise, output “No” in one line.
standard input
standard output
Yes
No
No
Yes
Example
6 4 5
1 1 4 5 1 4
3 3 2 4
Q 1 5 1 2
Q 2 5 3 4
U 5 2
Q 1 6 1 2
Q 2 5 3 4
Page 9 of 20
The 2023 ICPC Asia Shenyang Regional Contest
Northeastern University, Shenyang, China, Sunday, November 12, 2023
Problem G. Military Maneuver
Input ﬁle:
Output ﬁle:
standard input
standard output
A military maneuver is going on a two-dimensional Cartesian plane, and n enemy targets are hiding
somewhere on the battleﬁeld, whose locations are known to our headquarters.
Our headquarters will airdrop a beacon in a rectangular region with sides parallel to the coordinate axes
uniformly at random to expose all the enemy targets to our troops on the battleﬁeld so that our troops
can surround all the enemy targets. The bottom-left corner of the region is at coordinate (xl, yl) while
the top-right corner is at coordinate (xr, yr).
After being dropped, the beacon will ﬁrstly receive two parameters r and R that satisfy 0 ≤ r ≤ R from
our headquarters, then scan an annulus region, that is, the region lying between two concentric circles,
where the radius of the inner circle is r and that of the outer circle is R, and ﬁnally mark those enemy
targets hiding in the scanned region (including the boundary).
However, the beacon can only scan a unit area in a unit of time, and the commander would like to know
the expected minimum time for the beacon to scan the designated annulus region so that it can mark all
the enemy targets.
Input
The ﬁrst line contains four integers xl, yl, xr, and yr (−10 000 ≤ xl, yl, xr, yr ≤ 10 000, xl < xr, yl < yr),
denoting the coordinates of the bottom-left and the top-right corners of the rectangular region where the
beacon will be dropped.
The second line contains a single integer n (2 ≤ n ≤ 2 000), denoting the number of enemy targets on the
battleﬁeld.
Each of the following n lines contains two integers x and y (−10 000 ≤ x, y ≤ 10 000), denoting an enemy
target located at coordinate (x, y).
It is guaranteed that no two enemy targets share the same locations.
Output
Output a single real number, indicating the expected minimum time for the beacon to scan the designated
annulus region.
Your answer is acceptable if its absolute or relative error does not exceed 10−6. Formally speaking, suppose
that your output is a and the jury’s answer is b, your output is accepted if and only if
max(1,|b|) ≤ 10−6.
|a−b|
standard input
standard output
8.377580409572781970
37.699111843077518863
Examples
0 0 2 2
2
3 1
1 3
0 0 2 2
2
5 1
1 3
Note
In the ﬁrst sample case, if the beacon is dropped to (0.5, 1.5), the minimum time as well as the minimum
area of the feasible annulus region is 4π. The expected minimum time when the beacon dropped in the
Page 10 of 20
The 2023 ICPC Asia Shenyang Regional Contest
Northeastern University, Shenyang, China, Sunday, November 12, 2023
rectangular region uniformly at random is 3
8 π.
Figure: The feasible annulus region for the beacon at (0.5, 1.5)
Page 11 of 20
The 2023 ICPC Asia Shenyang Regional Contest
Northeastern University, Shenyang, China, Sunday, November 12, 2023
Problem H. Line Graph Sequence
Input ﬁle:
Output ﬁle:
standard input
standard output
In the mathematical discipline of graph theory, the line graph of a simple undirected graph G is another
simple undirected graph L(G) that represents the adjacency between every two edges in G.
Precisely speaking, for an undirected graph G without self-loops or multiple edges, its line graph L(G) is
a graph such that
• each vertex of L(G) represents an edge of G; and
• two vertices of L(G) are adjacent if and only if their corresponding edges share a common endpoint
in G.
Figure: Generation of the Line Graph
Given a simple undirected graph G, you need to ﬁnd the minimum number of vertices among all the
graphs in sequence L0(G), L1(G), . . . , Lk−1(G), where L0(G) = G and Lt(G) = L(Lt−1(G)) for each
positive integer t.
Input
The input contains several test cases, and the ﬁrst line contains a single integer T (1 ≤ T ≤ 105), denoting
the number of test cases.
For each test case:
The ﬁrst line contains three integers n (1 ≤ n ≤ 105), m (0 ≤ m ≤ min
)), and k
(1 ≤ k ≤ 105), denoting the number of vertices and edges in graph G and the length of the line graph
sequence.
(cid:16) n(n−1)
2
, 105(cid:17)
Then m lines follow, each of which contains two integers u and v (1 ≤ u, v ≤ n), denoting an undirected
edge connecting the u-th and the v-th vertices in graph G. It is guaranteed that graph G contains no
self-loops or multiple edges.
It is guaranteed that the total number of vertices and edges in all test cases do not exceed 105 respectively.
Output
For each test case, output a line containing a single integer, indicating the minimum number of vertices
among all the graphs in the sequence L0(G), L1(G), . . . , Lk−1(G).
Page 12 of 20
The 2023 ICPC Asia Shenyang Regional Contest
Northeastern University, Shenyang, China, Sunday, November 12, 2023
standard input
standard output
5
4
3
0
Example
4
5 5 3
1 2
1 3
1 4
2 5
4 5
5 4 3
1 2
1 3
1 4
1 5
5 4 3
1 2
2 3
3 4
4 5
5 0 3
Page 13 of 20
The 2023 ICPC Asia Shenyang Regional Contest
Northeastern University, Shenyang, China, Sunday, November 12, 2023
Problem I. Three Rectangles
Input ﬁle:
Output ﬁle:
standard input
standard output
A rectangular board with sides parallel to the coordinate axes lies on a two-dimensional plane. The
bottom-left corner of the region is at coordinate (0, 0) while the top-right corner is at coordinate (H, W ).
Given three rectangular cards, you need to put these three cards fully inside the board to cover the whole
board and ﬁnd the number of diﬀerent placements. Here the cards should not be rotated or ﬂipped, the
sides of each card should be parallel to the coordinate axes, and the corners of each card should have
integral coordinates.
Two placements are considered diﬀerent if and only if there exists a card with diﬀerent locations in the
two placements. Since the answer may be large, output it modulo 109 + 7.
Input
The input contains several test cases, and the ﬁrst line contains a single integer T (1 ≤ T ≤ 105), denoting
the number of test cases.
For each test case:
The ﬁrst line contains two integers H and W (1 ≤ H, W ≤ 109), denoting the height and the width of
the rectangular board.
Then three lines follow, the i-th of which contains two integers hi (1 ≤ hi ≤ H) and wi (1 ≤ wi ≤ W ),
denoting the height and the width of the i-th rectangular card.
Output
For each test case, output a line containing a single integer, indicating the number of diﬀerent placements
that satisfy the conditions, modulo 109 + 7.
Page 14 of 20
The 2023 ICPC Asia Shenyang Regional Contest
Northeastern University, Shenyang, China, Sunday, November 12, 2023
Examples
standard input
standard output
5
2 2
1 1
1 1
1 1
2 2
1 1
1 2
1 2
2 2
1 1
1 2
2 1
2 2
1 2
1 2
1 2
2 2
1 2
1 2
2 1
4
1 3
1 1
1 2
1 3
1 4
1 1
1 2
1 3
1 5
1 1
1 2
1 3
1 6
1 1
1 2
1 3
1
1000000000 1000000000
1 1
1 1
1000000000 1000000000
0
8
4
6
4
6
12
14
6
2401
Page 15 of 20
The 2023 ICPC Asia Shenyang Regional Contest
Northeastern University, Shenyang, China, Sunday, November 12, 2023
Problem J. Graft and Transplant
Input ﬁle:
Output ﬁle:
standard input
standard output
Alice and Bob have a tree with n vertices numbered from 1 to n, and they want to play a game on this
tree to determine the only winner. They decide to perform the following operation alternately, with Alice
going ﬁrst. In each operation, they can choose two adjacent vertices u and v, and make all the undirected
edges connecting u, except the one connecting u and v, reconnect to v instead of u. In short, each edge
(u, w) where w (cid:54)= v changes to (v, w) after the operation.
Figure: The “Graft and Transplant” Operation
However, they soon realize that such an operation will probably result in a game that never ends, so they
add an extra rule that the two trees before and after an operation must not be isomorphic. More formally,
let V (S) be the set of vertices in a tree S and V (T ) be the set of vertices in a tree T . Tree S and tree
T are isomorphic if there exists a bijection f : V (S) → V (T ) such that for all pairs of vertices (u, v) in
V (S), u and v are connected by an edge in S if and only if vertices f (u) and f (v) are connected by an
edge in T . Namely, f (s) = t implies vertex s in S corresponds to vertex t in T .
In this scenario, when one player cannot perform any valid operations, the other player will win the game.
Assuming both Alice and Bob are clever enough and will adopt the best strategy to win or prevent the
opponent from winning if one is unable to win, you need to predict the winner.
Input
The ﬁrst line contains an integer n (2 ≤ n ≤ 50), denoting the number of vertices in the tree.
Then n−1 lines follow, each of which contains two integers u and v (1 ≤ u, v ≤ n), denoting an undirected
edge connecting vertices u and v. It is guaranteed that the given edges form a tree.
Output
Output “Alice” if Alice will win the game, “Bob” if Bob will win the game, or “Draw” if the game under
the extra rule will still never end if both of them perform their operations optimally.
Examples
4
1 2
2 3
3 4
4
1 2
1 3
1 4
standard input
standard output
Alice
Bob
Page 16 of 20
The 2023 ICPC Asia Shenyang Regional Contest
Northeastern University, Shenyang, China, Sunday, November 12, 2023
Problem K. Maximum Rating
Input ﬁle:
Output ﬁle:
standard input
standard output
A rating system, usually used in sports, games, and competitive programming platforms, is a method to
rank the skill level of their players or users in relatively impartial ways. The rating of an individual is the
numerical evaluation of competitive performance, which is directly comparable even at diﬀerent times.
Sulfox is an ICPC contestant who has participated in n AtForces rounds, where the rating change for
the i-th round is ai. The initial rating and maximum rating are both 0. After each round, the rating is
increased by the rating change for that round. If the rating at that point is strictly greater than the
current maximum rating, the maximum rating will be updated to the current rating.
Now Sulfox has hacked into AtForces’ back-end database, which enables him to arrange these n rounds in
any order. He wonders how many values of k exist satisfying that there is at least an arrangement of the
n rounds that updates the maximum rating exactly k times. Additionally, he wants to know the result
each time after some updates that modify the rating change for one of the n rounds.
Input
The ﬁrst line contains two integers n and q (1 ≤ n, q ≤ 2 × 105), denoting the number of AtForces rounds
and the number of updates respectively.
The second line contains n integers a1, a2, . . . , an (−109 ≤ ai ≤ 109), denoting the rating changes for each
round.
Then q lines follow, each containing two integers x (1 ≤ x ≤ n) and v (−109 ≤ v ≤ 109), denoting an
update that modiﬁes the rating change for the x-th round to v.
Output
After each update, output a line containing an integer, representing the number of k satisfying that there
exists at least an arrangement of the n rounds where the maximum rating is updated exactly k times.
Example
3 5
1 2 3
3 4
2 -2
1 -3
3 1
2 1
standard input
standard output
1
2
2
2
3
Note
In the sample case:
• After the ﬁrst update, the rating changes for each round are [1, 2, 4], and the maximum rating can
only be updated 3 times.
• After the second update, the rating changes for each round are [1, −2, 4], and the maximum rating
can be updated 1 or 2 times.
• After the third update, the rating changes for each round are [−3, −2, 4], and the maximum rating
can be updated 0 or 1 times.
• After the fourth update, the rating changes for each round are [−3, −2, 1], and the maximum rating
can be updated 0 or 1 times.
• After the ﬁfth update, the rating changes for each round are [−3, 1, 1], and the maximum rating can
be updated 0, 1, or 2 times.
Page 17 of 20
The 2023 ICPC Asia Shenyang Regional Contest
Northeastern University, Shenyang, China, Sunday, November 12, 2023
Problem L. Rook Detection
Input ﬁle:
Output ﬁle:
standard input
standard output
This is an interactive problem.
Consider an n×n chessboard, where its rows are numbered 1 to n from top to bottom, and its columns are
numbered 1 to n from left to right. The square on the x-th row and the y-th column is denoted as (x, y)
and is either empty or occupied by a neutral rook. According to the rules of chess, a rook can move any
number of squares along a row or column in one step but cannot leap over other pieces. In this scenario,
the control area of a rook consists of the square it occupies and the squares it can reach in one step.
Figure 1: The control area of the rook at (3,4)
A square is considered “controlled ” if and only if it belongs to one or more control areas. The known
information is that all squares are controlled initially, so clearly, there are at least n rooks on the
chessboard. Whether each square is empty or occupied by a rook, however, is unknown to you. Your
task is to locate at least n of the hidden rooks by making no more than (cid:100)log2 n(cid:101) + 2 queries.
In each query, you need to split the chessboard into two tiers by determining which squares should comprise
the upper tier and which the lower tier. The rooks are only allowed to move within the tier to which they
belong, and they can leap over gaps but cannot leap over other pieces in the same tier. The deﬁnitions of
control areas and controlled squares do not change. As a response, the interactor will inform you whether
each square is controlled after the splitting. Then, the chessboard will return to the initial state.
Figure 2: Split the T-shaped upper tier out of the chessboard
You may assume that the locations of all the rooks are ﬁxed in advance. Note again that it is not necessary
to ﬁnd all the rooks when the actual number of rooks is greater than n.
Interaction Protocol
The ﬁrst line contains an integer T (1 ≤ T ≤ 104), denoting the number of test cases.
The ﬁrst line of each test case contains an integer n (3 ≤ n ≤ 500), denoting the size of the chessboard.
It is guaranteed that the number of test cases that n ≥ 10 does not exceed 5.
Page 18 of 20
The 2023 ICPC Asia Shenyang Regional Contest
Northeastern University, Shenyang, China, Sunday, November 12, 2023
To initiate an interaction behavior, you should ﬁrstly print a character opt (opt ∈ { ‘ ?’ , ‘ !’ }) in one line
and then print an n × n binary matrix (in n lines, each containing a binary string). After printing the
binary matrix, do not forget to ﬂush the output. To do this, use fflush(stdout) or cout.flush() in
C++, System.out.flush() in Java, or stdout.flush() in Python.
opt = ‘ ?’ represents making a query. If the character in the x-th row and y-th column of your binary
matrix is ‘1’, the square (x, y) will comprise the upper tier, or otherwise, it will comprise the lower tier.
The interactor will return an integer code (code ∈ {0, 1}) in one line. If code = 1, you will get Wrong
Answer because you made more than (cid:100)log2 n(cid:101) + 2 queries. If code = 0, you will then receive another n × n
binary matrix from the interactor. If the character in the x-th row and y-th column of the received binary
matrix is ‘1’, the square (x, y) is controlled after the splitting, or otherwise, it is uncontrolled.
opt = ‘ !’ represents answering the locations. If the character in the x-th row and y-th column of your
binary matrix is ‘1’, the square (x, y) is occupied by a rook in your judgment, or otherwise, whether it
is empty or occupied by a rook will not aﬀect the veriﬁcation of your answer. The interactor will return
an integer code (code ∈ {0, 1}) in one line. If code = 1, you will get Wrong Answer because your answer
failed to match the actual locations of the rooks or you did not ﬁnd enough rooks. If code = 0, you will
enter the next test case if the current test case is not the last one.
If you attempt to print opt that is neither ‘ ?’ nor ‘ !’, or if your binary matrix is badly formatted, such
as some of the n rows has a length other than n or contains a character that is neither ‘0’ nor ‘1’, the
interactor will return code = −1 and you will get Wrong Answer as well.
Please terminate your program immediately when you receive some code other than 0 to avoid any
unexpected verdicts.
Example
standard input
standard output
1
3
0
110
111
111
0
111
111
101
0
Note
?
101
000
101
?
111
100
100
!
010
001
100
The blank lines in the sample case are added for readability. In your output, extra spaces or blank lines
will be ignored.
Page 19 of 20
The 2023 ICPC Asia Shenyang Regional Contest
Northeastern University, Shenyang, China, Sunday, November 12, 2023
Problem M. Outro: True Love Waits
standard input
standard output
Input ﬁle:
Output ﬁle:
People often harbor various interpretations of life. Some navigate it smoothly, discovering its meaning at
the loftiest peaks, while some encounter misfortune time and time again, lamenting the ﬂeeting nature of
life akin to the falling of snow, yet burning it to ﬁght for better situations.
Regardless, life is intricate and ﬁlled with worthwhile things to explore. For programmers like you, it is
reasonable to conceptualize life as touring an inﬁnite graph — a graph consisting of an inﬁnite number
of vertices and edges, to be precise. Its vertices, indicating all possibilities of life, are numbered starting
from 0, and for every unordered pair of vertex u and vertex v, if the binary representations of u, v diﬀer
by exactly one bit which is the w-th bit from low to high, then there exists an undirected edge between
them with weight w. For example, the undirected edge (2, 6) with weight 3 exists in the graph because
2 = (10)2, 6 = (110)2, where the third bit is the only bit diﬀerent, but the edge (5, 6) does not exist
because 5 = (101)2, 6 = (110)2, where there are two bits diﬀerent between the binary representations.
Initially, you stand on vertex s, and you believe that true love, not necessarily being a certain person,
should inhabit on vertex t. Then you begin the tour to seek true love in life from dawn to dusk. Every
moment, you feel unsatisﬁed with the vertex you are currently on and decide to let go of it. Therefore,
among all the edges connecting to this vertex, you choose the one with minimum weight, move through
it to the other vertex, and permanently cut this edge from the graph (Uh, it seems like swearing never
to come back). Since the tour is endless and the faith in true love is boundless, you become interested in
when you will reach vertex t for the k-th time (Particularly, the initial state is regarded as the ﬁrst time
you reach vertex s). Find out the number of edges you will cut along the tour, modulo 109 + 7, or report
it’s impossible to reach vertex t for the k-th time.
Input
The input contains several test cases, and the ﬁrst line contains a single integer T (1 ≤ T ≤ 105), denoting
the number of test cases.
For each test case, the only line contains three integers s, t, k (0 ≤ s, t < 2106, 1 ≤ k ≤ 109), where s, t are
given in binary representation without any extra leading zeros, and k is given in decimal representation.
It is guaranteed that the sum of the lengths of binary representations over all test cases does not exceed
107.
Output
For each test case, if it’s impossible to reach vertex t for the k-th time, output −1 in one line. Otherwise,
output the number of edges you will cut in one line, modulo 109 + 7.
Example
4
1 10 1
1 10 2
100 0 2
11 11 3
standard input
standard output
2
-1
9
20
Note
In the ﬁrst test case, you will reach vertex 2 for the ﬁrst time by trail 1 w=1−−−→ 0 w=2−−−→ 2, so there will be 2
edges cut. Also starting from vertex 1, it can be proved that once you let go of vertex 2 when you reach
it for the ﬁrst time, you will really never come back forever. Thus, the answer for the second test case is
−1.
Page 20 of 20
