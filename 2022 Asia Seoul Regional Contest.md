2022 ACM ICPC Asia Regional - Seoul
Problem Set
Please check that you have 12 problems that are spanned across 25 pages in total (including this
page).
A. Card Game
B. Castle Design
C. Empty Quadrilaterals
D. Folding Stick
E. Forbidden Turns
F. Frog Jump
G. Linear Regression
H. Longest Substring
I. Palindrome Type
J. Parentheses Tree
K. Shuffle Game
L. Two Choreographies
(3 pages)
(2 pages)
(2 pages)
(2 pages)
(2 pages)
(2 pages)
(2 pages)
(2 pages)
(1 page)
(2 pages)
(2 pages)
(2 pages)
ICPC 2022 Asia Regional – Seoul
2022 ACM ICPC Asia Regional - Seoul
Problem A
Card Game
Time Limit: 1.0 Seconds
Alice and Bob play a game of taking turns removing cards from the grid board. At the beginning of the game,
sized grid board, and each card is painted in one of three colors: red,
there is one card in each cell of the
black, or green. In the grid, the position of the upper-left cell is indicated by
, and the position of the lower-
𝑁𝑁 × 𝑀𝑀
right cell is indicated by
.
(1,1)
Alice and Bob choose one of the cards placed on the grid, and then remove the cards according to the rules
below.
(𝑁𝑁, 𝑀𝑀)



