The 2022
Asia Nanjing Regional Contest
Contest Session
December 18, 2022
Problem List
Stop, Yesterday Please No More
Ropeway
Fabulous Fungus Frenzy
Chat Program
Color the Tree
Triangles
Inscryption
Factories Once More
Perfect Palindrome
Perfect Matching
NaN in a Heap
Proposition Composition
Drain the Water Tank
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
This problem set should contain 13 (thirteen) problems on 26 (twenty six) numbered pages.
Please inform a runner immediately if something is missing from your problem set.
Prepared by SUA Programming Contest Problem Setter Team.
https://sua.ac/
Hosted by
Problem Set Prepared by
It’s against the rules to open non-contest websites during the contest.
If you’re interested (which is our pleasure),
please scan the QR code only after the contest.
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Problem A. Stop, Yesterday Please No More
After the great success in 2018, 2019, 2020 and 2021, Nanjing University of Aeronautics and Astronautics
(NUAA) will host the International Collegiate Programming Contest (ICPC) Nanjing regional for the
ﬁfth time in a row.
Team Power of Two and team Three Hold Two won the champion title for Tsinghua University in
2018 and 2019. In 2020 and 2021, team Inverted Cross from Peking University won the back-to-back
champion titles. They also won the second place in the 45th ICPC World Finals held in Dhaka, which is
the best performance of East Continental teams in the past 6 years. We congratulate them and are very
excited to see them coming back and compete in Nanjing 2022!
This year, there are around 500 teams participating in the contest. There are at most 35 gold medals, 70
silver medals and 105 bronze medals that will be awarded. We are looking forward to seeing participants’
outstanding performance!
Although we can’t gather in Nanjing this time (yet again) due to the pandemic, we should still be grateful
for the hard work done by all staﬀ and volunteers for this contest. Thank you all for your great contribution
to this contest!
The 2018 ICPC Asia Nanjing Regional Contest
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
Page 1 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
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
In the 2021 contest, problem A, Oops, It’s Yesterday Twice More, also requires the contestants to
construct an operation sequence for the game:
This time, every cell in the grid stands exactly one kangaroo. You need to construct an operating
sequence consisting only of characters ‘U’, ‘D’, ‘L’, and ‘R’. After applying it, you must make sure
every kangaroo will gather at the speciﬁc cell (a, b). The length of the operating sequence cannot exceed
3(n − 1). As always, the kangaroos will move simultaneously according to the operation you command.
Now, in the 2022 contest, the kangaroo problem is back again! We don’t know why problem setters are
so obsessed with kangaroos but the problem is as follows:
You are given a grid with n rows and m columns. There is a hole in the cell on the ih-th row and the
jh-th column. All other cells are empty and there is one kangaroo standing in each cell.
Similarly, the kangaroos are controlled by pressing the button U, D, L, R on the keyboard. All kangaroos
will move simultaneously according to the button pressed. Speciﬁcally, for any kangaroo located in the
cell on the i-th row and the j-th column, indicated by (i, j):
1. Button U: it will move to (i − 1, j).
2. Button D: it will move to (i + 1, j).
3. Button L: it will move to (i, j − 1).
4. Button R: it will move to (i, j + 1).
If a kangaroo steps onto the hole (that is, i = ih and j = jh) or steps out of the grid, it will be removed
from the grid.
The problem is that, the exact value of ih and jh is not known. You’re only given an operating sequence
consisting only of characters ‘U’, ‘D’, ‘L’, and ‘R’, and an integer k indicating that after applying the
operating sequence, there are k kangaroos remaining on the grid.
Calculate the number of possible positions of the hole. That is, calculate the number of integer pairs
(ih, jh) such that:
• 1 ≤ ih ≤ n, 1 ≤ jh ≤ m.
• The hole is located at (ih, jh).
• After applying the given operating sequence, the number of kangaroos remaining on the grid is
exactly k.
Page 2 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains three integers n, m and k (1 ≤ n, m ≤ 103, 0 ≤ k < n × m) indicating the size of
the grid and the number of kangaroos remaining on the grid after applying the operating sequence.
The second line contains a string s1s2 · · · sl (si ∈ {‘U’, ‘D’, ‘L’, ‘R’}, 1 ≤ l ≤ 106) indicating the operating
sequence.
It’s guaranteed that neither the sum of n × m nor the total length of the operating sequences of each test
case will exceed 106.
Output
For each test case output one integer indicating the number of possible positions of the hole.
standard input
standard output
2
20
0
Example
3
4 5 3
ULDDRR
4 5 0
UUUUUUU
4 5 10
UUUUUUU
Note
For the ﬁrst sample test case there are 2 possible positions for the hole.
The ﬁrst possible position is (3, 4).
The second possible position is (4, 3).
Page 3 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Problem B. Ropeway
Purple Mountain (Zijin Shan) is one of the most famous mountain in Nanjing and its ropeway, the Purple
Mountain Ropeway, used to be the longest chairlift in China. Tourists can take the ropeway from the foot
of the mountain and go all the way up to the top in less than ten minutes.
The old Purple Mountain Ropeway. Photo by MiNe. Licensed under CC BY 2.0.
In order to build a ropeway, aside from the stations at the foot and the top of the mountain, we also need
to build supporting towers along the way. The engineers have built the stations at 0 and (n + 1) unit of
distance from the entrance of the ropeway and have investigated the cost to build a supporting tower at
1, 2, · · · , n unit of distance, which are a1, a2, · · · , an respectively.
Due to some of the considerations on engineering, supporting towers must be built at some position. Also,
to ensure the safety of the ropeway, the distance between neighboring supporting towers or stations must
be less than or equal to k. That is, let b0, b1, b2, · · · , bm, bm+1 be the ﬁnal positions to build two stations
and m supporting towers, where 0 ≤ m ≤ n and 0 = b0 < b1 < b2 < · · · < bm < bm+1 = n + 1, we have
bi − bi−1 ≤ k for all 1 ≤ i ≤ m + 1.
In the meantime, to make plans more ﬂexible, the engineers will temporarily change the cost sequence
for q times. The i-th change can be described as (pi, vi), which means changing the value of api
to vi
temporarily.
For each change, please calculate the minimum total cost to build supporting towers such that all
requirements above can be satisﬁed.
Please note again that all changes are temporary and independent from each other. That is, after
calculating the answer for a change, this change will be reverted and the cost sequence will be reverted
back to its original state.
Input
There are multiple test cases. The ﬁrst line of the input contain an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains two integers n and k (1 ≤ n ≤ 5 × 105, 1 ≤ k ≤ min(n + 1, 3 × 103)) indicating the
number of candidate positions to build supporting towers and the maximum distance between neighboring
supporting towers or stations.
The second line contains n integers a1, a2, · · · , an (1 ≤ ai ≤ 109) where ai indicates the cost to build a
supporting tower at i unit of distance.
Page 4 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
The third line contains a binary string s1s2 · · · sn of length n (si ∈ {‘0’, ‘1’}). If si = ‘1’ you must build a
supporting tower at i unit of distance. If si = ‘0’ you can decide whether to build a supporting tower at
i unit of distance.
The fourth line contains an integer q (1 ≤ q ≤ 3 × 103) indicating the number of changes.
For the following q lines, the i-th line contains two integers pi and vi (1 ≤ pi ≤ n, 1 ≤ vi ≤ 109) indicating
the i-th change.
It’s guaranteed that the sum of n of all test cases will not exceed 2 × 106. It’s also guaranteed that neither
the sum of k nor the sum of q of all test cases will exceed 104.
Output
For each change output one line containing one integer indicating the minimum total cost to build
supporting towers after temporarily applying the change.
Example
standard input
standard output
206
214
0
100
3
10 3
5 10 7 100 4 3 12 5 100 1
0001000010
2
2 3
6 15
5 6
1 1 1 1 1
00000
1
3 100
5 6
1 1 1 1 1
00100
1
3 100
Note
For the ﬁrst sample test case:
• By applying the ﬁrst change, the cost sequence is now {5, 3, 7, 100, 4, 3, 12, 5, 100, 1}. We should
build supporting towers at 2, 4, 6 and 9 unit of distance to minimize the total cost.
• By applying the second change the cost sequence is now {5, 10, 7, 100, 4, 15, 12, 5, 100, 1}. We should
build supporting towers at 1, 4, 5, 8 and 9 unit of distance to minimize the total cost.
For the second sample test case, no supporting towers are needed.
For the third sample test case we have to build a supporting tower at 3 unit of distance, so the cost is
just a3.
Page 5 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Problem C. Fabulous Fungus Frenzy
As the Traveler, you are exploring the world of Teyvat in the world-famous game Genshin Impact. After
visiting Monstadt, Liyue and Inazuma, now you are in the nation of Sumeru.
Fungi are an enemy group found in Sumeru. They are an evolved species of mushrooms with increased
abilities to reproduce and protect the ﬂora. Despite their lovely appearance, fungi are actually very
dangerous creatures. They are considered Tri-Lakshana Creatures and thus Pyro and Electro will have
adverse eﬀects on them. When inﬂicted with Pyro, they enter a Scorched state, attacking signiﬁcantly
slower but dealing more damage. On the other hand, Electro causes them to enter an Activated state,
attacking signiﬁcantly faster. Since various kinds of fungi are able to discharge diﬀerent skills of diﬀerent
elements, one can see that they can actually form a very strong team. You start to wonder the possiblity
of teaming up with fungi if you can make them listen to your instructions.
Luckily, in the event Fabulous Fungus Frenzy, you are able to control fungi and let them ﬁght enemies! You
are invited to compete in the Nilotpala Cup Beast Tamers Tournament. By the gadget called the Wisdom
Orb, you can capture and put together your own team of Fungi. However, to win the tournament, you
also need to pass the Coruscating Potential challenge to cultivate Fungi and unlock their special skills.
During the Coruscating Potential challenge, you must use Floral Jellies to form blends that your fungi
enjoy. Once they have absorbed them, they will awaken their potential.
Speciﬁcally, you are given an initial conﬁguration of the Floral Jellies blend, represented by an n × m
matrix. For all 1 ≤ i ≤ n and 1 ≤ j ≤ m, each entry (i, j) lies a Floral Jelly. The value of entries represents
the type of Floral Jellies. Equal value of entries indicates that they are the same type of jellies.
You are allowed to perform 3 kinds of operations: Switch, Rotate and Preset.
Page 6 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Switch: For any two adjacent Floral Jellies, you can use one Switch operation to exchange the positions
of them.
Speciﬁcally, two adjacent Floral Jellies located at (x1, y1) and (x2, y2) are considered adjacent if and only
if |x1 − x2| + |y1 − y2| = 1. After the Switch, the Floral Jellies located at (x1, y1) and (x2, y2) will be equal
to the previous ones located at (x2, y2) and (x1, y1) respectively.
Rotate: For any four Floral Jellies forming a 2 × 2 block, you can use one Rotate operation to shift the
positions of them once in a clockwise direction.
Speciﬁcally, a 2 × 2 block means arbitrary four Floral Jellies located at (x, y), (x, y + 1), (x + 1, y + 1)
and (x + 1, y) satisfying 1 ≤ x < n and 1 ≤ y < m. After the Rotate, the Floral Jellies located at (x, y),
(x, y + 1), (x + 1, y + 1) and (x + 1, y) will be equal to the previous ones located at (x + 1, y), (x, y),
(x, y + 1) and (x + 1, y + 1) respectively.
Preset: For any Floral Jellies forming a n(cid:48) × m(cid:48) block (1 ≤ n(cid:48) ≤ n, 1 ≤ m(cid:48) ≤ m), you can place a
pre-existing formula of the same size directly onto the corresponding slot and replace every Floral Jelly
with the type on the formula. A preset formula is represented by a n(cid:48) × m(cid:48) matrix F.
Speciﬁcally, for arbitrary Floral Jellies located at (x+i, y +j) where 1 ≤ x ≤ n−n(cid:48) +1, 1 ≤ y ≤ m−m(cid:48) +1,
0 ≤ i < n(cid:48) and 0 ≤ j < m(cid:48), after a Preset operation with the preset formula F, all Floral Jellies located
at (x + i, y + j) will be replaced by a Floral Jelly of the type in (i, j) of F.
The challenge requires you to turn the Floral Jellies blends to the target conﬁguration. That is, after
processing all operations, each position must be occupied by a Floral Jelly of the required type.
Page 7 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Input
There is only one test case in each test ﬁle.
The ﬁrst line contains three integers n, m and k (2 ≤ n, m ≤ 20, 1 ≤ k ≤ 20) indicating the size of the
initial conﬁguration of the Floral Jellies and the number of preset formulas.
For the following n lines, the i-th line contains a string si,1si,2 · · · si,m where si,j indicates the type of jelly
on the i-th row and the j-th column of the initial conﬁguration.
Then an empty line follows.
For the following n lines, the i-th line contains a string ti,1ti,2 · · · ti,m where ti,j indicates the type of jelly
on the i-th row and the j-th column of the target conﬁguration.
Then k preset formulas follow. For the p-th preset formula:
There will ﬁrst be an empty line.
The next line contains two integers np and mp (1 ≤ np ≤ n, 1 ≤ mp ≤ m) indicating the matrix size of
the preset formula.
For the following np lines, the i-th line contains a string f (p)
jelly on the i-th row and the j-th column of the p-th preset formula.
There are 62 types of Floral Jellies in all, denoted by lowercase letters (‘a’ to ‘z’), uppercase letters (‘A’
to ‘Z’) and digits (‘0’ to ‘9’) respectively. Two Floral Jellies are considered the same if and only if they
are of the same character. All given strings will only consist of these 62 characters.
indicates the type of
i,2 · · · f (p)
i,mp
where f (p)
i,j
i,1 f (p)
Output
If the puzzle is unsolvable, output “−1” (without quotes).
Otherwise, output an integer r (0 ≤ r ≤ 4 × 105) in the ﬁrst line indicating the number of moves needed
to solve the puzzle.
Then output r lines, each of which contains three integers op, x and y, indicating an operation on the
current Floral Jellies blend. You should output the operations in the order they are carried out. The
available operations are listed as follows:
• −4 x y: Swaps the two jellies at (x, y) and (x − 1, y). There must be 1 < x ≤ n and 1 ≤ y ≤ m.
• −3 x y: Swaps the two jellies at (x, y) and (x + 1, y). There must be 1 ≤ x < n and 1 ≤ y ≤ m.
• −2 x y: Swaps the two jellies at (x, y) and (x, y − 1). There must be 1 ≤ x ≤ n and 1 < y ≤ m.
• −1 x y: Swaps the two jellies at (x, y) and (x, y + 1). There must be 1 ≤ x ≤ n and 1 ≤ y < m.
• 0 x y: Rotates the four jellies at (x, y), (x, y + 1), (x + 1, y + 1) and (x + 1, y) in clockwise direction.
There must be 1 ≤ x < n and 1 ≤ y < m.
• op x y: Covers the submatrix that contains all the jellies at (i, j) where x ≤ i ≤ x + nop − 1 and
y ≤ j ≤ y + mop − 1 with the op-th preset formula. There must be 1 ≤ op ≤ k, 1 ≤ x ≤ n − nop + 1
and 1 ≤ y ≤ m − mop + 1.
Here a jelly at (x, y) means it lies in the x-th row from the top to the bottom and the y-th column from
the left to the right.
In addition to the limitation of the total number of operations not exceeding 4×105, we also have a special
constraint on the preset operation. The total number of operations with 1 ≤ op ≤ k cannot exceed 400.
It can be proven that if the puzzle is solvable, there always exists a solution satisfying all the constraints.
Note that you don’t need to minimize the number of operations. If there are multiple valid solutions,
output any.
Page 8 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Examples
standard input
standard output
3 3 1
OOO
GOG
BGB
OOO
GGG
BBB
3 1
B
G
B
2 2 1
OO
OO
PP
PP
1 2
OP
4 8 4
11122222
33344444
55556666
77777777
NIxSHUOx
DExDUIxx
DANxSHIx
YUANSHEN
2 3
NIy
DEx
3 8
zzzzzzzz
DANNSH9I
YUA9SHEN
1 1
x
2 5
SHO8y
DUUI8
4
1 1 3
0 1 2
-1 3 2
-4 3 3
-1
13
2 2 1
-3 3 4
-2 3 8
1 1 1
4 1 4
0 1 6
3 1 3
3 1 8
3 2 3
3 2 7
3 2 8
3 3 4
3 3 8
Page 9 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Note
We explain the ﬁrst sample test case below.
Page 10 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Problem D. Chat Program
You’re the researcher of the International Chat Program Company (ICPC). Today, you discover the
following chat history when reviewing some research data.
SUA (2022/12/04 23:01:25)
I’m out of ideas for competitive programming problems! Please give me a problem about sequences.
BOT (2022/12/04 23:01:27)
Sure. Here is a competitive programming problem about sequences.
Given an integer sequence a1, a2, · · · , an of length n and four other integers k, m, c and d, your goal is to
maximize the k-th largest element in the sequence.
To achieve the goal, you can perform the following operation at most once: select a continuous sub-array
of length m and add an arithmetic sequence with length m, initial term c and common diﬀerence d to the
sub-array.
More formally, you can select an integer p satisfying 1 ≤ p ≤ n − m + 1 and add (c + di) to ap+i for all
0 ≤ i < m.
Calculate the largest possible value of the k-th largest element in the sequence after at most one operation.
The k-th largest element in the sequence is the k-th element in the sorted sequence after sorting all
elements from the largest to the smallest. For example, the 3rd largest element in sequence {5, 7, 1, 9} is
5, while the 3rd largest element in sequence {9, 7, 5, 9} is 7.
SUA (2022/12/05 00:15:17)
This problem seems diﬃcult! Please teach me the solution.
BOT (2022/12/05 00:15:30)
Sure. Firstly, we can...
[DATA EXPUNGED]
Unfortunately, parts of the chat history are lost due to a disk failure. You’re amazed at how a chat
program can create a competitive programming problem. To verify whether the chat program can create
valid problems, you decide to try on this problem.
Input
There is only one test case in each test ﬁle.
The ﬁrst line contains ﬁve integers n, k, m, c and d (1 ≤ k, m ≤ n ≤ 2 × 105, 0 ≤ c, d ≤ 109) indicating
the length of the sequence, your goal, the length, initial term and common diﬀerence of the arithmetic
sequence.
The second line contains n integers a1, a2, · · · , an (0 ≤ ai ≤ 109) indicating the sequence.
Output
Output one line containing one integer indicating the largest possible value of the k-th largest element in
the sequence after at most one operation.
Page 11 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Examples
standard input
standard output
6 4 3 1 2
1 1 4 5 1 4
7 3 2 4 0
1 9 1 9 8 1 0
8 3 5 0 0
2 0 2 2 1 2 1 8
Note
4
9
2
For the ﬁrst sample test case, we can choose p = 3 so the sequence becomes {1, 1, 5, 8, 6, 4}. The 4-th
largest element in the sequence is 4.
For the second sample test case, we can choose p = 5 so the sequence becomes {1, 9, 1, 9, 12, 5, 0}. The
3-rd largest element in the sequence is 9.
For the third sample test case, it is easy to see that the operation does not change the sequence, so we
choose not to perform the operation. The 3-rd largest element in the sequence is 2.
OpenAI ChatGPT is encouraging the contestants
Page 12 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Problem E. Color the Tree
There is a rooted tree of n vertices. The vertices are numbered from 1 to n (both inclusive) and the tree
is rooted at 1. All of the n vertices are white at the beginning and you need to color all the vertices black.
To help you achieve the goal we will provide you with n types of operations, numbered from 0 to (n − 1)
(both inclusive). Operation i (0 ≤ i ≤ n − 1) requires you to ﬁrst select a vertex u, then color all the
vertices v satisfying the following conditions black:
• Vertex v is in the subtree rooted at u, which means u = v or u is an ancestor of v.
• The distance between vertices u and v is exactly i. Here the distance between u and v is the minimum
number of edges we need to go through to reach v from u.
The cost of performing operation i once is given as ai. A vertex can be colored more than once and all
operations can be performed any number of times. Calculate the minimum total cost to color all the
vertices black.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains an integer n (2 ≤ n ≤ 105) indicating the size of the tree.
The second line contains n integers a0, a1, · · · , an−1 (1 ≤ ai ≤ 109) where ai indicates the cost of
performing operation i once.
For the following (n − 1) lines, the i-th line contains two integers ui and vi (1 ≤ ui, vi ≤ n, ui (cid:54)= vi)
indicating an edge connecting vertices ui and vi.
It’s guaranteed that the sum of n of all test cases will not exceed 3 × 105.
Output
For each test case output one line containing one integer indicating the minimum total cost to color the
tree black.
Example
standard input
standard output
3
4
10 15 40 1
1 2
2 3
2 4
5
10 5 1 100 1000
1 2
2 3
2 4
4 5
4
1000 200 10 8
1 2
2 3
3 4
35
17
1218
Page 13 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Note
The ﬁrst sample test case is illustrated below. The answer is 15 + 10 + 10 = 35.
The second sample test case is illustrated below. The answer is 5 + 10 + 1 + 1 = 17.
Page 14 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Problem F. Triangles
There is a square on the plane. The coordinates of its lower left corner, upper left corner, lower right
corner and upper right corner are (0, 0), (0, 109), (109, 0) and (109, 109) respectively.
Given a positive integer k, you need to partition this square into exactly k acute triangles. That is, ﬁnd
k acute triangles where any two triangles do not overlap (however they can share a point or a segment)
and the union of all triangles equals the square.
Input
There is only one test case in each test ﬁle.
The ﬁrst only line contains a single integer k (1 ≤ k ≤ 50).
Output
If there doesn’t exist a valid partition, output “No” (without quotes).
Otherwise, ﬁrst output “Yes” (without quotes) in one line. Each of the following k lines contains six
numbers x1, y1, x2, y2, x3 and y3 separated by a space, which means that the three points (x1, y1),
(x2, y2) and (x3, y3) form an acute triangle. Note that the k acute triangles must be a partition of the
square.
To avoid issues related to precisions, we additionally require that the coordinates of the vertices of all
triangles must be integers. It can be proven that for all possible inputs of this problem, if the square can
be partitioned into k acute triangles, there always exists a partition satisfying all the constraints.
Examples
2
No
standard input
standard output
Page 15 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
24
standard input
standard output
Yes
0 0 500000000 0 400000000 300000000
1000000000 0 500000000 0 600000000 300000000
0 0 0 500000000 300000000 400000000
0 1000000000 0 500000000 300000000 600000000
0 1000000000 500000000 1000000000 400000000 700000000
1000000000 1000000000 500000000 1000000000 600000000 700000000
1000000000 1000000000 1000000000 500000000 700000000 600000000
1000000000 0 1000000000 500000000 700000000 400000000
0 0 400000000 300000000 300000000 400000000
0 500000000 300000000 400000000 300000000 600000000
0 1000000000 300000000 600000000 400000000 700000000
500000000 1000000000 400000000 700000000 600000000 700000000
1000000000 1000000000 600000000 700000000 700000000 600000000
1000000000 500000000 700000000 600000000 700000000 400000000
1000000000 0 700000000 400000000 600000000 300000000
500000000 0 400000000 300000000 600000000 300000000
500000000 500000000 400000000 300000000 300000000 400000000
500000000 500000000 300000000 400000000 300000000 600000000
500000000 500000000 300000000 600000000 400000000 700000000
500000000 500000000 400000000 700000000 600000000 700000000
500000000 500000000 600000000 700000000 700000000 600000000
500000000 500000000 700000000 600000000 700000000 400000000
500000000 500000000 700000000 400000000 600000000 300000000
500000000 500000000 600000000 300000000 400000000 300000000
Note
The following ﬁgure shows the division given by the second sample case.
Page 16 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Problem G. Inscryption
You are lost deep in the forest. The only thing that is still accompanying you is your stoat. It has an
initial attack of 1. It is your only Beast at the beginning.
A single path revealed itself before you. On the path are n event marks. Every event mark falls into one
of the following:
• Card Choice: A dentizen of the forest shall grace your caravan. You will gain an additional Beast.
It will always have an initial attack of 1.
• Mysterious Stone: You will be compelled to make a worthy sacriﬁce. Two Beasts from your
caravan of your choice will perform the ritual: one to be lost forever, adding its attack onto the
other. Failure to perform the ritual will forbid you to go on.
• Fork in the Road: You will choose to trigger either a Card Choice or a Mysterious Stone. You
can’t choose to do nothing.
When you walk through the winding road, the event marks will be triggered in order. Find out the
maximum average of attack for your Beasts you can achieve after all event marks are completed.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains one integer n (1 ≤ n ≤ 106) indicating the number of event marks.
The second line contains n integers a1, a2, · · · , an (−1 ≤ ai ≤ 1) where ai indicates the type of the i-th
event mark: 1 means a Card Choice, −1 means a Mysterious Stone and 0 means a Fork in the Road.
It’s guaranteed that the sum of n over all test cases does not exceed 106.
Output
For each test case output one line.
If it is impossible to complete all event marks, output one integer −1.
Otherwise it can be proven that the answer is a rational number p(cid:48)
p
q
is the simplest fraction representation of p(cid:48)
q(cid:48) .
is the simplest fraction representation of p(cid:48)
q(cid:48) if p
q = p(cid:48)
p
q
q(cid:48) . Output two integers p and q where
q(cid:48) and the greatest common divisor of p and q is 1.
Example
standard input
standard output
6
7
1 1 1 -1 1 1 -1
4
1 0 -1 0
4
0 -1 -1 0
1
0
2
0 0
1
-1
3 2
3 1
-1
1 1
2 1
-1
Page 17 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Note
The ﬁrst sample test case is explained as follows:
Event
1
1
1
−1
1
1
−1
Action
Gain additional Beast
Gain additional Beast
Gain additional Beast
Choose Beasts with attack 1 and 1
Gain additional Beast
Gain additional Beast
Choose Beasts with attack 2 and 1
Beasts
{1, 1}
{1, 1, 1}
{1, 1, 1, 1}
{2, 1, 1}
{2, 1, 1, 1}
{2, 1, 1, 1, 1}
{3, 1, 1, 1}
The average attack is 3+1+1+1
4
The second sample test case is explained as follows:
= 6
4 = 3
2
.
Event
1
0
−1
0
Action
Gain additional Beast
Trigger Card Choice and gain additional Beast
Choose Beasts with attack 1 and 1
Trigger Mysterious Stone and choose Beasts with attack 2 and 1
Beasts
{1, 1}
{1, 1, 1}
{2, 1}
{3}
The average attack is 3
1
.
The third sample test case is explained as follows:
Event
0
−1
−1
Action
Trigger Card Choice and gain additional Beast
Choose Beasts with attack 1 and 1
Not enough Beasts
Beasts
{1, 1}
{2}
Failure
Page 18 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Problem H. Factories Once More
There is a kingdom consisting of n cities. The cities are numbered from 1 to n (both inclusive) and there
are (n − 1) bidirectional roads connecting them. For each pair of cities, the residents can arrive one from
another one through these roads.
The queen has recently decided to construct k new factories. To avoid contamination, she requires that a
city can have at most one factory.
You, as the royal designer, are appointed to arrange the construction and meanwhile, maximize the sum
of distances between every two factories.
The distance between two factories is the length of the shortest path between the two cities where the
two factories belong to. The length of a path is the sum of length of the edges in the path.
Input
There is only one test case in each test ﬁle.
The ﬁrst line contains two integers n and k (2 ≤ n ≤ 105, 2 ≤ k ≤ n) indicating the number of cities and
the number of new factories.
For the following (n − 1) lines, the i-th line contains three integers ui, vi and wi (1 ≤ ui, vi ≤ n, u (cid:54)= v,
1 ≤ w ≤ 104) indicating a road connecting city ui and vi and its length is wi.
Output
Output one line containing one single integer, indicating the maximum sum of distances between every
two factories.
standard input
standard output
22
Example
6 3
1 2 3
2 3 2
2 4 1
1 5 2
5 6 3
Note
The sample test case is shown as follows.
We can choose to build factories in cities 3, 4 and 6. Let d(i, j) be the length of the shortest path between
cities i and j, the answer is d(3, 4) + d(3, 6) + d(4, 6) = 3 + 10 + 9 = 22.
Page 19 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Problem I. Perfect Palindrome
Given a string S = s0s1 · · · sn−1 of length n, let f (S, d) be the string obtained by shifting S to the left d
times. That is f (S, d) = s(d+0) mod ns(d+1) mod n · · · s(d+n−1) mod n. We say S is a perfect palindrome if for
all non-negative integer d, f (S, d) is a palindrome.
You’re now given a string A = a0a1 · · · an−1 of length n consisting only of lower-cased English letters. You
can perform the following operation on A any number of times (including zero times): Choose an integer
i such that 0 ≤ i < n and change ai to any lower-cased English letter.
Calculate the minimum number of operations needed to change A into a perfect palindrome.
We say a string P = p0p1 · · · pn−1 of length n is a palindrome, if pi = pn−1−i for all 0 ≤ i < n.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst and only line contains a string a0a1 · · · an−1 (1 ≤ n ≤ 105) consisting only of lower-cased English
letters.
It is guaranteed that the total length of strings of all test cases will not exceed 106.
Output
For each test case output one line containing one integer indicating the minimum number of operations
needed to change A into a perfect palindrome.
Example
2
abcb
xxx
Note
standard input
standard output
2
0
For the ﬁrst sample test case, we can change the ﬁrst and the third characters to ‘b’ so the string becomes
“bbbb”. It is easy to see that for all non-negative integer d, f (“bbbb”, d) = “bbbb” and “bbbb” is a
palindrome, so “bbbb” is a perfect palindrome. These changes cost us 2 operations and it can be proven
that this is the minimum number of operations needed.
For the second sample test case, “xxx” is already a perfect palindrome, so no changes are needed.
Page 20 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Problem J. Perfect Matching
Given an undirected graph with n vertices (n is even) and also given n integers a1, a2, · · · , an, for all
positive integers i and j satisfying 1 ≤ i < j ≤ n and |i − j| = |ai − aj| (|x| indicates the absolute value
of x) we connect vertices i and j with an undirected edge in the graph. It’s obvious that this undirected
graph does not contain self loops or multiple edges.
Find a perfect matching of this undirected graph, or state that a perfect matching does not exist.
Recall that a perfect matching of a graph is a subset of size n
2
each vertex in the graph is connected by one edge in this subset.
of all the edges in the graph, such that
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains an even integer n (2 ≤ n ≤ 105) indicating the number of vertices in the undirected
graph.
The second line contains n integers a1, a2, · · · , an (−109 ≤ ai ≤ 109).
It’s guaranteed that the sum of n of all test cases does not exceed 106.
Output
For each test case, if there does not exist a perfect matching output “No” (without quotes) in one line; If
lines where
there exists a perfect matching ﬁrst output “Yes” (without quotes) in one line, then output n
2
the i-th line contains two integers ui and vi separated by a space indicating the two vertices connected
by the i-th edge in the perfect matching. If there are multiple valid answers, output any.
Example
standard input
standard output
3
6
14 22 33 11 25 36
4
100 10 98 12
4
1 3 5 7
Yes
1 4
5 2
6 3
Yes
1 3
4 2
No
Page 21 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Problem K. NaN in a Heap
Prerequisite: NaN
NaN (Not a Number) is a special ﬂoating-point value introduced by the IEEE 754 ﬂoating-point standard
in 1985. The standard speﬁcies that, when NaN is compared with a ﬂoating-point value x (x can be positive,
zero, negative, or even NaN itself), the following results should be returned.
Comparison NaN ≥ x
Result
False
NaN ≤ x
False
NaN > x
False
NaN < x
False
NaN = x
False
NaN (cid:54)= x
True
Prerequisite: Heap
A heap is a data structure which can be represented by a sequence with special properties. The following
algorithm demonstrates how to insert n ﬂoating-point values a1, a2, · · · , an into a min-heap H in order,
where H is a sequence and is initially empty.
In the following algorithm, let hi be the i-th element in sequence H, and let j/2 be the maximum integer
x satisfying 2x ≤ j.
Algorithm 1 Heapify
1: function Heapify(A)
2:
Let H be an empty sequence.
for i ← 1 to n do
3:
4:
5:
6:
7:
8:
9:
10:
11:
12:
13:
(cid:46) n is the number of elements to be inserted into heap.
Append ai to the back of H.
j := i
while j > 1 do
(cid:46) Recall that if hj or hj/2 is NaN, this expression will be false.
if hj < hj/2 then
Swap hj and hj/2.
j := j/2
else
break
end if
end while
14:
end for
return H
15:
16: end function
Problem
Given an integer n, consider permutations of these n elements: all integers from 1 to (n − 1) (both
inclusive), as well as a NaN value. We say a permutation P of these n elements is a “heap sequence”, if
there exists a permutation Q also of these n elements satisfying P = HEAPIFY(Q).
We now randomly pick a permutation of these n elements with equal probability (that is, the probability
), calculate the probability that the picked permutation is a
of a speciﬁc permutation to be picked is 1
n!
heap sequence.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T (1 ≤ T ≤ 103) indicating
the number of test cases. For each test case:
The ﬁrst and only line contains an integer n (1 ≤ n ≤ 109).
Page 22 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Output
For each test case output one line containing the answer.
It can be proven that the answer is a rational number p
. To avoid issues related to precisions, please
q
output the integer (pq−1 mod M ) as the answer, where M = 109 + 7 and q−1 is the integer satisfying
qq−1 ≡ 1 (mod M ).
Example
5
1
3
7
10
20221218
Note
standard input
standard output
1
666666672
55555556
596445110
3197361
For the second sample test case, there are 4 heap sequences.
• {NaN, 1, 2} = HEAPIFY({NaN, 1, 2}).
• {NaN, 2, 1} = HEAPIFY({NaN, 2, 1}).
• {1, NaN, 2} = HEAPIFY({1, NaN, 2}) = HEAPIFY({2, NaN, 1}).
• {1, 2, NaN} = HEAPIFY({1, 2, NaN}) = HEAPIFY({2, 1, NaN}).
So the answer is 4
2 × 333333336 mod M = 666666672.
3! = 2
3
in rational number. As 3 × 333333336 ≡ 1 (mod M ), we should output
Page 23 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Problem L. Proposition Composition
These is an undirected connected graph G with n vertices and (n − 1) edges. The vertices are numbered
from 1 to n (both inclusive) and the i-th edge connects vertices i and (i + 1).
There will be m extra edges added to this graph. Each addition is permanent. After each edge is added,
output the number of ways to choose two edges e and f from the graph such that if both edges e and
f are removed from the graph, the graph will become disconnected (that is, the graph will have at least
two connected components).
Note that ﬁrst choosing e then choosing f is considered the same way as ﬁrst choosing f then choosing e.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains two integers n and m (1 ≤ n, m ≤ 2.5 × 105) indicating the size of the graph and
the number of extra edges.
For the following m lines, the i-th line contains two integers ui and vi (1 ≤ ui, vi ≤ n) indicating the i-th
extra edge connects vertices ui and vi.
It’s guaranteed that neither the sum of n nor the sum of m over all test cases will exceed 2.5 × 105.
Output
For each test case output m lines where the i-th line contains the answer after the i-th extra edge is
added.
standard input
standard output
6
5
6
21
24
10
15
12
3
2
Example
3
4 3
2 4
4 2
3 3
7 3
3 4
1 2
1 7
6 4
1 3
4 6
2 5
3 4
Note
We explain the ﬁrst sample test case as follows.
After adding the ﬁrst extra edge, removing any two edges will make the graph disconnected. So the answer
is 6.
After adding the second extra edge, we can choose original edge 1 and any other edge, or choose original
edge 2 and original edge 3. The answer is 4 + 1 = 5.
After adding the third extra edge, we can choose original edge 1 and any other edge, or choose original
edge 2 and original edge 3. The answer is 5 + 1 = 6.
Page 24 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Problem M. Drain the Water Tank
The water plant has made a new water tank with a polygon shape and negligible thickness recently.
To bring the water tank into service, the engineers are going to install some drain valves on the tank. A
drain valve is considered a point on the water tank, and the water will ﬂow out of the tank through the
drain valve when it is on.
As illustrated above, valves are represented by purple dots and the light blue areas are the water remaining
in the tank after all valves are turned on.
You, as the chief engineer, are willing to know the minimum number of drain valves needed so that all
the water in the tank can be drained oﬀ when turning on all the drain valves simultaneously.
You may assume that the water is an ideal ﬂuid and no atmospheric pressure here, so the water always
tends to ﬂow to somewhere strictly lower, even when the water is on a horizontal stage.
Input
There is only one test case in each test ﬁle.
The ﬁrst line of the input contains an integer n (3 ≤ n ≤ 2 × 103) indicating the number of vertices of
the polygon (that is, the shape of the water tank).
For the following n lines, the i-th line contains two integers xi and yi (|xi|, |yi| ≤ 104) indicating the
coordinate of the i-th vertex of the polygon. Vertices are given in counter-clockwise order.
The polygon is simple. That is, its vertices are distinct and no two edges of the polygon intersect or
touch, except that consecutive edges touch at their common vertex. It is NOT guaranteed that no two
consecutive edges are collinear.
Output
Output one line containing one integer indicating the minimum number of drain valves that suﬃces to
drain the water tank.
Page 25 of 26
The 2022 ICPC Asia Nanjing Regional Contest
2022/12/18
Examples
standard input
standard output
2
1
2
6
0 0
1 1
2 1
3 0
3 2
0 2
8
4 4
0 4
0 2
1 2
2 2
2 0
3 0
4 0
7
1 0
3 4
0 3
1 2
2 3
1 1
0 2
Note
In the ﬁrst sample test case, two drain valves installed at (0, 0) and (3, 0) are suﬃcient to drain the water
tank.
In the second sample test case, a single drain valve installed at (3, 0) is suﬃcient to drain the water tank.
Actually, it is suﬃcient to install the valve at (x, 0) where 2 ≤ x ≤ 4.
In the third sample test case, two drain valves installed at (1, 0) and (1, 2) are suﬃcient to drain the water
tank.
Page 26 of 26**