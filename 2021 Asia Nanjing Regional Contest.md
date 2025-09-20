The 2021
Asia Nanjing Regional Contest
Contest Session
December 4, 2021
Problem List
Oops, It's Yesterday Twice More
Puzzle in Inazuma
Klee in Solitary Confinement
Paimon Sorting
Paimon Segment Tree
Paimon Polygon
Paimon's Tree
Crystalfly
Cloud Retainer's Game
Xingqiu's Joke
Ancient Magic Circle in Teyvat
Secret of Tianqiu Valley
Windblume Festival
A
B
C
D
E
F
G
H
I
J
K
L
M
This problem set should contain 13 (thirteen) problems on 23 (twenty three) numbered pages.
Please inform a runner immediately if something is missing from your problem set.
Prepared by SUA Programming Contest Problem Setter Team.
https://sua.ac/
Hosted by
Problem Set Prepared by
It’s against the rules to open non-contest websites during the contest.
If you’re interested (which is our pleasure),
please scan the QR code only after the contest.
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
Problem A. Oops, It’s Yesterday Twice More
After the great success in 2018, 2019, and 2020, Nanjing University of Aeronautics and Astronautics
(NUAA) will host the International Collegiate Programming Contest (ICPC) Nanjing regional for the
fourth time.
Team Power of Two and team Three Hold Two won the champion for Tsinghua University in 2018
and 2019. In 2020, team Inverted Cross from Peking University won the champion. In 2021, there are
around 700 teams including the defending champion participating in the contest. We are so excited
to see who will win this year!
Although we can’t gather in Nanjing this time due to the pandemic, we should still be grateful for the
hard work done by all staﬀ and volunteers for this contest. Thank you all for your great contribution to
this contest!
In the 2018 contest, problem K, Kangaroo Puzzle, requires the contestants to construct an operation
sequence for the game:
The puzzle is a grid with n rows and m columns (1 ≤ n, m ≤ 20) and there are some (at least 2)
kangaroos standing in the puzzle. The player’s goal is to control them to get together. There are some
walls in some cells and the kangaroos cannot enter the cells with walls. The other cells are empty. The
kangaroos can move from an empty cell to an adjacent empty cell in four directions: up, down, left, and
right.
There is exactly one kangaroo in every empty cell in the beginning and the player can control the
kangaroos by pressing the button U, D, L, R on the keyboard. The kangaroos will move simultaneously
according to the button you press.
The contestant needs to construct an operating sequence of at most 5 × 104 steps consisting of U, D, L,
R only to achieve the goal.
In the 2020 contest, problem A, Ah, It’s Yesterday Once More, requires the contestants to construct
an input map to hack the following code of the problem described before:
#include **using namespace s t d ;
s t r i n g s = "UDLR" ;
int main ( )
{
sr an d ( time (NULL ) ) ;
for ( int i = 1 ;
return 0 ;
i <= 5 0 0 0 0 ;
}
i ++) p u t c h a r ( s [ rand ( ) % 4 ] ) ;
Now in the 2021 contest, Paimon prepares another version of the problem for you. You are given a grid
with n rows and n columns (2 ≤ n ≤ 500). All cells are empty and there is one kangaroo standing in each
cell.
Similarly, you can control the kangaroos by pressing the button U, D, L, R on the keyboard. The kangaroos
will move simultaneously according to the button you press. Speciﬁcally, for any kangaroo located in the
cell on the i-th row and the j-th column, indicated by (i, j):
1. Button U: it will move to (i − 1, j) if i > 1. Otherwise, it will stay in the same grid.
2. Button D: it will move to (i + 1, j) if i < n. Otherwise, it will stay in the same grid.
3. Button L: it will move to (i, j − 1) if j > 1. Otherwise, it will stay in the same grid.
Page 1 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
4. Button R: it will move to (i, j + 1) if j < n. Otherwise, it will stay in the same grid.
You need to construct an operating sequence consisting only of characters ‘U’, ‘D’, ‘L’, and ‘R’. After
applying it, you must make sure every kangaroo will gather at the speciﬁc cell (a, b). The length of the
operating sequence cannot exceed 3(n − 1).
Input
There is only one test case in each test ﬁle.
The ﬁrst and only line of the input contains three integers n, a, b (2 ≤ n ≤ 500, 1 ≤ a, b ≤ n) indicating
the size of the grid and the target cell.
Output
Output a string consisting only of characters ‘U’, ‘D’, ‘L’ and ‘R’ in one line. And its length mustn’t
exceed 3(n − 1). It can be proved that the answer always exists.
Examples
3 3 3
4 3 2
standard input
standard output
RRDD
DLDLDLUR
Page 2 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
Problem B. Puzzle in Inazuma
Every traveler knows that they’ll be rewarded with a treasure box after solving the puzzles in Inazuma,
but few know that these puzzles are designed by Yae Miko, the Guuji of the Grand Narukami Shrine, to
test whether the traveler is strong enough to save her friend Raiden Shogun and people of Inazuma.
Grand Narukami Shrine
After a traveler passes the test Yae will have to reset the puzzles to the initial state. But this time she
has some troubles and even doubts that whether some of them are already broken.
Yae’s puzzle can be considered as a weighted undirected complete graph G before resetting. We also
denote the initial state as another weighted undirected complete graph H. Both G and H have exactly n
vertices, and these vertices are labeled from 1 to n.
To reset graph G to H Yae can perform the following operation any number of times:
• First select four distinct vertices a, b, c, d and an integer x. Note that she can select a diﬀerent set
of a, b, c, d and x each time.
• Let (i, j) be the edge between vertices i and j. Increase the weight of (a, b), (a, c) and (a, d) by x
and also decrease the weight of (b, c), (b, d) and (c, d) by x.
Please help Yae determine whether she can change graph G to graph H. If yes you also shall tell her the
detailed steps.
Input
There is only one test case in each test ﬁle.
The ﬁrst line of the input contains an integer n (4 ≤ n ≤ 100) indicating the number of vertices in graph
G and H.
For the following (n − 1) lines, the i-th line contains (n − i) integers wi,i+1, wi,i+2, · · · , wi,n
(−100 ≤ wi,j ≤ 100) where wi,j indicates the weight of the edge connecting vertices i and j in graph G.
For
integers vi,i+1, vi,i+2, · · · , vi,n
the i-th line contains
(−100 ≤ vi,j ≤ 100) where vi,j indicates the weight of the edge connecting vertices i and j in graph
H.
the following (n − 1)
(n − i)
lines,
Output
If Yae cannot change G to H output “-1” (without quotes).
Page 3 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
Otherwise ﬁrst output an integer m (0 ≤ m ≤ 105) in one line indicating the number of operations Yae
needs.
For the following m lines, output ﬁve integers ai, bi, ci, di and xi in the i-th line separated by a space,
indicating that for the i-th operation Yae choose vertices ai, bi, ci, di and integer xi. Note that ai, bi, ci,
di must be distinct and −109 ≤ xi ≤ 109.
It can be proved that if graph G can be changed to graph H there exists a solution with no more than
105 operations.
Note that you don’t have to minimize m. If there are multiple solutions, output any of them.
Examples
standard input
standard output
4
0 1 1
0 0
1
1 0 0
1 1
0
4
3 3 3
0 0
0
0 0 0
3 3
3
5
-12 15 -12 1
37 14 7
7 9
-11
12 5 1 13
-1 -4 -7
-5 -9
18
1
2 1 3 4 1
1
1 2 3 4 -3
-1
Page 4 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
Problem C. Klee in Solitary Conﬁnement
Since the traveler comes, People in Monstadt suddenly raise great interest in computer programming and
algorithms, including Klee, the Spark Knight of the Knights of Favonius.
Source: Genshin Impact Oﬃcial
Being sent to solitary conﬁnement by Jean again, Klee decides to spend time learning the famous Mo’s
algorithm, which can compute with a time complexity of O(n1.5) for some range query problem without
modiﬁcations.
To check whether Klee has truly mastered the algorithm (or in fact making another bombs secretly),
Jean gives her a problem of an integer sequence a1, a2, · · · , an along with some queries [li, ri] requiring
. The mode number is the
her to ﬁnd the mode number in the contiguous subsequence ali, ali+1, · · · , ari
most common number (that is to say, the number which appears the maximum number of times) in the
subsequence.
With the help of Mo’s algorithm, Klee solves that problem without eﬀort, but another problem comes
into her mind. Given an integer sequence a1, a2, · · · , an of length n and an integer k, you can perform
the following operation at most once: Choose two integers l and r such that 1 ≤ l ≤ r ≤ n and add k
to every ai where l ≤ i ≤ r. Note that it is OK not to perform this operation. Compute the maximum
occurrence of the mode number of the whole sequence if you choose to perform (or not perform) the
operation optimally.
Input
There is only one test case in each test ﬁle.
The ﬁrst line of the input contains two integers n and k (1 ≤ n ≤ 106, −106 ≤ k ≤ 106) indicating the
length of the sequence and the additive number.
The second line of the input contains n integers a1, a2, · · · , an (−106 ≤ ai ≤ 106) indicating the original
sequence.
Output
Output one line containing one integer indicating the maximum occurrence of the mode number of the
whole sequence after performing (or not performing) the operation.
Page 5 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
Examples
standard input
standard output
5 2
2 2 4 4 4
7 1
3 2 3 2 2 2 3
7 1
2 3 2 3 2 3 3
9 -100
-1 -2 1 2 -1 -2 1 -2 1
Note
5
6
5
3
For the ﬁrst sample test case, choose l = 1 and r = 2 and we’ll result in the sequence {4, 4, 4, 4, 4}. The
mode number is obviously 4 which appears 5 times.
For the second sample test case, choose l = 4 and r = 6 and we’ll result in the sequence {3, 2, 3, 3, 3, 3, 3}.
The mode number is 3 which appears 6 times.
For the fourth sample test case, choose not to perform the operation. The mode number is 1 and −2
which both appear 3 times.
Page 6 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
Problem D. Paimon Sorting
Paimon just invents a new sorting algorithm which looks much like bubble sort, with a few diﬀerences. It
accepts a 1-indexed sequence A of length n and sorts it. Its pseudo-code is shown below.
Algorithm 1 The Sorting Algorithm
1: function Sort(A)
2:
for i ← 1 to n do
(cid:46) n is the number of elements in A
3:
4:
5:
6:
7:
for j ← 1 to n do
if ai < aj then
Swap ai and aj
end if
end for
end for
8:
9: end function
(cid:46) ai is the i-th element in A
If you don’t believe this piece of algorithm can sort a sequence it will also be your task to prove it. Anyway
here comes the question:
Given an integer sequence A = a1, a2, · · · , an of length n, for each of its preﬁx Ak of length k (that is, for
each 1 ≤ k ≤ n, consider the subsequence Ak = a1, a2, · · · , ak), count the number of swaps performed if
we call SORT(Ak).
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains an integer n (1 ≤ n ≤ 105) indicating the length of the sequence.
The second line contains n integers a1, a2, · · · , an (1 ≤ ai ≤ n) indicating the given sequence.
It’s guaranteed that the sum of n of all test cases will not exceed 106.
Output
For each test case output one line containing n integers s1, s2, · · · , sn separated by a space, where si is
the number of swaps performed if we call SORT(Ai).
Please, DO NOT output extra spaces at the end of each line or your solution may be considered incorrect!
Example
3
5
2 3 2 1 5
3
1 2 3
1
1
standard input
standard output
0 2 3 5 7
0 2 4
0
Page 7 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
Problem E. Paimon Segment Tree
Paimon just learns the persistent segment tree and decides to practice immediately. Therefore, Lumine
gives her an easy problem to start:
Given a sequence a1, a2, · · · , an of length n, Lumine will apply m modiﬁcations to the sequence. In the
i-th modiﬁcation, indicated by three integers li, ri (1 ≤ li ≤ ri ≤ n) and xi, Lumine will change ak to
(ak + xi) for all li ≤ k ≤ ri.
Let ai,t be the value of ai just after the t-th operation. This way we can keep track of all historial versions
of ai. Note that ai,t might be the same as ai,t−1 if it hasn’t been modiﬁed in the t-th modiﬁcation. For
completeness we also deﬁne ai,0 as the initial value of ai.
After all modiﬁcations have been applied, Lumine will give Paimon q queries about the sum of squares
among the historical values. The k-th query is indicated by four integers lk, rk, xk and yk and requires
Paimon to calculate
rk(cid:88)
yk(cid:88)
i=lk
j=xk
a2
i,j
Please help Paimon compute the result for all queries. As the answer might be very large, please output
the answer modulo 109 + 7.
Input
There is only one test case in each test ﬁle.
The ﬁrst line of the input contains three integers n, m and q (1 ≤ n, m, q ≤ 5 × 104) indicating the length
of the sequence, the number of modiﬁcations and the number of queries.
The second line contains n integers a1, a2, · · · , an (|ai| < 109 + 7) indicating the initial sequence.
For the following m lines, the i-th line contains three integers li, ri and xi (1 ≤ li ≤ ri ≤ n, |xi| < 109 + 7)
indicating the i-th modiﬁcation.
For the following q lines, the i-th line contains four integers li, ri, xi and yi (1 ≤ li ≤ ri ≤ n,
0 ≤ xi ≤ yi ≤ m) indicating the i-th query.
Output
For each query output one line containing one integer indicating the answer modulo 109 + 7.
Examples
3 1 1
8 1 6
2 3 2
2 2 0 0
4 3 3
2 3 2 2
1 1 6
1 3 3
1 3 6
2 2 2 3
1 4 1 3
4 4 2 3
standard input
standard output
1
180
825
8
Page 8 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
Problem F. Paimon Polygon
Paimon just puts (n + 1) distinct points on the plane, one of which is a special point O = (0, 0), and
denote the group of remaining points as S.
We call a point set U strict convex set, if and only if |U| ≥ 3 and all the points from U lie exactly on the
convex hull built from U, with no three points lying on the same line.
You should divide S into two sets A and B so that:
• A ∩ B = ∅.
• A ∪ B = S.
• |A| ≥ 2, |B| ≥ 2.
• The point set A ∪ {O} is a strict convex set, and denote its convex hull as CA∪{O}.
• The point set B ∪ {O} is a strict convex set, and denote its convex hull as CB∪{O}.
• The outlines(edges) of CA∪{O} and CB∪{O} only intersect at point O. That is, only one point O
satisﬁes that it lies both on the outlines of CA∪{O} and CB∪{O}.
Please help Paimon to maximize the sum of the perimeters of these two convex hulls. That is, ﬁnd a valid
division A and B which maximizes (L(CA∪{O}) + L(CB∪{O})), where L(polygon) means the perimeter of
that polygon.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains one integer n (4 ≤ n ≤ 5 × 105) indicating the number of points in S.
For the following n lines, the i-th line contains two integers xi and yi (−109 ≤ xi, yi ≤ 109, (xi, yi) (cid:54)= (0, 0))
indicating the location of the i-th point in S.
It’s guaranteed that the points given in the same test case are pairwise diﬀerent. However, there may be
three points lying on the same line.
It’s also guaranteed that the sum of n of all test cases will not exceed 106.
Output
For each test case output one line containing a number indicating the maximum total perimeter. If there
does not exist a valid division output “0” (without quotes) instead.
Your answer will be accepted if the relative or absolute error is less than 10−6.
Page 9 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
standard input
standard output
17.2111025509
36.6326947621
0.0000000000
Example
3
4
0 3
3 0
2 3
3 2
5
4 0
5 -5
-4 -2
1 -2
-5 -2
4
0 1
1 0
0 2
1 1
Note
A valid division (left) and an invalid division (right) of the ﬁrst sample test case are shown below.
Page 10 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
Problem G. Paimon’s Tree
Paimon has found a tree with (n + 1) initially white vertices in her left pocket and decides to play with
it. A tree with (n + 1) nodes is an undirected connected graph with n edges.
Paimon will give you an integer sequence a1, a2, · · · , an of length n. We ﬁrst need to select a vertex in the
tree and paint it black. Then we perform the following operation n times.
During the i-th operation, we select a white vertex xi which is directly connected with a black vertex yi
by an edge, set the weight of that edge to ai and also paint xi in black. After these n operations we get
a tree whose edges are all weighted.
What’s the maximum length of the diameter of the weighted tree if we select the vertices optimally? The
diameter of a weighted tree is the longest simple path in that tree. The length of a simple path is the sum
of the weights of all edges in that path.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T (1 ≤ T ≤ 5×103) indicating
the number of test cases. For each test case:
The ﬁrst line contains an integer n (1 ≤ n ≤ 150) indicating the length of the sequence.
The second line contains n integers a1, a2, · · · , an (1 ≤ ai ≤ 109) indicating the sequence.
For the following n lines, the i-th line contains two integers ui and vi (1 ≤ ui, vi ≤ n + 1) indicating that
there is an edge connecting vertex ui and vi in the tree.
It’s guaranteed that there is at most 10 test cases satisfying n > 20.
Output
For each test case output one line containing one integer indicating the maximum length of the diameter
of the tree.
standard input
standard output
16
1000000000
Example
2
5
1 7 3 5 4
1 3
2 3
3 4
4 5
4 6
1
1000000000
1 2
Note
For the ﬁrst sample test case, we select the vertices in the order of 1, 3, 4, 5, 2, 6, resulting in the weighted
tree of the following image. It’s obvious that the longest simple path is of length 16.
Page 11 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
Problem H. Crystalﬂy
Paimon is catching crystalﬂies on a tree, which are a special kind of butterﬂies in Teyvat. A tree is a
connected graph consisting of n vertices and (n − 1) undirected edges.
Pixiv ID: 93964680
There are initially ai crystalﬂies on the i-th vertex. When Paimon reaches a vertex, she can catch all
the remaining crystalﬂies on the vertex immediately. However, the crystalﬂies are timid. When Paimon
reaches a vertex, all the crystalﬂies on the adjacent vertices will be disturbed. For the i-th vertex, if the
crystalﬂies on the vertex are disturbed for the ﬁrst time at the beginning of the t(cid:48)-th second, they will
disappear at the end of the (t(cid:48) + ti)-th second.
At the beginning of the 0-th second, Paimon reaches vertex 1 and stays there before the beginning of the
1-st second. Then at the beginning of each following second, she can choose one of the two operations:
• Move to one of the adjacent vertices of her current vertex and stay there before the beginning of
the next second (if the crystalﬂies in the destination will disappear at the end of that second she
can still catch them).
• Stay still in her current vertex before the beginning of the next second.
Calculate the maximum number of crystalﬂies Paimon can catch in 1010101010
seconds.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains an integer n (1 ≤ n ≤ 105) indicating the number of vertices.
The second line contains n integers a1, a2, · · · , an (1 ≤ ai ≤ 109) where ai is the number of crystalﬂies on
the i-th vertex.
The third line contains n integers t1, t2, · · · , tn (1 ≤ ti ≤ 3) where ti is the time before the crystalﬂies on
the i-th vertex disappear after disturbed.
For the next (n − 1) lines, the i-th line contains two integers ui and vi (1 ≤ ui, vi ≤ n) indicating an edge
connecting vertices ui and vi in the tree.
It’s guaranteed that the sum of n of all the test cases will not exceed 106.
Page 12 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
Output
For each test case output one line containing one integer indicating the maximum number of crystalﬂies
Paimon can catch.
Example
standard input
standard output
10101
10111
2
5
1 10 100 1000 10000
1 2 1 1 1
1 2
1 3
2 4
2 5
5
1 10 100 1000 10000
1 3 1 1 1
1 2
1 3
2 4
2 5
Note
For the ﬁrst sample test case, follow the strategy below.
• During the 0-th second
– Paimon arrives at vertex 1;
– Paimon catches 1 crystalﬂy;
– Crystalﬂies in vertices 2 and 3 are disturbed.
• During the 1-st second
– Paimon arrives at vertex 3;
– Paimon catches 100 crystalﬂies.
• During the 2-nd second
– Paimon arrives at vertex 1;
– Crystalﬂies in vertex 2 disappears.
• During the 3-rd second
– Paimon arrives at vertex 2;
– Crystalﬂies in vertices 4 and 5 are disturbed.
• During the 4-th second
– Paimon arrives at vertex 5;
– Paimon catches 10000 crystalﬂies;
– Crystalﬂies in vertex 4 disappears.
For the second sample test case, the optimal strategy is the same with the ﬁrst sample test case. Crystalﬂies
in vertex 2 are scheduled to disappear at the end of the 3-rd (instead of the 2-nd) second, allowing Paimon
to catch them.
Page 13 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
Problem I. Cloud Retainer’s Game
Cloud Retainer, the builder of the Dwelling in the clouds above Qingyun Peak, is very interested in
mechanics. Although there is more than one month away from the Lantern Rite Festival in Liyue, she has
already started the design of a gaming event for it.
Cloud Retainer and the Traveler
i).
i, y(cid:48)
The game is mainly about releasing pinballs to get a score as high as possible. It is played on the 2-
dimensional plane with two horizontal straight lines y = 0 and y = H. Between the two lines, there are n
tiny wooden boards and m coins, both can be regarded as single points. The i-th wooden board is located
at (xi, yi) while the i-th coin is located at (x(cid:48)
A pinball is released from (10−9, 10−9) by the player. Let −→v = (vx, vy) be the velocity of the ball (that is
to say, if the ball is currently located at (x, y) it will move to (x + vx(cid:15), y + vy(cid:15)) after (cid:15) seconds). Initially
−→v = (1, 1).
When the ball hits a wooden board or one of the two horizontal straight lines, vy will be negated (that
is, vy becomes −vy) while vx remains unchanged. If the ball hits a coin, the player’s score is increased by
1 and the velocity of the ball remains unchanged.
To gain a higher score, the player can choose to remove any number of wooden boards before the pinball
is released. It is also OK not to remove any wooden board. Cloud Retainer wants you to help her estimate
the diﬃculty by computing the maximum score the player can get after 1010101010
strategy?
seconds under the best
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains one integer H (2 ≤ H ≤ 109).
The second line contains one integer n (1 ≤ n ≤ 105) indicating the number of wooden boards.
For the following n lines, the i-th line contains two integers xi and yi (1 ≤ xi ≤ 109, 1 ≤ yi < H)
indicating a wooden board located at (xi, yi).
The following line contains one integer m (1 ≤ m ≤ 105) indicating the number of coins.
Page 14 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
For the following m lines, the i-th line contains two integers x(cid:48)
i
indicating a coin located at (x(cid:48)
i, y(cid:48)
It’s guaranteed that the given (n + m) points in the same test case will be distinct. It’s also guaranteed
that neither the sum of n nor the sum of m of all test cases will exceed 5 × 105.
i ≤ 109, 1 ≤ y(cid:48)
i < H)
(1 ≤ x(cid:48)
and y(cid:48)
i
i).
Output
For each test case output one line containing one integer indicating the maximum score the player can
get after removing some (or not removing any) wooden boards.
standard input
standard output
3
3
Example
2
4
3
1 1
2 2
6 2
4
3 1
3 3
5 1
7 3
3
1
4 2
3
1 1
6 2
9 1
Note
The two sample test cases are shown below. Solid diamonds represent the remaining wooden boards, while
hollow diamonds represent the removed wooden boards and round dots represent the coins.
Sample test case No. 1
Sample test case No. 2
Page 15 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
Problem J. Xingqiu’s Joke
Once again, Xingqiu hides Chongyun’s ice cream into a box with a strange lock. Liyue’s summer has been
always very hot and Chongyun suﬀers more because of his excessive yang (positive) energy, so he needs
that ice cream desperately.
Pixiv ID: 86787400
There are two integers a and b on the lock. Chongyun can perform the following three types of operations
any number of times:
• Minus 1 from both a and b;
• Plus 1 to both a and b;
• Divide both a and b by one of their common prime factor (that is to say, divide them by a prime
g where a and b are both divisible by g).
The box will be unlocked if either a or b or both become 1. To help Chongyun gets the ice cream back as
quickly as possible, please tell him the minimum number of operations needed to unlock the box.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T (1 ≤ T ≤ 300) indicating
the number of test cases. For each test case:
The ﬁrst and only line contains two integers a and b (1 ≤ a, b ≤ 109, a (cid:54)= b).
Output
For each test case output one line containing one integer indicating the minimum number of operations
to make a or b or both equal 1.
Page 16 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
Example
5
4 7
9 8
32 84
11 35
2 1
Note
standard input
standard output
2
7
5
4
0
For the ﬁrst sample test case, the optimal way is (4, 7) → (3, 6) → (1, 2).
For the second sample test case, the optimal way is to apply the ﬁrst type of operation 7 times.
For the third sample test case, the optimal way is (32, 84) → (16, 42) → (15, 41) → (14, 40) → (13, 39) → (1, 3).
For the fourth sample test case, the optimal way is (11, 35) → (12, 36) → (6, 18) → (2, 6) → (1, 3).
Page 17 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
Problem K. Ancient Magic Circle in Teyvat
Astrologist Mona Megistus discovers an ancient magic circle in Teyvat recently.
Pixiv ID: 89228733
The magic circle looks like a complete graph with n vertices, where m edges are colored red and other
edges are colored blue. Note that a complete graph is a simple undirected graph in which every pair of
distinct vertices is connected by a unique edge.
Mona realizes that if she chooses four diﬀerent vertices such that the six edges between these four vertices
are of the same color, she will get a key from the magic circle. If the color is red, she will get a red key,
and if the color is blue, she will get a blue key.
Base on the information written in the ancient books Mona has read, the magic power of the ancient
magic circle is the absolute diﬀerence between the number of red keys and the number of the number of
blue keys she can get from the magic circle.
Mona needs your help badly, since calculating the magic power of the magic circle is really a tough job.
Input
There is only one test case in each test ﬁle.
The ﬁrst line of the input contains two integers n and m (4 ≤ n ≤ 105, 0 ≤ m ≤ min( n(n−1)
indicating the number of vertices and the number of edges colored red of the ancient magic circle.
2
, 2 × 105))
For the following m lines, the i-th line contains two integers ui and vi (ui < vi) indicating a red edge
connecting vertices ui and vi. It is guaranteed that each edge appears at most once.
Output
Output one line containing one integer indicating the magic power of the ancient magic circle.
Page 18 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
standard input
standard output
3
Example
7 6
1 2
1 3
1 4
2 3
2 4
3 4
Note
For the sample case, there is only one red key (1, 2, 3, 4) and there are four blue keys (1, 5, 6, 7), (2, 5, 6, 7),
(3, 5, 6, 7) and (4, 5, 6, 7) in the ancient magic circle, thus the magic power of the magic circle is |1−4| = 3.
Page 19 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
Problem L. Secret of Tianqiu Valley
In the north tower of Tianqiu Valley’s ruins, there are some ﬂame torch puzzles and Lumine the traveler
is facing the last and the hardest one.
Source: Genshin Impact Oﬃcial
There are n torches in a circle and some torches have been ignited initially. The i-th and the (i mod n+1)-
th are adjacent for all 1 ≤ i ≤ n.
To solve the puzzle, all the torches should be ignited. In each move, Lumine can ignite an extinguished
torch, and the status of the adjacent torches will be reversed aﬀected by the supernatural. That is, each
of the adjacent torches will be ignited if it is currently extinguished, or be extinguished if it is currently
ignited.
Time is money, Lumine wants to solve the puzzle in 2n moves or determine that the puzzle is unsolvable.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line of the input contains an integer n (3 ≤ n ≤ 105) indicating the number of torches in the
circle.
The second line contains a binary string s1s2 · · · sn of length n (si ∈ {‘0’, ‘1’}). If si = ‘0’ the i-th torch is
extinguished initially; If si = ‘1’ the i-th torch is ignited initially. It is guaranteed that not all the torches
have been ignited initially.
It is also guaranteed that the sum of n of all test cases will not exceed 106.
Output
If the puzzle is unsolvable, output “0” (without quotes).
Otherwise, output an integer k (1 ≤ k ≤ 2n) in the ﬁrst line indicating the number of moves Lumine
needs to solve the puzzle. Then output a line containing k integers t1, t2, · · · , tk separated by a space,
where ti indicating that Lumine will ignite the ti-th torch in the i-th move. If there are multiple answers
print any of them.
Please, DO NOT output extra spaces at the end of each line or your solution may be considered incorrect!
Page 20 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
standard input
standard output
7
2 5 1 2 3 4 2
0
Example
2
5
00000
3
001
Note
For the ﬁrst sample test case, the status of the torch will change like this: 00000 → 11100 → 01111 →
10110 → 01010 → 00100 → 00011 → 11111.
Page 21 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
Problem M. Windblume Festival
The Windblume Festival in Mondstadt is coming! People are preparing windblumes for Barbatos and for
those they love and adore. The Windblume Festival is also an opportunity to improve the relationships
people have.
Source: Genshin Impact Oﬃcial
During the festival, a famous game will be played every year, invented by Jean, the Acting Grand Master
of the Knights of Favonius. In the game, n players numbered from 1 to n stand in a circle, each holding
an integer with them. Each turn, one player will be removed. The game will end when there is only one
player left.
For each turn, let k be the number of players remaining and ai be the integer player i holds. Two adjacent
players, x and (x mod k + 1) are selected and player (x mod k + 1) is removed from the game. Player x’s
integer will then change from ax to (ax − ax mod k+1). Player y in this turn will become player (y − 1) in
the next turn for all x < y ≤ k, though the integer they hold will not change.
Jean wants to know the maximum possible integer held by the last remaining player in the game by
selecting the players in each round optimally.
Input
There are multiple test cases. The ﬁrst line of the input contains one integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains one integer n (1 ≤ n ≤ 106) indicating the initial number of players.
The next line contains n integers ai (−109 ≤ ai ≤ 109) where ai is the integer held by player i at the
beginning.
It is guaranteed that the sum of n of all test cases will not exceed 106.
Output
For each test case output one line containing one integer indicating the maximum possible integer.
Page 22 of 23
The 2021 ICPC Asia Nanjing Regional Contest
2021/12/04
Example
standard input
standard output
10
713
746
779
0
5
4
1 -3 2 -4
11
91 66 73 71 32 83 72 79 84 33 93
12
91 66 73 71 32 83 72 79 84 33 33 93
13
91 66 73 71 32 83 72 79 84 33 33 33 93
1
0
Note
For the ﬁrst sample test case follow the strategy shown below, where the underlined integers are the
integers held by the players selected in each turn.
{1, −3, 2, −4} (select x = 4) → {−3, 2, −5} (select x = 2) → {−3, 7} (select x = 2) → {10}.
Page 23 of 23**