If the color of the chosen card is red, all 'connected cards' placed on a diagonal with a slope of 1 based
on it are removed.
If the color of the chosen card is blue, all 'connected cards' placed on a diagonal with a slope of -1
based on it are removed.
If the color of the chose card is green, all 'connected cards' placed on the diagonal in both directions
based on it are removed.
'Connected cards' to the chosen card are consecutively adjacent cards along a diagonal with a slope of 1 or -1
including the chosen card.
For example, when the current board situation during the game is as in Figure A.1, let the chosen card be a red
. As shown in Figure A.1, 'connected cards' placed on the diagonal line with a slope of 1
card placed at
refer to the cards placed in the oval circle, which should be removed. That is, cards placed in the cells on the
are 'connected cards'.
movement path while moving diagonally in both directions from the position
However, while moving in both directions along the diagonal at the chosen cell
, if it encounters a grid
boundary or a blank cell, the movement stops.
(4,3)
(4,3)
(4,3)
Figure A.1. An example to illustrate connected cards to the red card at
Similarly, when the current board situation during the game is as shown in Figure A.2, let the chosen card be
. As shown in Figure A.2, 'connected cards' placed on the diagonal line with a slope
the blue card placed at
of -1 refer to the cards placed in the oval circle, which should be removed.
(𝟒𝟒, 𝟑𝟑)
(3,5)
ICPC 2022 Asia Regional – Seoul Problem A: Card Game
Figure A.2. An example to illustrate connected cards to the blue card at
Figure A.3 shows the cards to be removed when the chosen card is green card placed at
(𝟑𝟑, 𝟓𝟓)
.
(4,5)
Figure A.3. An example to illustrate connected cards to the green card at
Alice and Bob alternately choose a card from the grid, and according to the color of the chosen card, remove
the 'connected cards' according to the rules described above. Whoever removes the last card wins the game.
That is, the player who cannot remove any card because there are no cards to choose from on the grid loses the
game. Both Alice and Bob have a good understanding of the strategy of how to win the game and do their best
to win.
(𝟒𝟒, 𝟓𝟓)
Given the size of the grid board and the information on color of the cards placed on the board, write a program
to determine whether Alice can win when she starts the game.
Input
Your program is to read from standard input. The input starts with a line containing two integers,
and
(
), where
-th line contains a string of length
is the number of rows and
lines, the
𝑁𝑁, 𝑀𝑀 ≤ 25
grid. Every character in the string is either ‘R’, ‘B’, or ‘G’, which stands for red, blue, or green, respectively.
𝑖𝑖
, which represents the colors of the
cards in the
1 ≤
𝑀𝑀
𝑁𝑁
-th row in the
𝑁𝑁
𝑁𝑁
𝑀𝑀
𝑀𝑀
𝑀𝑀
𝑖𝑖
is the number of columns of the grid. In the following
Output
Your program is to write to standard output. Print exactly one line. The line should contain an upper-case letter:
either ‘W’ if Alice wins or ‘L’ if Alice loses.
The following shows sample input and output for three test cases.
Sample Input 1
1 3
BBB
Output for the Sample Input 1
W
ICPC 2022 Asia Regional – Seoul Problem A: Card Game
Sample Input 2
2 3
BBG
RGR
Sample Input 3
2 2
GG
GG
Output for the Sample Input 2
W
Output for the Sample Input 3
L
ICPC 2022 Asia Regional – Seoul Problem A: Card Game
2022 ACM ICPC Asia Regional - Seoul
Problem B
Castle Design
Time Limit: 1.0 Seconds
The ICPC kingdom has decided to build a new castle. The boundary of the castle is designed as a rectilinear
polygon with edges parallel to the
-axis. To minimize the damage exposed by the enemy
attack, the kingdom wants to minimize the perimeter of the rectilinear polygon. Let us go into more detail.
𝑦𝑦
-axis or to the
𝑥𝑥
𝑃𝑃
of
vertices with integer coordinates realizes a turn sequence
of two
A rectilinear polygon
such that the turns at vertices of
letters L and R if there is a counterclockwise traverse along the boundary of
; the left turn at a convex vertex corresponds to L
, encountered during the traverse, form the turn sequence
and the right turn at a reflex vertex corresponds to R. For example, the rectilinear polygon in Figure B.1(a)
𝑃𝑃
realizes the turn sequence
LLRLLRLLRLRLLR of length
that a turn sequence can have infinitely many realizations of rectilinear polygons in the integral plane.
RLLRLLLRRLLRLRLL of length 16. Another turn sequence
can be realized by rectilinear polygons in Figure B.1(b) and B.1(c). Note
𝑆𝑆 =
of length
𝑃𝑃
𝑛𝑛
𝑛𝑛
𝑆𝑆
𝑆𝑆
𝑆𝑆 =
14
A polygon is simple if there are no two edges that intersect except at the end vertices of adjacent edges. A
polygon is monotone to an axis if its intersection with a line orthogonal to the axis is at most one segment. The
-monotone if it
-monotone if it is monotone to both
monotone polygon is called
-monotone
is monotone to the one axis but not to the other axis. For example, the polygon in Figure B.1(a) is
because it is monotone to only one axis, the
-
-axis, while the polygons in Figure B.1(b) and B.1(c) are
monotone. A turn sequence is also said to be
-monotone if any simple rectilinear polygon realizing the turn
𝑥𝑥
-monotone where
sequence is
𝑡𝑡
-axis and the
-axis, and
𝑦𝑦
2
2
1
1
𝑥𝑥
.
𝑡𝑡
𝑡𝑡 = 1, 2
Figure B.1 (a) A simple
-monotone rectilinear polygon realizing an
-monotone turn sequence
RLLRLLLRRLLRLRLL (starting from the marked vertex). (b) A simple
polygon realizing a
vertex). (c) The
-monotone rectilinear
1
-monotone turn sequence LLRLLRLLRLRLLR (starting from the marked
-monotone rectilinear polygon with the minimum perimeter for the turn
2
2
sequence in (b).
1
2
The perimeter of a rectilinear polygon is the sum of the length of its edges. The perimeter of the polygon in
Figure B.1(b) is
as
in Figure B.1(c).
, but this is not minimum for LLRLLRLLRLRLLR. Its minimum perimeter should be
18
Given a
of simple
𝑡𝑡
-monotone turn sequence of
turns for
, write a program to compute the minimum perimeter
-monotone rectilinear polygons that realize the input
-monotone turn sequence.
𝑛𝑛
𝑡𝑡 = 1, 2
16
𝑡𝑡
𝑡𝑡
ICPC 2022 Asia Regional – Seoul Problem B: Castle Design
Input
Your program is to read from standard input. The input is one line containing a string of
uppercase letters L and R that is a
-monotone turn sequence, where
and
turns of two
.
𝑛𝑛
𝑡𝑡+3
𝑡𝑡
𝑡𝑡 = 1, 2
4 ≤ 𝑛𝑛 ≤ 10
Output
Your program is to write to standard output. Print exactly one line. The line should contain the positive integer
that is the minimum perimeter of simple
-monotone
turn sequence for
-monotone rectilinear polygons that realize the input
.
𝑡𝑡
𝑡𝑡
𝑡𝑡 = 1, 2
The following shows sample input and output for four test cases.
Sample Input 1
LLRLLRLLRLRLLR
Sample Input 2
RLLRLLLRRLLRLRLL
Sample Input 3
LLRRLLLLRRLL
Sample Input 4
RLLRLLRLLRLL
Output for the Sample Input 1
16
Output for the Sample Input 2
20
Output for the Sample Input 3
16
Output for the Sample Input 4
12
ICPC 2022 Asia Regional – Seoul Problem B: Castle Design
2022 ACM ICPC Asia Regional - Seoul
Problem C
Empty Quadrilaterals
Time Limit: 2.0 Seconds
A quadrilateral is a polygon with exactly four distinct corners and four distinct sides, without any crossing
points in the plane, no three of which are
between its sides. In this problem, you are given a set
and
collinear, and asked to count the number of all quadrilaterals whose corners are members of the set
whose interior contains no other points in
of
𝑃𝑃
𝑛𝑛
.
𝑃𝑃
𝑃𝑃
consists of five points as shown in the left of the figure above. There are nine
For example, assume that
distinct quadrilaterals in total whose corners are members of
in its interior, as in the right of the figure above. Therefore, there are exactly eight quadrilaterals satisfying the
𝑃𝑃
condition and your program must print out 8 as the correct answer.
, while only one of them contains a point of
𝑃𝑃
𝑃𝑃
Input
Your program is to read from standard input. The input starts with a line containing an integer
(
), where
denotes the number of points in the set
. In the following
integers, ranging from
300
that are collinear.
𝑛𝑛
9
−10
to
9
10
, representing the coordinates of a point in
𝑃𝑃
𝑛𝑛
𝑃𝑃
lines, each line consists of two
1 ≤ 𝑛𝑛 ≤
. There are no three points in
𝑛𝑛
𝑃𝑃
Output
Your program is to write to standard output. Print exactly one line consisting of a single integer that represents
and whose interior contains no other
the number of quadrilaterals whose corners are members of the set
points in
.
𝑃𝑃
𝑃𝑃
The following shows sample input and output for three test cases.
Sample Input 1
5
0 0
2 4
6 2
6 -2
7 3
ICPC 2022 Asia Regional –Seoul Problem C: Empty Quadrilaterals
Output for the Sample Input 1
8
Output for the Sample Input 2
3
Output for the Sample Input 3
170
Sample Input 2
4
0 0
10 0
5 10
3 2
Sample Input 3
10
10 10
1 0
4 8
-1 -4
-7 -4
-3 2
5 -10
-10 -5
1 1
5 -3
ICPC 2022 Asia Regional –Seoul Problem C: Empty Quadrilaterals
2022 ACM ICPC Asia Regional - Seoul
Problem D
Folding Stick
Time Limit: 0.4 Seconds
There is a folding stick made up of
segments of positive length. The segments are connected by hinges
(stretchable strings), allowing the segments to be folded 180 degrees at each hinge. The wrapping length is
said to be the length of the folded stick after the stick is folded at hinges one or more. Depending on the
folding strategy, the wrapping length may be different.
𝑛𝑛
You are to find the minimum wrapping length under the condition that the stick is folded in the following way:
First, place the segments of the stick along a horizontal line. Then, fold the stick clockwise from left to right.
During folding, the segment attached to the left side of each hinge rotates 180 degrees clockwise or not at all.
For example, the figure below shows a four-segment stick with a sum of segment lengths of 10. In the figure,
the lengths of the segments are 3, 2, 2, and 3 from left to right, and the hinges are marked with , , .
In this example, the stick cannot be folded at both hinges  and . This is because if the stick is folded at
hinge  and then at hinge , the segment with length 3 passing over the hinge  will be broken. If it is
folded only at hinge , the wrapping length is 5. If it is folded at hinges  and  in order, the wrapping
length is 4 as shown in the figure below.
Given a sequence of segments lengths of a folding stick, write a program to output the minimum wrapping
length of the stick.
Input
Your program is to read from standard input. The input starts with a line containing an integer,
(
positive integers
is the number of segments of a folding stick. The next line contains
2 ≤ 𝑛𝑛 ≤
which represent a sequence of lengths of segments from the leftmost one to rightmost one of the stick. Each
100,000
segment length is no more than
), where
𝑛𝑛
𝑛𝑛
𝑛𝑛
.
20,000
Output
Your program is to write to standard output. Print exactly one line. The line should contain the positive integer
representing the minimum wrapping length.
ICPC 2022 Asia Regional – Seoul Problem D: Folding Stick
The following shows sample input and output for three test cases.
Sample Input 1
4
3 2 2 3
Sample Input 2
5
1 1 1 1 1
Sample Input 3
7
1 3 2 3 4 2 2
Output for the Sample Input 1
4
Output for the Sample Input 2
1
Output for the Sample Input 3
6
ICPC 2022 Asia Regional – Seoul Problem D: Folding Stick
Problem E
Forbidden Turns
Time Limit: 2.0 Seconds
A GPS navigation company ICPC(International Control Perfection Company) designs a car navigation system
for a transportation network. The system abstracts the transportation network as a directed graph
with
to another place
edge cost
𝐺𝐺(𝑉𝑉, 𝐸𝐸)
. The company wants to implement the shortest path module in the system. To reflect the normal
situation that we cannot turn to some directions in a junction of transportation network, we want to find the
𝑤𝑤 ∈ 𝑉𝑉
shortest path that does not contain forbidden turns as a subpath.
denotes the distance from a place
. For a directed edge
(𝑣𝑣, 𝑤𝑤) ∈ 𝐸𝐸
𝑐𝑐(𝑣𝑣, 𝑤𝑤)
𝑣𝑣 ∈ 𝑉𝑉
,
𝑐𝑐
A path from
to
is a sequence of vertices
where
,
,
for
𝑣𝑣
𝑤𝑤
. Unlike the common definition of the path, you are here allowed to repeat the same vertices in a
(𝑣𝑣1, 𝑣𝑣2, ⋯ , 𝑣𝑣𝑘𝑘)
1 ≤
path one or more. A subpath of a path is a contiguous subsequence of the sequence that corresponds to the
𝑖𝑖 ≤ 𝑘𝑘 − 1
. The
such that
path. A forbidden turn is a path (i.e., triplet)
distance of a path
is a
(𝑥𝑥, 𝑦𝑦, 𝑧𝑧)
path from
with the minimum distance. The company wants to find the distance of the shortest path that
𝑘𝑘−1
(𝑣𝑣1, 𝑣𝑣2, ⋯ , 𝑣𝑣𝑘𝑘)
𝑖𝑖=1
∑
𝑣𝑣 ∈ 𝑉𝑉
avoids the forbidden turns between two designated vertices. Note that the shortest path from
has distance 0 and it avoids all the forbidden turns.
and
The shortest path from
(𝑥𝑥, 𝑦𝑦) ∈ 𝐸𝐸
(𝑦𝑦, 𝑧𝑧) ∈ 𝐸𝐸
𝑤𝑤 ∈ 𝑉𝑉
to
(𝑣𝑣𝑖𝑖, 𝑣𝑣𝑖𝑖+1) ∈ 𝐸𝐸
is defined as
𝑐𝑐(𝑣𝑣𝑖𝑖, 𝑣𝑣𝑖𝑖+1).
𝑥𝑥, 𝑦𝑦, 𝑧𝑧 ∈ 𝑉𝑉
𝑣𝑣𝑘𝑘 = 𝑤𝑤
𝑣𝑣1 = 𝑣𝑣
and
to
to
𝑤𝑤
𝑣𝑣
𝑣𝑣 ∈ 𝑉𝑉
Let's see the following example in the figure below. Each edge cost lies beside each edge and the list of three
to the vertex
forbidden turns are in the right box. The shortest path without forbidden turns from the vertex
which is denoted as blue arrows in the following figure. The distance of the shortest
𝑣𝑣 ∈ 𝑉𝑉
is
path is
2
since they contain forbidden turns
(3, 0, 1, 5, 4, 1, 2)
3 + 12 + 4 + 7 + 8 + 2 = 36
. Note that we cannot take the shorter paths
3
and
and
, respectively.
(3, 0, 1, 2)
(3, 0, 1, 5, 2)
(0, 1, 2)
(1, 5, 2)
Given a directed graph
write a program to output the distance of the shortest path from
assume that out-degree of each vertex
with the edge cost
𝐺𝐺(𝑉𝑉, 𝐸𝐸)
, a set of forbidden turns
to
,
, and two vertices
that avoids all the forbidden turns. We
and
𝐹𝐹
, i.e., the number of edges that starts from
𝑐𝑐
is at most
.
𝑣𝑣
𝑤𝑤
𝑣𝑣
𝑤𝑤
𝑣𝑣
𝑣𝑣
10
ICPC 2022 Asia Regional – Seoul Problem E: Forbidden Turns
,
,
is the number of forbidden turns of the given directed graph
Input
Your program is to read from standard input. The input starts with a line containing three integers,
(
number of vertices, and
0 ≤ 𝑘𝑘 ≤ 500,000
0 ≤ 𝑚𝑚 ≤ 10𝑛𝑛
than or equal to the number of all the possible forbidden turns in the given directed graph
vertices are numbered from
source and destination vertices, respectively. In the following
0
respectively. In the following
𝑦𝑦𝑖𝑖 , and 𝑐𝑐𝑖𝑖 (0 ≤ 𝑥𝑥𝑖𝑖 ≠ 𝑦𝑦𝑖𝑖 ≤ 𝑛𝑛 − 1
forbidden turn
, and
,
.
is the
is the number of directed edges,
𝑘𝑘
𝑚𝑚
𝑛𝑛
is less
. Here,
𝑛𝑛
. The
𝑘𝑘
which denote the
𝐺𝐺(𝑉𝑉, 𝐸𝐸)
and its cost,
𝑥𝑥𝑖𝑖,
which denote a
lines, the
𝑣𝑣
) which denotes an edge
,
𝐺𝐺(𝑉𝑉, 𝐸𝐸)
-th line contains three integers
. The second line contains two integers
-th line contains three integers
𝑛𝑛 − 1
and
lines, the
1 ≤ 𝑛𝑛 ≤ 30,000
0 ≤ 𝑐𝑐𝑖𝑖 ≤ 10
), where
and
to
𝑚𝑚
𝑚𝑚
𝑘𝑘
.
𝑖𝑖
3
𝑤𝑤
, and
(𝑥𝑥𝑖𝑖, 𝑦𝑦𝑖𝑖) ∈ 𝐸𝐸
𝑦𝑦𝑖𝑖
𝑧𝑧𝑖𝑖
𝑥𝑥𝑖𝑖
𝑘𝑘
𝑖𝑖
(𝑥𝑥𝑖𝑖, 𝑦𝑦𝑖𝑖, 𝑧𝑧𝑖𝑖)
Output
Your program is to write to standard output. Print exactly one line. The line should contain an integer that
represents the distance of the shortest path from
which avoids all the forbidden turns. If such a path
does not exist, the line should contain
to
.
𝑣𝑣
𝑤𝑤
The following shows sample input and output for three test cases.
−1
Sample Input 1
9 7 3
3 2
6 3 2
3 0 3
0 1 12
1 0 4
1 2 2
1 5 4
4 1 8
5 4 7
5 2 5
0 1 2
4 1 5
1 5 2
Sample Input 2
4 4 1
0 3
0 1 2
1 2 3
0 2 7
2 3 10
0 1 2
Sample Input 3
4 4 0
0 3
0 1 2
1 2 3
0 2 7
2 3 10
Output for the Sample Input 1
36
Output for the Sample Input 2
17
Output for the Sample Input 3
15
ICPC 2022 Asia Regional – Seoul Problem E: Forbidden Turns
2022 ACM ICPC Asia Regional - Seoul
Problem F
Frog Jump
Time Limit: 1.0 Seconds
A frog is living in a beautiful lake. On the lake, there are a lot of lotus leaves floating in a row, which are
represented by closed intervals on the line. The frog likes to be on lotus leaves and moves between them.
𝑛𝑛
. The frog can move from an interval
closed intervals, representing lotus leaves, on the line, that is, on the
-axis are given and the frog is
The
initially on some interval
if they overlap. Two
intervals overlap if they share a common point. So the frog can move through overlapping intervals. When the
𝐽𝐽
, where it can no
frog is moving to the right (left) through the overlapping intervals, it may reach an interval
. In this case, the frog can jump to the interval
longer move to the right (left) from the right (left) endpoint of
with the smallest (largest) left (right) endpoint among intervals whose left (right) endpoint is greater
if they exist. Then, the jump length is defined to be the length
to an interval
𝑥𝑥
𝐼𝐼0
𝐻𝐻
𝐻𝐻
𝐼𝐼
(smaller) than the right (left) endpoint of
𝐾𝐾
between the right (left) endpoint of
and the left (right) endpoint of
. See Figure F.1.
𝐻𝐻
𝐻𝐻
𝐾𝐾
Figure F.1 Jump length
intervals
is given and the frog should visit the intervals in order from the initial
A sequence of
interval
. In this travel, the frog has to jump if necessary.
𝑘𝑘
𝐼𝐼1, 𝐼𝐼2, … , 𝐼𝐼𝑘𝑘
𝐼𝐼0
For example, in Figure F.2, eight intervals
and
are given and numbered from
the frog should visit in a sequence are given. Then the frog moves from interval
[20, 22]
1
1
moves from
whose jump length is
with two jumps, say,
. Nevertheless, it should visit the interval
the frog passes through the interval
7
there are two jumps during the movements from
and from
after the frog visits all the given intervals, the total jump length is
. The frog is initially on interval
[1, 8]
[5, 11]
8
and
6 → 7
to
[13, 15]
3 → 4
[2, 4]
to
4
3
,
,
,
and
,
. Intervals
which
,
,
,
[16, 18]
[15, 17]
[19, 22]
with no jump, and it
to
3
6
4
7
3
totally. In this movement,
1
. Then,
after the interval
3
totally. Thus
whose jump length is
4
3
7
,
,
,
7
4
3
to
.
6
6
3
Figure F.2 The given eight intervals
intervals on the line and a sequence of
Given
during the travel that the frog visits the
𝑛𝑛
intervals in order from its initial interval
𝑘𝑘
.
intervals, write a program to output the total jump length
ICPC 2022 Asia Regional – Seoul Problem F: Frog Jump
𝑘𝑘
1
 and
), where
Input
Your program is to read from standard input. The input starts with a line containing two integers,
is the number of
(
𝑘𝑘
and the initial location of the
intervals which the frog should visit. The intervals are numbered from
1 ≤ 𝑛𝑛 ≤ 100,000
that
and
. In the following
frog is always
represent the left and right endpoints of interval
, respectively. The intervals are given in increasing order of
𝑛𝑛
1
their left endpoints – if they are same, then in increasing order of the right endpoints. Also the intervals are all
integers that represent the intervals which the frog should visit in order.
distinct. The next line contains
and can be in duplicate.
and
These integers are between
𝑘𝑘
𝑛𝑛
to
-th line contains two integers
is the number of intervals and
9
0 ≤ 𝑎𝑎 < 𝑏𝑏 ≤ 10
1 ≤ 𝑘𝑘 ≤ 1,000,000
lines, the
and
𝑛𝑛
𝑎𝑎
𝑛𝑛
(
𝑛𝑛
1
1
𝑘𝑘
𝑏𝑏
)
𝑖𝑖
𝑖𝑖
Output
Your program is to write to standard output. Print exactly one line. The line should contain the total jump
length of frog when it visits the given
intervals in order.
The following shows sample input and output for three test cases.
𝑘𝑘
Output for the Sample Input 1
2
Output for the Sample Input 2
0
Output for the Sample Input 3
6
Sample Input 1
4 3
0 2
0 3
3 5
6 7
4 2 3
Sample Input 2
4 3
0 2
0 3
3 5
6 7
2 3 2
Sample Input 3
8 5
1 8
2 4
5 11
13 15
15 17
16 18
19 22
20 22
3 7 4 6 3
ICPC 2022 Asia Regional – Seoul Problem F: Frog Jump
2022 ACM ICPC Asia Regional - Seoul
Problem G
Linear Regression
Time Limit: 5.0 Seconds
Chansu is a graduate student at University of ICPC, working in a laboratory for his master’s degree. His
research theme is to reveal a relation between the obesity and the yearly income of individuals in a certain
group G.
Chansu collected data of the form
the yearly income of the
persons in G, where
-th person, and made an apparent hypothesis:
𝑛𝑛
(𝑥𝑥𝑖𝑖, 𝑦𝑦𝑖𝑖)
from
𝑥𝑥𝑖𝑖
and
denote the obesity index and
𝑦𝑦𝑖𝑖
There is a linear dependency between the obesity and the yearly income of individuals in group G.
𝑖𝑖
To prove his hypothesis, Chansu tried to find an optimal linear function
the error with respect to the collected data is minimized. More specifically, the error of
data is defined to be the maximum of
over all
(𝑥𝑥)
𝑓𝑓
.
∗
with real coefficients such that
with respect to the
𝑓𝑓
However, the result was disappointing because the error of the optimal function
This means that his hypothesis cannot be proven in this way.
𝑖𝑖 = 1, … , 𝑛𝑛
|𝑦𝑦𝑖𝑖 − 𝑓𝑓(𝑥𝑥𝑖𝑖)|
was unexpectedly big.
∗
(𝑥𝑥)
Chansu tried to figure out the reason of the big errors. One day, he plotted the data
coordinated plane and realized that there are a small number
so the error of the optimal function can be drastically reduced after removing them.
𝑓𝑓
as points on the
of points that are unusually far from the others,
(𝑥𝑥𝑖𝑖, 𝑦𝑦𝑖𝑖)
𝑘𝑘
You, as a friend of Chansu, would love to help Chansu. Write a program that finds an optimal linear function
minimizing the error after removing some
and prints out
the error value, when the number
values from the given data
is given as part of input.
𝑘𝑘
{(𝑥𝑥1, 𝑦𝑦1), … , (𝑥𝑥𝑛𝑛, 𝑦𝑦𝑛𝑛)}
𝑘𝑘
Input
Your program is to read from standard input. The input starts with a line containing two integers,
(
following
1 ≤ 𝑛𝑛 ≤ 50,000
), where
is given by two integers
. You can assume that no three of them are collinear when plotting them in the coordinated plane.
is the number of collected data values. In each of the
𝑘𝑘
𝑛𝑛
) for
and
and
𝑛𝑛
(
,
9
9
𝑛𝑛
lines, each data value
0 ≤ 𝑘𝑘 ≤ min{
2 , 300}
(𝑥𝑥𝑖𝑖, 𝑦𝑦𝑖𝑖)
𝑦𝑦𝑖𝑖
−10
≤ 𝑥𝑥𝑖𝑖, 𝑦𝑦𝑖𝑖 ≤ 10
𝑖𝑖 =
𝑥𝑥𝑖𝑖
𝑛𝑛
1, … , 𝑛𝑛
Output
Your program is to write to standard output. Print exactly one line. The line should contain a real number
representing the minimum possible error of a linear function with respect to the data after removing some
values. Your output
fractional part, and will be decided to be “correct” if it holds that
the exact answer.
𝑧𝑧
should be in the format that consists of its integer part, a decimal point, and its
𝑘𝑘
denotes
, where
−6
−6
𝑧𝑧
𝑎𝑎 − 10
< 𝑧𝑧 < 𝑎𝑎 + 10
𝑎𝑎
ICPC 2022 Asia Regional – Seoul Problem G: Linear Regression
The following shows sample input and output for four test cases.
Sample Input 1
6 0
0 0
5 -1
9 6
3 0
4 2
3 1
Sample Input 2
6 1
0 0
5 -1
9 6
3 0
4 2
3 1
Sample Input 3
6 2
0 0
5 -1
9 6
3 0
4 2
3 1
Sample Input 4
6 3
0 0
5 -1
9 6
3 0
4 2
3 1
Output for the Sample Input 1
2.166667
Output for the Sample Input 2
1.000000
Output for the Sample Input 3
0.500000
Output for the Sample Input 4
0.083333
ICPC 2022 Asia Regional – Seoul Problem G: Linear Regression
Problem H
Longest Substring
Time Limit: 5.0 Seconds
of length
For a string
substring if the substring appears exactly
possibly overlapping. For example, if
𝑛𝑛 ≥ 1
𝑆𝑆
and a positive integer
, a non-empty substring of
-
occurrences are not necessarily disjoint, i.e., are
𝑆𝑆
are as follows:
is called a
for every
𝑘𝑘
times. Such
"ababa", the
𝑘𝑘
𝑘𝑘
(1 ≤ 𝑘𝑘 ≤ 𝑛𝑛)
-substrings of
𝑘𝑘
• There are four
-substrings in
exactly once in
. Note that "aba" is not a
1
𝑆𝑆
-substrings in
• There are four
𝑆𝑆
2
𝑆𝑆
, "ab", "aba", "b", and "ba". The substring "ab" appears exactly twice
without overlapping. Two occurrences of the substring "aba" are overlapped at a common character "a",
but it does not appear three times or more.
1
, "abab", "ababa", "bab", and "baba" because these substrings appear
𝑆𝑆 =
𝑆𝑆
𝑘𝑘 = 1, … , 5
𝑘𝑘
-substring because it appears twice.
4
5
be the maximum number of the disjoint occurrences of
. For example,
of
"ab" can be selected twice without overlapping, that is, the maximum number of the disjoint
𝑇𝑇
"aba", it cannot be selected twice without
𝑇𝑇 =
"a", it can be selected three times without overlapping,
-substring
in
𝑇𝑇
𝑆𝑆
𝑆𝑆
𝑇𝑇 =
• There is only one
• Neither
-substrings nor
, "a".
-substrings exist in
-substring in
.
3
, let
𝑆𝑆
𝑘𝑘
-substring
-substring
For a
a
𝑆𝑆
occurrences is two, so
overlapping, so
which is the maximum, so
𝑑𝑑(𝑇𝑇) = 1
2
. For a
-substring
2
.
𝑑𝑑(𝑇𝑇)
. For a
𝑑𝑑(𝑇𝑇) = 2
3
𝑑𝑑(𝑇𝑇) = 3
be the length of the longest one among all
"ababa" and
-substrings
𝑇𝑇 =
for
Let
example,
𝑓𝑓(𝑘𝑘)
• For
-substring
with the largest
for
. For
can be selected only once without overlapping, so
𝑑𝑑(𝑇𝑇)
1 ≤ 𝑘𝑘 ≤ 𝑛𝑛
. Thus, the
is as follows:
𝑘𝑘
𝑇𝑇
• For
• For
• For
1
𝑆𝑆 =
𝑓𝑓(𝑘𝑘)
𝑘𝑘 = 1
Among
, all
longest one among all
,
for
1
-substrings with
𝑘𝑘 = 2
𝑑𝑑(𝑇𝑇) = 1
,
2
𝑘𝑘 = 3
𝑘𝑘 = 4, 5
, there are no
𝑓𝑓(3) = 1
𝑘𝑘
Given a string
example, the output should be
𝑆𝑆
of length
𝑛𝑛
𝑘𝑘 = 1, … , 5
-substrings with
𝑇𝑇
"aba", but
is "ababa", so
for the other
.
-substrings
𝑑𝑑(𝑇𝑇) = 1
𝑓𝑓(1) = 5
, "ab" and "ba" are the longest ones, so
2
-substring "a".
𝑑𝑑(𝑇𝑇) = 2
𝑇𝑇 =
𝑑𝑑(𝑇𝑇) = 2
because there is only one
-substrings, so
3
𝑓𝑓(4) = 0
and
.
𝑓𝑓(5) = 0
𝑑𝑑(𝑇𝑇) = 1
"ab", "b", "ba".
.
𝑇𝑇 =
𝑓𝑓(2) = 2
, write a program to output
values of
from
to
. For the above
.
𝑛𝑛
𝑓𝑓(𝑘𝑘)
𝑘𝑘 = 1
𝑘𝑘 = 𝑛𝑛
5 2 1 0 0
Input
Your program is to read from standard input. The input starts with a line containing the string
(
) lowercase alphabets.
𝑆𝑆
consisting of
𝑛𝑛
1 ≤ 𝑛𝑛 ≤ 50,000
Output
Your program is to write to standard output. Print exactly one line. The line should contain exactly
negative integers, separated by a space, that represent
non-
in order, that is,
from
to
. Note that
should be zero if there is no
-substring for some
𝑘𝑘 = 1
.
𝑘𝑘 = 𝑛𝑛
𝑘𝑘
𝑓𝑓(𝑘𝑘)
𝑘𝑘
𝑛𝑛
𝑓𝑓(1) 𝑓𝑓(2) … 𝑓𝑓(𝑛𝑛)
𝑓𝑓(𝑘𝑘)
ICPC 2022 Asia Regional – Seoul Problem H: Longest Substring
The following shows sample input and output for two test cases.
Sample Input 1
ababa
Sample Input 2
aaaaaaaa
Output for the Sample Input 1
5 2 1 0 0
Output for the Sample Input 2
8 7 6 5 4 3 2 1
ICPC 2022 Asia Regional – Seoul Problem H: Longest Substring
2022 ACM ICPC Asia Regional - Seoul
Problem I
Palindrome Type
Time Limit: 1.0 Seconds
A palindrome string is a word which reads the same backward as forward, such as madam or racecar. In this
problem we only consider strings with lowercase alphabets.
We newly define the types of palindromes. If a string is not a palindrome, we try to make it a palindrome by
is the minimum number of
removing the minimum number of characters in the string. For a string
is a
palindrome. Thus, if
characters removed to make the string a palindrome, we call the string
palindrome, then
is a type-0 palindrome.
, if
type-
𝑘𝑘
𝑤𝑤
𝑘𝑘
palindrome where
𝑤𝑤
𝑤𝑤
.
Given a string
𝑤𝑤
, write a program to determine if
is a type-
𝑤𝑤
𝑤𝑤
𝑘𝑘
𝑘𝑘 = 0, 1, 2, 3
Input
Your program is to read from standard input. The input is a single line containing a string
with length
(
of lowercase alphabets.
5
𝑛𝑛 ≤ 10
)
Output
Your program is to write to standard output. Print exactly one line. The line should contain a number
number
{0, 1, 2, 3, −1}
if the input string is a type-
means the input string is not a type-
palindrome where
and otherwise
palindrome where
𝑘𝑘 = 0, 1, 2, 3
.
𝑘𝑘
−1
among
. The negative
𝑘𝑘
𝑤𝑤
𝑛𝑛
5 ≤
−1
𝑘𝑘
𝑘𝑘 = 0, 1, 2, 3
The following shows sample input and output for three test cases.
Sample Input 1
aababaa
Sample Input 2
abccbbab
Sample Input 3
acmicpc
Output for the Sample Input 1
0
Output for the Sample Input 2
2
Output for the Sample Input 3
-1
ICPC 2022 Asia Regional – Seoul Problem I: Palindrome Type
2022 ACM ICPC Asia Regional - Seoul
Problem J
Parentheses Tree
Time Limit: 1.0 Seconds
A rooted ordered tree
. The string representation
can be defined recursively. As a base case, a tree consisting of a single node is expressed by a pair of
can be expressed as a string of matched parentheses
𝑇𝑇
parentheses (). When a rooted ordered tree
𝑝𝑝(𝑇𝑇)
having their roots as child nodes of the root node, the string representation
consists of a root node and
𝑇𝑇
𝑝𝑝(𝑇𝑇)
ordered subtrees
is defined as follows:
𝑘𝑘
𝑝𝑝(𝑇𝑇)
)
𝑇𝑇1, 𝑇𝑇2, … , 𝑇𝑇𝑘𝑘
In the above expression, the operator
examples of rooted ordered trees. The string representations
+
(()((()(()))())), respectively.
𝑝𝑝(𝑇𝑇) ≔
(
+ 𝑝𝑝(𝑇𝑇1) + 𝑝𝑝(𝑇𝑇2) + ⋯ + 𝑝𝑝(𝑇𝑇𝑘𝑘) +
means the concatenation of two strings. The figure below shows two
are ((()()())()) and
and
𝑝𝑝(𝑇𝑇𝐿𝐿)
𝑝𝑝(𝑇𝑇𝑅𝑅)
The distance from the root node to a leaf node is defined as the number of edges to be traversed to reach the
leaf from the root. In the figure above, the root nodes are colored in blue, and the distances from the root node
to all leaf nodes are shown. For trees
and
, the sum of the distances from the root to all leaf nodes are
, respectively.
and
7
Given a string of matched parentheses representing only one rooted ordered tree, write a program to output the
sum of the distances from the root of the tree to all leaf nodes.
10
𝑇𝑇𝑅𝑅
𝑇𝑇𝐿𝐿
Input
Your program is to read from standard input. The input consists of one line containing a string of matched
parentheses which represents only one rooted ordered tree. The input does not contain any characters other
than parentheses, and the length of string is at least
and no more than
.
Output
Your program is to write to standard output. Print exactly one line. The line should contain the sum of the
distances from the root of the rooted ordered tree to all leaf nodes.
2
7
10
ICPC 2022 Asia Regional – Seoul Problem J: Parentheses Tree
The following shows sample input and output for two test cases.
Sample Input 1
((()()())())
Sample Input 2
(()((()(()))()))
Output for the Sample Input 1
7
Output for the Sample Input 2
10
ICPC 2022 Asia Regional – Seoul Problem J: Parentheses Tree
2022 ACM ICPC Asia Regional - Seoul
Problem K
Shuffle Game
Time Limit: 1.5 Seconds
, followed by the one of 13 kinds (
Shuffle Game is a simple card game between the dealer and the player. Initially, the same deck of
given to both the dealer and the player. Each card in the deck suits with one of the four symbols (
cards is
, or
. Therefore, there are 52
different types of cards and the same cards can exist in the deck. After the cards are given to the dealer and the
𝑆𝑆)
from the deck given to the dealer using any shuffling method
player, the dealer first creates their own deck
is initially empty.
by the following steps:
and shows
to the player. After that, the player creates the deck
2, 3, 4, 5, 6, 7, 8, 9, 10, 𝐴𝐴, 𝐽𝐽, 𝐾𝐾
𝑛𝑛
𝐶𝐶, 𝐷𝐷, 𝐻𝐻
𝑄𝑄)
or
𝑋𝑋
𝑋𝑋
Step 1. Create two decks
can be different.
and
from the deck given to the player. The number of cards in
and
𝑌𝑌
𝑌𝑌
Step 2. Interleave
and
there is no card on both
𝑃𝑃1
alternately to
cards,
deck of
𝑃𝑃2
𝑃𝑃2
𝑃𝑃1
and
. That is, move a card at the bottom of
𝑃𝑃2
, until
and
𝑃𝑃2
. Also, since both the dealer and the player create their own deck from the same
.
always consists of the same cards as
𝑌𝑌
𝑌𝑌
𝑃𝑃1
to the current top of
. Note that the player does not need to move the cards in
𝑌𝑌
𝑃𝑃1
or
𝑃𝑃2
𝑃𝑃1
𝑃𝑃2
𝑃𝑃1
𝑋𝑋
𝑛𝑛
We define a sequence of a deck as the sequence of the cards in the deck from bottom to top. Then the player’s
score is defined as the length of the longest common subsequence between the sequences
. For
example, suppose the deck of
is given to both the dealer and the player
cards,
(here, we represent the deck as its sequence). Then the dealer creates the deck
and shows
𝑋𝑋 = (𝐶𝐶𝐽𝐽, 𝐷𝐷5, 𝐻𝐻𝐴𝐴, 𝐶𝐶2, 𝑆𝑆7)
and
𝑃𝑃1 = (𝐷𝐷5, 𝐻𝐻𝐴𝐴)
and
is the longest common subsequences
𝑃𝑃2 = (𝐶𝐶𝐽𝐽, 𝑆𝑆7, 𝐶𝐶2)
𝑃𝑃1
between the sequences of
. Now, after finishing Step 1, the player wants to know the maximum
𝑃𝑃2
possible score to that the player can achieve after applying Step 2. For example, the maximum possible score
from
to the player. After that, the player creates their deck by (i) creating two decks
. In this example, the player’s score is
from the given deck and (ii) create
𝑋𝑋
in the previous example is
since it is possible to create
𝑌𝑌 = (𝐷𝐷5, 𝐶𝐶𝐽𝐽, 𝑆𝑆7, 𝐻𝐻𝐴𝐴, 𝐶𝐶2)
(𝐶𝐶2, 𝐶𝐶𝐽𝐽, 𝐷𝐷5, 𝐻𝐻𝐴𝐴, 𝑆𝑆7)
by interleaving
(𝐶𝐶𝐽𝐽, 𝐻𝐻𝐴𝐴, 𝐶𝐶2)
since
from
𝑛𝑛 = 5
and
and
and
and
𝑋𝑋
𝑋𝑋
𝑌𝑌
𝑌𝑌
3
as
.
𝑌𝑌
𝑋𝑋
𝐻𝐻𝐴𝐴 𝑆𝑆7, 𝐶𝐶2)
Given
and
, write a program to compute the maximum possible score that the player can achieve.
4
𝑌𝑌
𝑃𝑃1
𝑃𝑃2
(𝐶𝐶𝐽𝐽, 𝐷𝐷5,
𝑛𝑛, 𝑋𝑋, 𝑃𝑃1
𝑃𝑃2
Input
Your program is to read from standard input. The input starts with a line containing three positive integers
and
and
(
), where
𝑛𝑛
consisting of
is represented as its suit (uppercase alphabet
𝑝𝑝
𝑞𝑞
𝐶𝐶, 𝐷𝐷, 𝐻𝐻
, respectively. In the following three lines, the dealer’s deck
and
is the number of cards in the initial deck, and
are the
𝑛𝑛,
cards, respectively, are given. Each card in
𝑛𝑛
, or
. The cards in the same line are ordered from bottom to top of
2, 3, 4, 5, 6,
consisting of
𝑝𝑝
𝑞𝑞
followed by its kind (
𝑞𝑞
, and
number of cards in
𝑝𝑝
3 ≤ 𝑛𝑛 ≤ 500, 𝑝𝑝 + 𝑞𝑞 = 𝑛𝑛
cards, and the player’s two decks
𝑃𝑃1
,
uppercase alphabet
𝑋𝑋
𝑃𝑃2
the corresponding deck.
7, 8, 9, 10,
𝐴𝐴, 𝐽𝐽, 𝐾𝐾
and
and
𝑄𝑄)
𝑃𝑃1
𝑃𝑃2
𝑃𝑃1
𝑃𝑃2
or
𝑆𝑆)
𝑋𝑋
Output
Your program is to write to standard output. Print exactly one line. The line should contain the maximum
possible score that the player can achieve from
and
after applying Step 2.
ICPC 2022 Asia Regional – Seoul Problem K: Shuffle Game
𝑋𝑋, 𝑃𝑃1
𝑃𝑃2
The following shows sample input and output for three test cases.
Sample Input 1
5 2 3
CJ D5 HA C2 S7
D5 HA
CJ S7 C2
Sample Input 2
6 3 3
C9 HK SQ SQ H2 CA
CA HK SQ
H2 C9 SQ
Sample Input 3
7 3 4
S9 C10 DJ S6 S7 SA DQ
DJ S6 S7
S9 C10 SA DQ
Output for the Sample Input 1
4
Output for the Sample Input 2
4
Output for the Sample Input 3
7
ICPC 2022 Asia Regional – Seoul Problem K: Shuffle Game
Problem L
Two Choreographies
Time Limit: 2.5 Seconds
Somin and Eunjoo are famous dancers and very talented choreographers, but they haven't won a contest recently.
To win the contest this year, they are trying to help each other to make new choreographies. Actually, nobody
has tried smoothly appending static motions, and they are going to give it a try for the first time!
Somin and Eunjoo want to make two choreographies consisting of
a good understanding of how to smoothly append static motions, and they concluded that exactly
unordered pairs of static motions are enough for them to perform freely. The order of static motions in a pair
2𝑛𝑛 − 3
.
can be appended after motion
static motions for each of them. They have
does not matter, i.e., if motion
can also be appended after
, then
𝑛𝑛
𝐵𝐵
𝐵𝐵
𝐴𝐴
𝐴𝐴
𝑙𝑙
in
and
and
static motions,
{𝐴𝐴, 𝐵𝐵}
The choreographies which Somin and Eunjoo want to perform are as follows. The two choreographies last for
the same amount of time, which means that each one should consist of the same number of static motions. Each
are sequences
choreography should end at its first static motion. More precisely, two choreographies
. For the
of distinct
which
entertainment of the audience,
and
are not.) Also, the audience easily gets bored, so
0 ≤ 𝑗𝑗 ≤ 𝑙𝑙 − 1
𝐶𝐶1
{𝑎𝑎𝑖𝑖, 𝑎𝑎𝑖𝑖+1}
𝐶𝐶2
the choreography should not be too short, and contain at least
(3,4,5,1,2,3)
(3,4,5,2,1,3)
that
of static motions from
For this, you are given
two dancers can perform. For a pair
can appear after the other in the
sequence; there is no specific order between them. You should write a program to find two different
𝑖𝑖 ≠ 𝑗𝑗
,
choreographies
𝐶𝐶1 = (𝑎𝑎0, 𝑎𝑎1, … , 𝑎𝑎𝑙𝑙)
is not equal to any of
𝐶𝐶2
and
{𝑏𝑏𝑗𝑗, 𝑏𝑏𝑗𝑗+1}
should be different, that is, there should be some
𝐶𝐶1
𝑎𝑎0 = 𝑎𝑎𝑙𝑙
. (For example,
𝐶𝐶2
𝑏𝑏0 = 𝑏𝑏𝑙𝑙
0 ≤ 𝑖𝑖 ≤ 𝑙𝑙 − 1
(1,2,3,4,5,1)
unordered pairs
distinct static motions, that is,
are different but
𝐶𝐶1
𝐶𝐶2 = (𝑏𝑏0, 𝑏𝑏1, … , 𝑏𝑏𝑙𝑙)
distinct static motions
3
, one of
of the same length
(1,2,3,4,5,1)
.
where
𝑃𝑃
𝑚𝑚1, … , 𝑚𝑚𝑛𝑛
and
and
such that
and
𝑛𝑛
where
2𝑛𝑛 − 3
𝑙𝑙 ≥ 3
for
𝑚𝑚𝑖𝑖
𝑚𝑚𝑗𝑗
in
for any
and
.
𝐶𝐶1 = (𝑎𝑎0, 𝑎𝑎1, … , 𝑎𝑎𝑙𝑙)
0 ≤ 𝑖𝑖 ≤ 𝑙𝑙 − 1
𝐶𝐶2 = (𝑏𝑏0, 𝑏𝑏1, … , 𝑏𝑏𝑙𝑙)
𝑎𝑎0 = 𝑎𝑎𝑙𝑙
{𝑏𝑏𝑖𝑖, 𝑏𝑏𝑖𝑖+1} ∈ 𝑃𝑃
Input
Your program is to read from standard input. The input starts with a line containing a single integer,
𝑏𝑏0 = 𝑏𝑏𝑙𝑙
(
𝑙𝑙 ≥ 3
{𝑎𝑎𝑖𝑖, 𝑎𝑎𝑖𝑖+1} ∈ 𝑃𝑃
), where
as an integer from
100,000
𝑛𝑛
Each line contains two distinct integers representing two static motions of a pair of
is the number of static motions two dancers can represent. Each static motion is numbered
4 ≤ 𝑛𝑛 ≤
.
. Note that no two pairs in
unordered pairs of stack motions,
. The following
lines represent
to
𝑛𝑛
{𝑚𝑚𝑖𝑖, 𝑚𝑚𝑗𝑗}
and
, and
are identical.
1
𝑛𝑛
2𝑛𝑛 − 3
2𝑛𝑛 − 3
𝑃𝑃
𝑃𝑃
𝑃𝑃
Output
Your program is to write to standard output. If you cannot find two choreographies of static motions, then print
which is the number of
-1. If not, you should print exactly three lines. The first line contains an integer
distinct static motions in each choreography. The second line contains exactly
integers, separated by a space,
static motions in order. The last repeated motion should be omitted.
each representing a choreography of the
The third line contains exactly
integers representing the other choreography.
𝑙𝑙 ≥ 3
𝑙𝑙
𝑙𝑙
𝑙𝑙
ICPC 2022 Asia Regional – Seoul Problem L: Two Choreographies
The following shows sample input and output for three test cases.
Output for the Sample Input 1
3
1 2 3
1 2 4
Output for the Sample Input 2
3
1 2 3
1 3 4
Output for the Sample Input 3
4
6 1 5 2
4 2 1 3
Sample Input 1
4
1 2
1 3
1 4
2 3
2 4
Sample Input 2
5
1 2
1 3
1 4
1 5
2 3
2 5
3 4
Sample Input 3
7
1 2
3 4
5 6
5 2
3 1
6 1
4 2
4 5
2 6
3 6
1 5
ICPC 2022 Asia Regional – Seoul Problem L: Two Choreographies
