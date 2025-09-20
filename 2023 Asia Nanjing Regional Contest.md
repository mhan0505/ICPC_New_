The 2023 aa
Asia Nanjing Regional Contest
Contest Session
November 5, 2023
Problem List
Cool, It’s Yesterday Four Times More
Intersection over Union
Primitive Root
Red Black Tree
Extending Distance
Equivalent Rewriting
Knapsack
Puzzle: Question Mark
Counter
Suffix Structure
Grand Finale
Elevator
Trapping Rain Water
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
This problem set should contain 13 (thirteen) problems on 20 (twenty) numbered pages. Please
inform a runner immediately if something is missing from your problem set.
Prepared by SUA Programming Contest Problem Setter Team.
https://sua.ac/
Hosted by
Problem Set Prepared by
It’s against the rules to open non-contest websites during the contest.
If you’re interested (which is our pleasure),
please scan the QR code only after the contest.
The 2023 ICPC Asia Nanjing Regional Contest
2023/11/05
Problem A. Cool, It’s Yesterday Four Times More
After the great success in 2018, 2019, 2020, 2021 and 2022, Nanjing University of Aeronautics and
Astronautics (NUAA) will host the International Collegiate Programming Contest (ICPC) Nanjing
regional for the sixth time in a row.
Team Power of Two and team Three Hold Two won the champion title for Tsinghua University in
2018 and 2019. In 2020, 2021 and 2022, team Inverted Cross from Peking University won the three-peat
champion titles. This year, there are around 330 teams participating in the contest. There are at most 33
gold medals, 66 silver medals and 99 bronze medals that will be awarded (note that these numbers are
for reference only). We are looking forward to seeing participants’ outstanding performance!
What’s even better is that, as the pandemic has come to an end, we can ﬁnally gather in Nanjing to
participate in this wonderful contest. We’d like to be grateful for the hard work done by all staﬀ and
volunteers for this contest. Thank you all for your great contribution to this contest!
The 2018 ICPC Asia Nanjing Regional Contest
In the 2018 contest, problem K, Kangaroo Puzzle, requires the contestants to construct an operation
sequence for the game:
The puzzle is a grid with n rows and m columns (1 ≤ n, m ≤ 20) and there are some (at least 2)
kangaroos standing in the puzzle. The player’s goal is to control them to get together. There are some
walls in some cells and the kangaroos cannot enter the cells with walls. The other cells are empty.
The kangaroos can move from an empty cell to an adjacent empty cell in four directions: up, down,
left, and right.
There is exactly one kangaroo in every empty cell in the beginning and the player can control the
kangaroos by pressing the button U, D, L, R on the keyboard. The kangaroos will move simultaneously
according to the button you press.
The contestant needs to construct an operating sequence of at most 5 × 104 steps consisting of U, D,
L, R only to achieve the goal.
In the 2020 contest, problem A, Ah, It’s Yesterday Once More, requires the contestants to construct
an input map to hack the following code of the problem described before:
Page 1 of 20
The 2023 ICPC Asia Nanjing Regional Contest
2023/11/05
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
In the 2021 contest, problem A, Oops, It’s Yesterday Twice More, also requires the contestants to
construct an operation sequence for the game:
This time, every cell in the grid stands exactly one kangaroo. You need to construct an operating
sequence consisting only of characters ‘U’, ‘D’, ‘L’, and ‘R’. After applying it, you must make sure
every kangaroo will gather at the speciﬁc cell (a, b). The length of the operating sequence cannot
exceed 3(n − 1). As always, the kangaroos will move simultaneously according to the operation you
command.
In the 2022 contest, problem A, Stop, Yesterday Please No More, asks the contestants to solve the
following counting problem:
This time, every cell (except one which is a hole) in the grid stands exactly one kangaroo. The operating
sequence is given and all kangaroos stepping out of the grid or onto the hole will be removed. Given
the number of kangaroos remaining after all operations, count the number of positions which might
be the hole.
Now, in the 2023 contest, the kangaroo problem is back again! We don’t know why problem setters are
so obsessed with kangaroos but the problem is as follows:
You are given a grid with n rows and m columns. Each cell is either a hole or empty. In each empty cell
stands exactly one kangaroo.
Similarly, the kangaroos are controlled by pressing the button U, D, L, R on the keyboard. All kangaroos
will move simultaneously according to the button pressed. Speciﬁcally, for any kangaroo located in the
cell on the i-th row and the j-th column, indicated by (i, j):
1. Button U: it will move to (i − 1, j).
2. Button D: it will move to (i + 1, j).
3. Button L: it will move to (i, j − 1).
4. Button R: it will move to (i, j + 1).
If a kangaroo steps onto a hole or steps out of the grid, it will be removed from the grid. If after applying
a sequence of operations (possibly an empty sequence) there is exactly one kangaroo remaining on the
grid, that kangaroo becomes the winner.
The problem is: for each kangaroo, determine if there exists a sequence of operations to make it the
winner. Output the total number of kangaroos which are possible to become the winner.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains two integers n and m (1 ≤ n, m ≤ 103, 1 ≤ n × m ≤ 103) indicating the number of
rows and columns of the grid.
Page 2 of 20
The 2023 ICPC Asia Nanjing Regional Contest
2023/11/05
For the following n lines, the i-th line contains a string si,1si,2 · · · si,m of length m where each character
is either ‘.’ (dot, ascii: 46) or ‘O’ (capitalized letter, ascii: 79). If si,j is a ‘.’ then grid (i, j) is empty; If
si,j is a ‘O’ then grid (i, j) is a hole.
It’s guaranteed that the sum of n × m of all test cases will not exceed 5 × 103.
Output
For each test case output one line containing one integer indicating the number of kangaroos for which
there exists a sequence of operations to make it the winner.
standard input
standard output
3
1
0
0
Example
4
2 5
.OO..
O..O.
1 3
O.O
1 3
.O.
2 3
OOO
OOO
Note
The sample test cases are explained below. We use ‘W’ to indicate the kangaroo which later becomes
winner and ‘K’ to indicate the other kangaroos.
For the ﬁrst sample test case, kangaroos initially located at (1, 4), (1, 5) and (2, 5) may become winners.
Possible sequences of operations are shown as follows:
K
O
O
K
O
K
W
O
K
K
R−→
.
O
O
.
O
K
.
O
W
.
D−→
.
O
O
.
O
.
.
O
.
W
K
O
K
O
O
K
O
K
O
K
O
K
K
O
K
O
W
K
K
W
D−→
U−→
.
O
.
O
O
.
O
.
O
.
O
.
.
O
.
O
.
W
W
.
For the second sample test case, as there is only one kangaroo, no operation is needed for it to become
the winner.
For the third sample test case, as any operation will remove the two kangaroos at the same time, there is
no possible winner.
For the fourth sample test case, as there is no kangaroo, there is no possible winner.
Page 3 of 20
The 2023 ICPC Asia Nanjing Regional Contest
2023/11/05
Problem B. Intersection over Union
Intersection over Union, also known as the Jaccard index and the Jaccard similarity coeﬃcient (originally
given the French name coeﬃcient de communaut´e by Paul Jaccard), is a statistic used for gauging the
similarity and diversity of sample sets. The Jaccard coeﬃcient measures similarity between ﬁnite sample
sets, and is deﬁned as the size of the intersection divided by the size of the union of the sample sets:
J(A, B) =
|A ∩ B|
|A ∪ B|
Intersection over Union (IOU) is also a widely used metric in computer vision for evaluating object
detection and segmentation algorithms.
A rectangle that is aligned with the x and y axes (i.e., its sides are parallel to the x and y axes) is often
called an “axis-aligned rectangle”, “axis-aligned bounding box” (AABB), or simply “bounding box”. On
the other hand, a rectangle that is not necessarily aligned with the x and y axes (i.e., its sides might be
at an angle) is often called a “rotated rectangle”, a “rotated bounding box”, or an “oriented bounding box”
(OBB). In computer vision and image processing applications, both types of rectangles are widely in use,
depending on the problem at hand.
In this problem, your task is to ﬁnd an axis-aligned rectangle (AABB) that maximizes the IOU with
a rotated rectangle (OBB). The IOU between two rectangles is deﬁned as the area of the intersection
between the two rectangles divided by the area of their union.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T (1 ≤ T ≤ 104) indicating
the number of test cases. For each test case:
The ﬁrst and only line contains eight integers x1, y1, x2, y2, x3, y3, x4, y4 (−109 ≤ xi, yi ≤ 109),
where (xi, yi) represents the coordinates of the i-th vertex of the rotated rectangle, in either clockwise or
counterclockwise order. It’s guaranteed that the rotated rectangle has a positive area.
Output
For each test case, output one line containing one number indicating the maximum IOU between the
rotated rectangle and the axis-aligned rectangle. Your answer will be considered correct if the absolute or
relative error does not exceed 10−9.
Example
standard input
standard output
3
0 2 2 0 0 -2 -2 0
7 -2 9 -2 9 2 7 2
7 13 11 10 5 2 1 5
Note
0.70710678118654752
1
0.62384322483109367
The sample test cases are shown as follows. The input rectangles are shown with dots and the optimal
axis-aligned rectangles are shown with hatching.
Page 4 of 20
The 2023 ICPC Asia Nanjing Regional Contest
2023/11/05
Page 5 of 20
The 2023 ICPC Asia Nanjing Regional Contest
2023/11/05
Problem C. Primitive Root
BaoBao has just learnt about primitive roots in number theory and is showing oﬀ his knowledge to Little
Cyan Fish through an instant messaging software.
This image is only for amusement and has nothing to do with the problem itself. You can safely skip
this image if you can’t read Chinese.
Based on the fact that if a non-negative integer g is a primitive root modulo P (where P is a prime),
then gP −1 ≡ 1 (mod P ), BaoBao decided to use the expression (g ˆ (P - 1)) % P == 1 to check if g is
a primitive root modulo P . Unfortunately, in most programming languages (for example C and C++), ˆ
is the bitwise exclusive-or (XOR) operator, not the power operator. Little Cyan Fish spotted this issue
at once and now he is interested in the following problem:
Given a prime number P and a non-negative integer m, how many non-negative integers g satisﬁes g ≤ m
and g ⊕ (P − 1) ≡ 1 (mod P )? Here ⊕ is bitwise exclusive-or (XOR) operator.
Please help Little Cyan Fish solve this problem.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T (1 ≤ T ≤ 105) indicating
the number of test cases. For each test case:
The ﬁrst and only line contains two integers P and m (2 ≤ P ≤ 1018, 0 ≤ m ≤ 1018, P is a prime).
Output
For each test case, output one line containing one integer indicating the number of g satisfying the
constraints.
Example
standard input
standard output
3
2 0
7 11
1145141 998244353
1
2
872
Page 6 of 20
The 2023 ICPC Asia Nanjing Regional Contest
2023/11/05
Problem D. Red Black Tree
There is a rooted tree with n vertices numbered from 1 to n, where vertex 1 is the root. Each vertex has
a color, which is either red or black.
We say a vertex is good, if every simple path from that vertex to any of its descendant leaf vertex contains
the same number of black vertices. We say a tree is perfect, if all its vertices are good.
Let Rk be the subtree rooted at vertex k. For each 1 ≤ k ≤ n, answer the following query: If you can
choose a set of vertices and change their colors (that is, change red vertices to black, and change black
vertices to red), calculate the minimum number of vertices you have to choose to make Rk perfect.
Recall that a simple path is a path which does not go through the same edge multiple times.
Also recall that a subtree rooted at vertex k is a tree consisting of all descendants of vertex k and has
vertex k as the root. Note that any vertex is a descendant of itself.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains an integer n (2 ≤ n ≤ 105) indicating the number of vertices in the tree.
The second line contains a string s1s2 · · · sn of length n (si ∈ {0, 1}). If si = 0 then vertex i is red; If
si = 1 then vertex i is black.
The third line contains (n − 1) integers p2, p3, · · · , pn (1 ≤ pi < i) where pi is the parent of vertex i.
It’s guaranteed that the sum of n of all test cases will not exceed 106.
Output
For each test case output one line containing n integers separated by a space, where the i-th integer
indicates the minimum number of vertices whose color you have to change to make Ri perfect.
Please, DO NOT output extra spaces at the end of each line, or your solution may be considered incorrect!
Example
standard input
standard output
2
9
101011110
1 1 3 3 3 6 2 2
4
1011
1 1 3
4 1 2 0 0 0 0 0 0
2 0 0 0
Note
We illustrate the ﬁrst sample test case.
To make R1 perfect, we can change the color of vertices 2, 4, 6 and
9. After that, all paths from vertex 1 to its descendant leaves will
contain 3 black vertices, all paths from vertex 2 to its descendant
leaves will contain 2 black vertices, and all paths from vertex 3 to its
descendant leaves will contain 2 black vertices. As vertices 4 to 9 only
has one descendant leaf, they’re always good.
To make R2 perfect, we can change the color of vertex 8. After that,
all paths from vertex 2 to its descendant leaves will contain 0 vertices.
As vertices 8 and 9 only has one descendant leaf, they’re always good.
Page 7 of 20
The 2023 ICPC Asia Nanjing Regional Contest
2023/11/05
Problem E. Extending Distance
Given n × m points arranged into n rows and m columns, there are weighted bidirectional edges between
adjacent points. That is, let (i, j) be the point on the i-th row and the j-th column, for all 1 ≤ i, i(cid:48) ≤ n
and 1 ≤ j, j(cid:48) ≤ m, there is an edge between (i, j) and (i(cid:48), j(cid:48)) if and only if |i − i(cid:48)| + |j − j(cid:48)| = 1.
BaoBao will begin his journey at any point (p, 1) on the ﬁrst column and ﬁnish the journey at any point
(q, m) on the last column. He can travel along the edges in both directions. The distance of a path is
deﬁned as the sum of the weight of the edges in the path. Among all the paths from the ﬁrst column to
the last column, BaoBao will choose the shortest path.
Little Cyan Fish hopes BaoBao to better enjoy the journey, so he tries to increase the weight of some
edges before BaoBao begins traveling. Speciﬁcally, Little Cyan Fish can increase the weight of any edge by
1 in one operation. He hopes the distance of BaoBao’s path can increase by k after all operations. Please
help him calculate the minimum number of operations needed and output the corresponding solution.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains three integers n, m and k (1 ≤ n × m ≤ 500, 2 ≤ n, m ≤ 500, 1 ≤ k ≤ 100)
indicating the number of rows and columns, and the increment on the length of the shortest path.
For the following n lines, the i-th line contains (m − 1) integers ri,1, ri,2, · · · , ri,m−1 (1 ≤ ri,j ≤ 109) where
ri,j indicates the weight of the edge between (i, j) and (i, j + 1).
For the following (n − 1) lines, the i-th line contains m integers ci,1, ci,2, · · · , ci,m (1 ≤ ci,j ≤ 109) where
ci,j indicates the weight of the edge between (i, j) and (i + 1, j).
It is guaranteed that the sum of n × m of all test cases will not exceed 5 × 103.
Output
For each test case:
First output one line containing one integer indicating the minimum number of operations needed.
Then output n lines. The i-th line contains (m − 1) integers r(cid:48)
separated by a space, where r(cid:48)
i,j
operations.
i,j ≤ 2 × 109)
indicates the weight of the edge between (i, j) and (i, j + 1) after all
i,2, · · · , r(cid:48)
(1 ≤ r(cid:48)
i,1, r(cid:48)
i,m−1
Then output (n−1) lines. The i-th line contains m integers c(cid:48)
by a space, where c(cid:48)
i,j
If there are multiple valid answers, output any of them.
i,1, c(cid:48)
indicates the weight of the edge between (i, j) and (i + 1, j) after all operations.
i,j ≤ 2×109) separated
i,2, · · · , c(cid:48)
(1 ≤ c(cid:48)
i,m
Please, DO NOT output extra spaces at the end of each line, or your solution may be considered incorrect!
Page 8 of 20
The 2023 ICPC Asia Nanjing Regional Contest
2023/11/05
Example
2
3 4 6
2 1 15
7 1 9
13 3 2
3 6 1 2
5 2 15 3
3 3 3
1 1
2 2
3 3
1 1 1
2 2 2
Note
standard input
standard output
9
2 3 15
7 1 10
13 3 4
3 6 3 2
5 4 15 3
4
4 1
3 2
3 3
1 1 1
2 2 2
The ﬁrst sample test case is illustrated below. The graph on the left is the original graph and the graph on
the right is the graph after increasing the weight of some edges. Shortest paths of each graph are marked
by red lines.
Page 9 of 20
The 2023 ICPC Asia Nanjing Regional Contest
2023/11/05
Problem F. Equivalent Rewriting
There is a sequence A of length m where all elements equal to 0. We will then execute n operations on A
in order. The i-th operation can be denoted as pi distinct integers bi,1, bi,2, · · · , bi,pi
, indicating that we’ll
change the value of the bi,j-th element in the sequence to i for all 1 ≤ j ≤ pi. Let R be the resulting
sequence after all operations.
We now require you to rearrange the operations but still produce the same result. More formally, let
q1, q2, · · · , qn be a permutation of n that diﬀers from 1, 2, · · · , n. You’ll execute the q1-th, q2-th, ..., qn-th
operation on sequence A in order, and the ﬁnal resulting sequence must equal to R. Your task is to ﬁnd
such permutation or state that it does not exist.
Recall that a permutation of n is a sequence of length n in which each integer from 1 to n (both inclusive)
appears exactly once. Let x1, x2, · · · , xn and y1, y2, · · · , yn be two permutations of n. We say they’re
diﬀerent if there exists an integer k such that 1 ≤ k ≤ n and xk (cid:54)= yk.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains two integers n and m (1 ≤ n, m ≤ 105) indicating the number of operations and
the length of the sequence.
For the following n lines, the i-th line ﬁrst contains an integer pi (1 ≤ pi ≤ m) indicating the number of
elements changed by the i-th operation. Then pi distinct integers bi,1, bi,2, · · · , bi,pi
follow (1 ≤ bi,j ≤ m)
indicating the index of the elements to be changed.
It is guaranteed that the sum of (n + m) of all test cases will not exceed 2 × 106, and the sum of pi of all
test cases will not exceed 106.
Output
For each test case, if such permutation exists, ﬁrst output Yes in one line. Then output n integers
q1, q2, · · · , qn separated by a space in the second line indicating the answer. If there are multiple valid
answers, you can output any of them.
If there is no such permutation, simply output No in one line.
Please, DO NOT output extra spaces at the end of each line, or your solution may be considered incorrect!
standard input
standard output
Yes
3 1 2
No
No
Example
3
3 6
3 3 1 5
2 5 3
2 2 6
2 3
3 1 3 2
2 3 1
1 3
2 2 1
Note
For the ﬁrst sample test case, by executing the operations in either order of {1, 2, 3} or {3, 1, 2} yields the
same resulting sequence {1, 3, 2, 0, 2, 3}.
Page 10 of 20
The 2023 ICPC Asia Nanjing Regional Contest
2023/11/05
Problem G. Knapsack
Little Cyan Fish, an inexperienced businessman, recently launched a store named Queen’s Organic Jewelry.
This jewelry store houses n gemstones, where the i-th gemstone is priced at wi dollar and has a beauty of
vi. Prior to visiting the store, you have W dollars in hand, which you plan to use to purchase gemstones
of the greatest possible total beauty.
Interestingly, Little Cyan Fish’s store is running a promotion today. Any visitor to the store can select
any k gemstones and take them home absolutely free of charge! With this opportunity at hand, you’re
keen to know the maximum total beauty of gemstones you could obtain with your W dollars, assuming
you adopt the optimal strategy.
Please bear in mind that the store stocks only one unit of each gemstone, so you cannot obtain the same
gemstone more than once. Also note that you don’t have to spend all the money.
Input
There is only one test case in each test ﬁle.
The ﬁrst line of the input contains three integers n, W and k (1 ≤ n ≤ 5 × 103, 1 ≤ W ≤ 104, 0 ≤ k ≤ n),
indicating the total number of gemstones in the store, the amount of money you have and the number of
gemstones you can take for free.
For the following n lines, the i-th line contains two integers wi and vi (1 ≤ wi ≤ W , 1 ≤ vi ≤ 109),
indicating the price and the beauty of the i-th gemstone.
Output
Output one line containing one integer indicating the answer.
standard input
standard output
35
129
Examples
4 10 1
9 10
10 1
3 5
5 20
5 13 2
5 16
5 28
7 44
8 15
8 41
Note
In the ﬁrst example, Little Cyan Fish’s shop holds 4 gemstones and you are permitted to take 1 gemstone
for free. One optimal strategy involves taking the ﬁrst gemstone for free, and purchasing the third and
fourth gemstones.
Gemstone Price wi Beauty vi
9
10
3
5
10
1
5
20
1
2
3
4
Action
Take for free
/
Purchase
Purchase
So the answer is 10 + 5 + 20 = 35.
Page 11 of 20
The 2023 ICPC Asia Nanjing Regional Contest
2023/11/05
Problem H. Puzzle: Question Mark
XingHui is a puzzle master. Today, she is playing a puzzle called Filling with Question Marks. The puzzle
contains a grid of n rows and n columns, and a handful of question mark pieces (QM pieces). A QM piece
occupies 4 cells, as shown in the following ﬁgure.
A QM piece (It looks like a question mark, I suppose?)
QM pieces must be placed entirely inside the grid and pieces can be rotated by a multiple of 90 degrees
and/or ﬂipped. More precisely, there are 8 types of QM pieces, as shown below.
Any two QM pieces cannot occupy the same cell. The goal of the puzzle is to ﬁnd a way to place the
maximum number of QM pieces on the n × n grid.
XingHui wonders if you could solve the puzzle successfully.
Input
There are multiple test cases. The ﬁrst line of the input contains a single integer T indicating the number
of test cases. For each test case:
The ﬁrst and only line contains one integer n (1 ≤ n ≤ 2 × 103) indicating the size of the grid.
It is guaranteed that the sum of n2 of all test cases will not exceed 5 × 106.
Output
For each test case:
First output one line containing one integer indicating the maximum number of QM pieces placed on the
grid.
Page 12 of 20
The 2023 ICPC Asia Nanjing Regional Contest
2023/11/05
Then output n lines. Each of these lines contains n integers separated by a space. The j-th integer of the
i-th line ai,j indicates that the cell on the i-th row and j-th column belongs to the ai,j-th QM piece. If
ai,j is 0, it indicates that the corresponding cell is empty and does not belong to any QM piece.
If there are multiple solutions, output any of them.
Please, DO NOT output extra spaces at the end of each line, or your solution may be considered incorrect!
Example
2
3
4
standard input
standard output
2
0 1 1
2 2 1
2 1 2
4
1 1 2 2
1 2 3 2
4 1 4 3
4 4 3 3
Note
The sample test cases are shown below.
Page 13 of 20
The 2023 ICPC Asia Nanjing Regional Contest
2023/11/05
Problem I. Counter
There is a counter with two buttons. Pressing the “+” button will increase the value on the counter by 1
and pressing the “c” button will set the value on the counter to 0. The initial value on the counter is 0.
Someone has performed n operations on the counter. Each operation is to press one of the two buttons.
There are m known conditions where the i-th condition can be described as two integers ai and bi,
indicating that after the ai-th operation the value on the counter is bi.
Is there a way to press the buttons so that all known conditions are satisﬁed?
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains two integers n and m (1 ≤ n ≤ 109, 1 ≤ m ≤ 105) indicating the number of
operations and the number of known conditions.
For the following m lines, the i-th line contains two integers ai and bi (1 ≤ ai ≤ n, 0 ≤ bi ≤ 109) indicating
that after the ai-th operation the value on the counter is bi.
It’s guaranteed that the sum of m of all test cases will not exceed 5 × 105.
Output
For each test case output one line. If there exists a way to press the buttons so that all known conditions
are satisﬁed, output Yes. Otherwise output No.
standard input
standard output
Yes
No
No
Example
3
7 4
4 0
2 2
7 1
5 1
3 2
2 2
3 1
3 1
3 100
Note
For the ﬁrst sample test case, pressing buttons in the order of “++cc+c+” can satisfy all known conditions.
For the second sample test case, there are 8 ways to press the buttons 3 times.
Presses
ccc
cc+
c+c
c++
2-nd Op. Result
0
0
1
1
3-rd Op. Result
0
1
0
2
Presses
+cc
+c+
++c
+++
2-nd Op. Result
0
0
2
2
3-rd Op. Result
0
1
0
3
There is no way to satisfy all known conditions.
For the third sample test case, pressing the buttons 3 times can only make the value on the counter at
most 3. It can’t be 100.
Page 14 of 20
The 2023 ICPC Asia Nanjing Regional Contest
2023/11/05
Problem J. Suﬃx Structure
For a string u = u1 . . . un, let pre(u, i) be the preﬁx u1 . . . ui. In particular, pre(u, 0) is empty string.
For two strings u = u1 . . . un and v = v1 . . . vm, let u + v be the concatenation u1 . . . unv1 . . . vm.
You are given a string t = t1 . . . tm of length m and a tree T with (n + 1) vertices labeled with 0, 1, . . . , n
rooted at vertex 0. Each edge is associated with a character. Please note that in this problem, the alphabet
may contain more than 26 characters.
Consider the following function
f (i, j) = max{d(x) | sx is a suﬃx of si + pre(t, j)}
where si be the concatenation of characters on the shortest path from root to vertex i and d(i) be the
number of edges on the shortest path from the root to vertex i.
Your task is to compute the values of g1, g2, . . . , gm where gj =
n
(cid:80)
i=1
f (i, j).
Note that s0 is the empty string and empty string is a suﬃx of any string.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains two integers n and m (1 ≤ n, m ≤ 2 × 105).
The second line contains n integers p1, p2, . . . , pn (0 ≤ pi < i) where pi indicates the parent of vertex i.
The third line contains n integers c1, c2, . . . , cn (1 ≤ ci ≤ n) where ci indicates that the edge from vertex
pi to vertex i is associated with the ci-th character from the alphabet. It is guaranteed that pi (cid:54)= pj or
ci (cid:54)= cj for all i (cid:54)= j.
The fourth line contains m integers t1, t2, . . . , tm (1 ≤ ti ≤ n) where ti is the i-th character of string t.
It is guaranteed that neither the sum of n nor the sum of m will exceed 2 × 105.
Output
For each test case output one line containing m integers g1, g2, . . . , gm separated by a space.
Please, DO NOT output extra spaces at the end of each line, or your solution may be considered incorrect!
Example
standard input
standard output
17 26 22
8 5 5 5 5 5 5 5 5 5 5 5 5 5 10 5
2
11 3
0 1 2 0 4 5 4 6 0 9 10
1 3 2 2 1 3 4 1 3 2 1
3 2 4
5 16
0 0 0 1 4
1 2 3 2 2
2 1 3 3 2 1 3 2 1 3 2 2 1 1 2 1
Note
Let’s calculate f (11, 1) and f (11, 2) in the ﬁrst sample test case to help you further understand. We have
s11 = {3, 2, 1} so s11 + pre(t, 1) = {3, 2, 1, 3}. As s6 = {2, 1, 3} is its longest suﬃx existing in the tree,
f (11, 1) = d(6) = 3. Also s11 + pre(t, 1) = {3, 2, 1, 3, 2} and s3 = {1, 3, 2} is its longest suﬃx existing in
the tree, so f (11, 2) = d(3) = 3.
Page 15 of 20
The 2023 ICPC Asia Nanjing Regional Contest
2023/11/05
Problem K. Grand Finale
In Pigeland, Slay the Pig is the most popular roguelike game where players use card decks to challenge a
boss called Evil Potato Lord.
The general game rules are as follows:
1. Players start with a set of initial cards in their hand and a draw pile arranged from top to bottom.
2. At any given time, the player’s hand and the draw pile are the only places where cards are present.
3. Players can play cards from their hands, and each played card will lead to this card being discarded
ﬁrst, and then triggering certain eﬀects.
4. The player can only use the next card after all the eﬀects of the previously played card have been
triggered.
In this problem, for simplicity, we will only consider the eﬀect of drawing cards. The rules for drawing
cards are as follows:
1. When using cards that can draw some other cards, players will draw a certain number of cards from
the top of the draw pile into their hands in sequential order.
2. Players have a hand size limit of k, and at any given moment, the number of cards in a player’s
hand cannot exceed the limitation k.
3. When a player attempts to draw a card from the top of the draw pile and their hand already contains
k cards, the drawn card will be discarded from the draw pile without triggering any eﬀects and not
added to the hand.
4. When a player attempts to draw a card but the draw pile is empty, nothing will happen.
Decks based on the key card Grand Finale are the most powerful deck in the game. Once this card is
played, it will cause massive damage to all enemies and often leads to victory in the game. However, to
play the Grand Finale card, there are strict conditions. That is, the player’s draw pile must be empty,
which means that all cards must either be played, discarded, or in the player’s hand.
Bie-Bot is the smartest pig in Pigeland only after the Mysterious Oscar, and he is also playing a Grand
Finale-based deck, which can contain the following four types of cards:
1. Grand Finale: The most powerful card in the game, playing it will lead to an easy victory, and there
is exactly one Grand Finale in Bie-Bot’s deck. This card can only be played if there are no cards in
the draw pile.
2. Quick Slash: Using this card, you will draw one card from the draw pile.
3. Backﬂip: Using this card, you will draw two cards from the draw pile.
Page 16 of 20
The 2023 ICPC Asia Nanjing Regional Contest
2023/11/05
4. Wound : A status card that, once it is in your hand, can not be played.
At the beginning of the game, Bie-Bot was lucky to have drawn the only one Grand Finale in his starting
hand, and he also knows that each card in the draw pile from top to bottom. Now, his goal is to successfully
play the Grand Finale card. Bie-Bot wants to know, under his optimal strategy, what is the minimum
hand size limit k required for him to achieve his goal. As the third smartest player in Pigeland, can you
help him out?
More formally, you are given a string SH of length n representing Bie-Bot’s starting hand and a string
SP of length m representing the draw pile from top to bottom. Both strings consist of uppercase letters
‘G’, ‘Q’, ‘B’ and ‘W’, indicating that the card at the corresponding position in the starting hand or draw
pile is Grand Finale, Quick Slash, Backﬂip, or Wound, respectively. Bie-Bot can use the cards in his hand
according to the rules mentioned above. Please output the minimum hand size limit k (k ≥ n) such that
Bie-Bot can ﬁnally play the Grand Finale or state that there is no such k.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains two integers n and m (1 ≤ n, m ≤ 2500) indicating the number of cards in Bie-Bot’s
starting hand and draw pile.
The second line contains a string SH of length n to represent Bie-Bot’s starting hand, consisting of
uppercase letters ‘G’, ‘Q’, ‘B’, and ‘W’. It’s guaranteed that there is exactly one ‘G’ in SH .
The third line of the input contains a string SP of length m to represent Bie-Bot’s draw pile from top to
bottom, consisting of uppercase letters ‘Q’, ‘B’, and ‘W’.
It is guaranteed that the sum of (n + m) of all test cases will not exceed 5 × 104.
Output
For each test case output one line containing one integer indicating the minimum hand size k (k ≥ n)
that can lead to successfully playing Grand Finale, or IMPOSSIBLE if it can’t be played.
standard input
standard output
3
IMPOSSIBLE
Example
2
2 6
BG
BQWBWW
4 6
GQBW
WWWWQB
Note
We express the situation with “hand/deck” string. For the ﬁrst sample test case, one optimal strategy is:
1. BG/BQWBWW B−→ BQG/WBWW
2. BQG/WBWW Q
−→ BWG/BWW
3. BWG/BWW B−→ BWG/W (Discard one ‘W’ here due to hand size limit)
4. BWG/W B−→ WWG/∅ (Only draw one card here because there is no more card in the draw pile)
5. WWG/∅ G−→ Successfully playing Grand Finale!
Page 17 of 20
The 2023 ICPC Asia Nanjing Regional Contest
2023/11/05
Problem L. Elevator
There are n groups of parcels waiting to be delivered. There are ci parcels in the i-th group, where each
parcel has the same weight of wi (wi is either 1 or 2) and should be delivered to the fi-th ﬂoor.
There is an elevator which can carry parcels with a maximum total weight of k (k is even) for each ride.
The elevator will start from the ground ﬂoor and move gradually towards the hightest ﬂoor h where a
parcel in the elevator should be delivered and ﬁnally move back to the ground ﬂoor, costing h units of
electric power for that ride.
More formally, let (w, f ) be a parcel whose weight is w and should be delivered to the f -th ﬂoor. A multiset
(a set which allows duplicated elements) of parcels P can be delivered in the same ride if (cid:80)
w ≤ k.
This ride will cost max
(w,f )∈P
f units of electric power.
What’s the minimum total units of electric power needed to deliver all parcels?
(w,f )∈P
Note that each ride can contain parcels from diﬀerent groups and each group of parcels can be delivered
through multiple rides. You can treat this problem as if there are a total of
just that some parcels may have the same weight and the same destination.
n
(cid:80)
i=1
ci parcels to be delivered,
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains two integers n and k (1 ≤ n ≤ 105, 2 ≤ k ≤ 2 × 1010, k is even) indicating the
number of groups and the capacity of the elevator.
For the following n lines, the i-th line contains three integers ci, wi and fi (1 ≤ ci ≤ 105, wi ∈ {1, 2},
1 ≤ fi ≤ 105) indicating the number of parcels in the i-th group, the weight of each parcel and the
destination of the parcels.
It’s guaranteed that the sum of n over all test cases does not exceed 3 × 105.
Output
For each test case output one line containing one integer indicating the minimum total units of electric
power needed to deliver all parcels.
Example
standard input
standard output
2
4 6
1 1 8
7 2 5
1 1 7
3 2 6
8 1200000
100000 1 100000
100000 1 12345
100000 2 100000
100000 2 12345
100000 1 100000
100000 1 12345
100000 2 100000
100000 2 12345
24
100000
Page 18 of 20
The 2023 ICPC Asia Nanjing Regional Contest
2023/11/05
Note
For the ﬁrst sample test case we can follow this strategy:
• In the ﬁrst ride, deliver parcel (2, 6), (2, 6) and (2, 5). This ride costs 6 units of electric power.
• In the second ride, deliver parcel (1, 8), (1, 7), (2, 6) and (2, 5). This ride costs 8 units of electric
power.
• In the third ride, deliver parcel (2, 5), (2, 5) and (2, 5). This ride costs 5 units of electric power.
• In the fourth ride, deliver parcel (2, 5) and (2, 5). This ride costs 5 units of electric power.
The total units of electric power is 6 + 8 + 5 + 5 = 24. It can be proven that this is the minimum total
units of electric power needed.
For the second sample test case, all parcels can be delivered in the same ride.
Page 19 of 20
The 2023 ICPC Asia Nanjing Regional Contest
2023/11/05
Problem M. Trapping Rain Water
There is a histogram represented by an integer sequence a1, a2, · · · , an of length n. For the i-th bar from
left to right, its height is ai and its width is 1.
We’ll perform q modiﬁcations to the histogram. The i-th modiﬁcation can be represented by a pair of
integers (xi, vi) indicating that we’ll increase the height of the xi-th bar by vi.
After each modiﬁcation, answer the following query: Calculate how much water this histogram can trap
if a heavy rain pours onto it and ﬁlls all the pits as much as possible.
More formally, given an integer sequence a1, a2, · · · , an of length n, the i-th modiﬁcation will increase
by vi. After each modiﬁcation, answer the following query: Let fi = max(a1, a2, · · · , ai) and
axi
gi = max(ai, ai+1, · · · , an), calculate
n
(cid:88)
i=1
(min(fi, gi) − ai)
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains an integer n (1 ≤ n ≤ 105) indicating the number of bars in the histogram.
The second line contains n integers a1, a2, · · · , an (1 ≤ ai ≤ 106) where ai indicates the initial height of
the i-th bar.
The third line contains an integer q (1 ≤ q ≤ 105) indicating the number of modiﬁcations.
For the following q lines, the i-th line contains two integers xi and vi (1 ≤ xi ≤ n, 1 ≤ vi ≤ 106) indicating
that the i-th modiﬁcation increases the height of the xi-th bar by vi.
It is guaranteed that neither the sum of n nor the sum of q of all test cases will exceed 106.
Output
For each modiﬁcation output one line containing one integer indicating how much rain water this histogram
can trap.
Example
standard input
standard output
2
6
1 2 3 4 5 6
2
1 2
3 3
5
100 10 1 10 100
1
3 100
1
4
180
Page 20 of 20**