ICPC Asia Pacific Regionals 2020
ICPC Asia Yokohama
Regional Contest
Official Problem Set
icpc global sponsor
programming tools
icpc international collegiate
programming contest
icpc.foundation
icpc diamond
regional sponsor
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2021–03–17
Problem A
Three-Axis Views
Time Limit: 2 seconds
A friend of yours is an artist designing Image-Containing Projection Cubes (ICPCs). An ICPC
is a crystal cube with its side of integer length. Some of its regions are made opaque through
an elaborate laser machining process. Each of the opaque regions is a cube of unit size aligned
with integer coordinates.
Figure A.1 depicts an ICPC as given in the Sample Input 1. Here, the green wires correspond
to the edges of the crystal cube. The blue small cubes correspond to the cubic opaque regions
inside the crystal.
Figure A.1. ICPC of Sample Input 1
ICPCs are meant to enjoy the silhouettes of its opaque regions projected by three parallel lights
perpendicular to its faces. Figure A.2 depicts the ICPC and its three silhouettes.
Figure A.2. ICPC of Sample Input 1 and its silhouettes (dashed-dotted lines are the
edges of the parallel light perpendicular to the left face)
1
Your job is to write a program that decides whether there exists an ICPC that makes the given
silhouettes.
Input
The input consists of a single test case of the following format.
n
s1
...
sn
t1
...
tn
u1
...
un
Here, n is the size of the ICPC, an integer between 1 and 100, inclusive.
The ICPC of size n makes three silhouettes of n × n squares of dark and bright cells. Cells are
dark if they are covered by the shadows of opaque unit cubes, and are bright, otherwise. The 3n
lines, each with n digits, starting from the second line of the input denote the three silhouettes
of the ICPC, where ‘0’ represents a bright cell and ‘1’ represents a dark cell. At least one of the
digits in the 3n lines is ‘1’.
First comes the data for the silhouette on the yz-plane, where the ﬁrst line s1 gives the cells of
the silhouettes with the largest z-coordinate value. They are in the order of their y-coordinates.
The following lines, s2, . . . , sn, give the cells with the decreasing values of their z-coordinates.
Then comes the data for the silhouette on the zx-plane, where the ﬁrst line, t1, gives the cells
with the largest x-coordinate value, in the order of their z-coordinates. The following lines,
t2, . . . , tn, give the cells with the decreasing values of their x-coordinates.
Finally comes the data for the silhouette on the xy-plane, where the ﬁrst line, u1, gives the
cells with the largest y-coordinate value, in the order of their x-coordinates. The following lines,
u2, . . . , un, give the cells with the decreasing values of their y-coordinates.
The following ﬁgure depicts the three silhouettes of the ICPC given in the Sample Input 1.
2
⇓
0 1 0
0 1 0
1 1 1
(yz-plane)
⇓
1 0 0
1 1 1
1 0 1
(zx-plane)
⇓
0 1 1
1 1 1
0 1 0
(xy-plane)
Figure A.3. 0-1 representations of silhouettes (Sample Input 1)
Output
Print “Yes” if it is possible to make an ICPC with the given silhouettes. Print “No”, otherwise.
Sample Input 1
3
010
010
111
100
111
101
011
111
010
Sample Input 2
2
00
01
00
10
10
00
Sample Output 1
Yes
Sample Output 2
Yes
3
Sample Input 3
Sample Output 3
No
2
00
00
00
10
10
00
Sample Input 4
Sample Output 4
2
01
00
00
10
10
00
No
4
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2021–03–17
Problem B
Secrets of Legendary Treasure
Time Limit: 1 seconds
Finally, you have discovered the document with two integer sequences, the ﬁnal keys to unlocking
the secret of the legendary treasure! The ink on the document, however, has faded so much that
some of the numbers in the sequences are too faint to read. Fortunately, you have heard of a
legend on the characteristics of the key sequences that (1) the numbers in the two sequences are
all diﬀerent and are between 1 and the sum of the lengths of the two sequences, and (2) both
sequences are arranged in ascending order.
Please restore the original sequences from the readable numbers and the legend.
Input
The input consists of a single test case of the following format.
n m
a1 . . . an
b1 . . . bm
The ﬁrst line consists of two integers n (1 ≤ n ≤ 100) and m (1 ≤ m ≤ 100). They are the
lengths of the two sequences A and B, respectively. The second line describes the sequence
A. Each ai is either 0, meaning that the i-th element of A is unreadable, or a positive integer
1 ≤ ai ≤ n + m meaning that the element reads ai. The third line describes the sequence B in
the same fashion.
Output
Print a pair of restored sequences A and B in two lines. The sequences should be consistent
with the input and the legendary characteristics of the sequences.
The elements of the sequence A should be printed in the ﬁrst line, separated by a space character.
Then the elements of the sequence B should be printed in the second line, in the same manner.
If there are multiple possibilities, print any one of such pairs. At least one sequence pair
consistent with the input and conforming to the legend is guaranteed to exist.
Sample Input 1
Sample Output 1
3 3
0 0 0
4 0 0
1 2 3
4 5 6
5
Sample Input 2
6 7
0 5 0 0 0 13
0 0 3 0 8 0 12
Sample Output 2
4 5 7 10 11 13
1 2 3 6 8 9 12
Note that there are other acceptable outputs for the second sample input, such as the one with
the positions of 6 and 7 exchanged.
6
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2021–03–17
Problem C
Short Coding
Time Limit: 10 seconds
You participate in a project to explore an asteroid called Yokohama 2020. A maze-like space in
its underground was found by a survey a couple of years ago. The project is to investigate the
maze more in detail using an exploration robot.
The shape of the maze was fully grasped by a survey with ground penetrating radars. For
planning the exploration, the maze is represented as a grid of cells, where the ﬁrst cell of the
ﬁrst row is the upper left corner of the grid, and the last cell of the last row is the lower right
corner.
Each of the grid cell is either vacant, allowing robot’s moves to it from an adjacent vacant cell,
or ﬁlled with rocks, obstructing such moves. The entrance of the maze is located in a cell in the
uppermost row and the exit is in a cell in the lowermost row.
The exploration robot is controlled by a program stored in it, which consists of sequentially
numbered lines, each containing one of the ﬁve kinds of commands described below. The register
pc speciﬁes the line number of the program to be executed. Each command speciﬁes an action
of the robot and a value to be set to pc.
The robot starts at the entrance of the maze facing downwards, and the value of pc is set to 1.
The program commands on the lines speciﬁed by pc are executed repetitively, one by one, until
the robot reaches the exit of the maze.
When the value of pc exceeds the number of lines of the program by its increment, it is reset to
1. The robot stops on reaching the exit cell, which is the goal of the project.
As the capacity of the program store for the robot is quite limited, the number of lines of the
program should be minimal. Your job is to develop a program with the fewest possible number
of lines among those which eventually lead the robot to the exit.
Input
The input consists of a single test case of the following format.
n m
s1
...
sn
The ﬁrst line contains two integers n (2 ≤ n ≤ 10) and m (2 ≤ m ≤ 10). The maze is represented
as a grid with n rows and m columns. The next n lines describe the grid. Each of the lines
7
command
GOTO l
IF-OPEN l
description
Set l to pc. The command parameter l is a positive integer less
than or equal to the number of lines of the program.
If there is a vacant adjacent cell in its current direction, set l to
pc; otherwise, that is, facing a ﬁlled cell or a border of the grid,
increment pc by one. The command parameter l is a positive integer
less than or equal to the number of lines of the program.
FORWARD
If there is a vacant adjacent cell in its current direction, move there;
otherwise, stay in the current cell. In either case, increment pc by
one.
LEFT
RIGHT
Turn 90 degrees to the left without changing the position, and in-
crement pc by one.
Turn 90 degrees to the right without changing the position, and
increment pc by one.
contains a string of length m corresponding to one grid row. The i-th character of the j-th
string, either ‘.’, ‘#’, ‘S’ or ‘G’, describes the i-th cell of the j-th row. ‘.’ means that the cell is
vacant and the robot in one of the four adjacent cells can move to it. ‘#’ means that the cell is
ﬁlled obstructing the robot’s moves to it. ‘S’ means that the cell is the entrance, and ‘G’ means
that the cell is the exit. These cells are vacant, of course.
It is known that a program exists that leads the robot to the exit.
Output
The ﬁrst line of the output should have the number of lines of the program. The commands in
the program lines should follow, one per each line, in the order of their line numbers. When
the command has a parameter, output only one space between the command name and the
parameter.
If more than one appropriate program has the fewest lines, whichever is acceptable.
Sample Input 1
Sample Output 1
2 2
.S
G#
2
FORWARD
LEFT
8
Sample Input 2
Sample Output 2
5 2
S.
..
..
..
.G
3
IF-OPEN 3
LEFT
FORWARD
Sample Input 3
Sample Output 3
2 6
..S...
..#.G#
4
RIGHT
RIGHT
FORWARD
GOTO 2
Sample Input 4
Sample Output 4
10 10
.##S...##.
..#...#...
..#...#...
.###...##.
..........
..........
.##....##.
.#.#..#...
.##...#...
.#.....G#.
5
LEFT
FORWARD
RIGHT
FORWARD
IF-OPEN 4
9
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2021–03–17
Problem D
Colorful Rectangle
Time Limit: 10 seconds
You are given a set of points on a plane. Each point is colored either red, blue, or green.
A rectangle is called colorful if it contains one or more points of every color inside or on its
edges. Your task is to ﬁnd an axis-parallel colorful rectangle with the shortest perimeter. An
axis-parallel line segment is considered as a degenerated rectangle and its perimeter is twice the
length of the line segment.
Input
The input consists of a single test case of the following format.
n
x1 y1 c1
...
xn yn cn
The ﬁrst line contains an integer n (3 ≤ n ≤ 105) representing the number of points on the
plane. Each of the following n lines contains three integers xi, yi, and ci satisfying 0 ≤ xi ≤ 108,
0 ≤ yi ≤ 108, and 0 ≤ ci ≤ 2. Each line represents that there is a point of color ci (0: red, 1:
blue, 2: green) at coordinates (xi, yi). It is guaranteed that there is at least one point of every
color and no two points have the same coordinates.
Output
Output a single integer in a line which is the shortest perimeter of an axis-parallel colorful
rectangle.
Sample Input 1
Sample Output 1
4
0 2 0
1 0 0
1 3 1
2 4 2
8
10
Sample Input 2
Sample Output 2
4
0 0 0
0 1 1
0 2 2
1 2 0
4
11
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2021–03–17
Problem E
Jewelry Size
Time Limit: 3 seconds
Figure E.1. Jewelry
She came up with a new jewelry design. The design uses two parts: a hollow circlet and a
convex polygonal component. The design can be customized by specifying the edge lengths of
the polygon, which should be multiples of a unit length, so that customers can embed memorial
numbers in the jewelry. Note that there can be many diﬀerent polygons with edges of the
speciﬁed lengths. Among them, one with a circumscribed circle, that is, a circle that passes
through all of its vertices, is chosen so that the polygonal component can be ﬁrmly anchored to
the circlet
(a)
(b)
(c)
Figure E.2. (a) A pentagon with a circumscribed circle; (b) A pentagon with no cir-
cumscribed circle; (c) Another pentagon with no circumscribed circle
12
For example, Figure E.2(a) has a pentagon with its edge lengths of 3, 1, 6, 1, and 7 units, meaning
March 16th and 17th. The radius of the circle is approximately 3.544 units. Figures E.2(b) and
E.2(c) show pentagons with the same edge lengths but neither of them has a circumscribed
circle.
To commercialize the jewelry, she needs to be able to compute the radius of the circumscribed
circle from speciﬁed edge lengths. Can you help her by writing a program for this task?
Input
The input consists of a single test case of the following format.
n
x1 . . . xn
n is an integer that indicates the number of edges (3 ≤ n ≤ 1000). xk (k = 1, . . . , n) is an
integer that indicates the length of the k-th edge (1 ≤ xk ≤ 6000).
You may assume the existence of one or more polygons with the speciﬁed edge lengths. You can
prove that one of such polygons has a circumscribed circle.
Output
Output the minimum radius of a circumscribed circle of a polygon with the speciﬁed edge
lengths. Absolute/relative error of the output should be within 10−7.
Sample Input 1
Sample Output 1
5
3 1 6 1 7
3.54440435
Sample Input 2
Sample Output 2
3
500 300 400
Sample Input 3
6
2000 3000 4000 2000 3000 4000
250.0
Sample Output 3
3037.33679126
Sample Input 4
10
602 67 67 67 67 67 67 67 67 67
Sample Output 4
3003.13981697
13
Sample Input 5
3
6000 6000 1
Sample Output 5
3000.00001042
14
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2021–03–17
Problem F
Solar Car
Time Limit: 10 seconds
Alice and Bob are playing a game of baggage delivery using a toy solar car. A number of poles
are placed here and there in the game ﬁeld.
At the start of a game, the solar car is placed right next to a pole, and the same or another pole
is marked as the destination. Bob chooses one of the poles and places the baggage there. Then,
Alice plans a route of the car to pick up the baggage and deliver it to the marked destination.
Alice chooses the shortest possible route and Bob should choose a pole to maximize the route
length.
The solar car can drive arbitrary routes but, as it has no battery cells, it would stop as soon as
it gets into shadows. In this game, a point light source is located on the surface of the ﬁeld, and
thus the poles cast inﬁnitely long shadows in the directions opposite to the light source location.
The drive route should avoid any of these shadows.
When the initial positions of the solar car and the destination are given, assuming that both
players make the best choices, the length of the drive route is uniquely determined.
Let us think of all the possible game conﬁgurations with given two sets of poles, one for the start
positions of the solar car and the other for the destinations. When both the initial car position
and the destination are to be chosen uniformly at random from the corresponding sets, what is
the expected route length?
Your task is to compute the expected value of the route length, given the set of the initial
positions of the car and that of the destinations.
Input
The input consists of a single test case of the following format.
n
x1 y1
...
xn yn
p
a1 b1 c1 d1
...
ap bp cp dp
15
Here, n is the number of poles (3 ≤ n ≤ 2000). The poles are numbered 1 through n and the
i-th pole is placed at integer coordinates (xi, yi) (−1000 ≤ xi ≤ 1000, −1000 ≤ yi ≤ 1000). The
point light is at (0, 0). Poles are not placed at (0, 0) nor in a shadow of another pole, and no
two poles are placed at the same coordinates.
p is the number of pairs of sets (1 ≤ p ≤ 105). The i-th pair of sets is speciﬁed by four integers
(ai, bi, ci, di) (1 ≤ ai ≤ bi ≤ n, 1 ≤ ci ≤ di ≤ n). Speciﬁcally, the solar car is initially placed at
the j-th pole, with j chosen uniformly at random from {ai, . . . , bi}, and the destination pole is
also chosen uniformly at random from {ci, . . . , di}.
Output
Output the answer for each pair of sets. Absolute or relative errors less than 10−7 are permissible.
Sample Input 1
Sample Output 1
24.000000000000
20.440306508911
20.000000000000
19.000000000000
15.440306508911
21.606571644990
5
7 0
3 3
0 7
-3 3
-7 0
6
1 1 3 3
3 3 4 4
1 1 5 5
5 5 2 2
2 2 4 4
1 5 1 5
For the ﬁrst set pair of this test case, the solar car is placed at (7, 0) and the ﬂag is placed at
(0, 7). Then, Bob places the baggage at (−7, 0). The length of the shortest route from (−7, 0)
to (0, 7) is 10, because the straight path from (−7, 0) to (0, 7) crosses the shadow of pole 4. The
length of the shortest route from (7, 0) to (−7, 0) is 14, so the total length is 24.
16
(1)
(2)
(3)
(4)
(5)
Figure F.1. Shortest routes for the ﬁrst ﬁve set pairs of Sample Input 1. Black dots
are the positions of the poles and gray lines are their shadows. The yel-
lowish brown dots are the positions of the point lights. For each ﬁgure,
the red lines indicate the shortest route from the initial car position to the
destination.
17
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2021–03–17
Problem G
To be Connected, or not to be, that is the Question
Time Limit: 2 seconds
An undirected graph is given, each of its nodes associated with a positive integer value. Given
a threshold, nodes of the graph are divided into two groups: one consisting of the nodes with
values less than or equal to the threshold, and the other consisting of the rest of the nodes.
Now, consider a subgraph of the original graph obtained by removing all the edges connecting
two nodes belonging to diﬀerent groups. When both of the node groups are non-empty, the
resultant subgraph is disconnected, whether or not the given graph is connected.
Then a number of new edges are added to the subgraph to make it connected, but these edges
must connect nodes in diﬀerent groups, and each node can be incident with at most one new
edge. The threshold is called feasible if neither of the groups is empty and the subgraph can be
made connected by adding some new edges.
Your task is to ﬁnd the minimum feasible threshold.
Input
The input consists of a single test case of the following format.
n m
l1 . . . ln
x1 y1
...
xm ym
The ﬁrst line contains two integers n (2 ≤ n ≤ 105) and m (0 ≤ m ≤ min(105, n(n−1)
)), the
numbers of the nodes and the edges, respectively, of the graph. Nodes are numbered 1 through
n. The second line contains n integers li (1 ≤ li ≤ 109), meaning that the value associated with
the node i is li. Each of the following m lines contains two integers xj and yj (1 ≤ xj < yj ≤ n),
meaning that an edge connects the nodes xj and yj. At most one edge exists between any two
nodes.
2
Output
Output the minimum feasible threshold value. Output -1 if no threshold values are feasible.
18
Sample Input 1
Sample Output 1
4 2
10 20 30 40
1 2
3 4
20
Sample Input 2
Sample Output 2
2 1
3 5
1 2
3
Sample Input 3
Sample Output 3
3 0
9 2 8
-1
Sample Input 4
Sample Output 4
-1
4 6
5 5 5 5
1 2
1 3
1 4
2 3
2 4
3 4
Sample Input 5
Sample Output 5
7 6
3 1 4 1 5 9 2
2 3
3 5
5 6
1 4
1 7
4 7
2
19
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2021–03–17
Problem H
LCM of GCDs
Time Limit: 10 seconds
You are given a sequence of positive integers, followed by a number of instructions specifying
updates to be made and queries to be answered on the sequence. Updates and queries are given
in an arbitrary order.
Each of the updates replaces a single item in the sequence with a given value. Updates are
accumulated: all the following instructions are on the sequence after the speciﬁed replacement.
Each of the queries speciﬁes a subsequence of the (possibly updated) sequence and the number
of items to exclude from that subsequence. One or more sets of integers will result depending
on which of the items are excluded. Each of such sets has the greatest common divisor (GCD)
of its members. The answer to the query is the least common multiple (LCM) of the GCDs of
all these sets.
Figure H.1. Answering the last query “Q 2 5 2” of the Sample Input 1
Input
The input consists of a single test case of the following format.
n m
a1 . . . an
c1
...
cm
The ﬁrst line has two integers, n and m. n (1 ≤ n ≤ 105) is the length of the integer sequence,
and m (1 ≤ m ≤ 105) is the number of instructions. The original integer sequence a1, . . . , an
20
is given in the second line. 1 ≤ ai ≤ 106 holds for i = 1, . . . , n. Each of the following m lines
has either an update instruction starting with a letter U, or a query instruction starting with a
letter Q.
An update instruction has the following format.
U j x
The instruction tells to replace the j-th item of the sequence with an integer x. 1 ≤ j ≤ n and
1 ≤ x ≤ 106 hold. Updates are accumulated: all the instructions below are on the sequence
after the updates.
A query instruction has the following format.
Q l r k
Here, l and r specify the start and the end positions of a subsequence, and k is the number of
items to exclude from that subsequence, bl, . . . , br, where b1, . . . , bn is the sequence after applying
all the updates that come before the query. 1 ≤ l, 0 ≤ k ≤ 2, and l + k ≤ r ≤ n hold.
Output
No output is required for update instructions. For each of the query instructions, output a line
with the LCM of the GCDs of the sets of the items in all the subsequences made by excluding
k items from the sequence bl, . . . , br.
Sample Input 1
Sample Output 1
5 10
12 10 16 28 15
Q 1 3 1
Q 3 4 0
Q 2 2 0
Q 2 5 2
U 3 21
Q 1 3 1
Q 2 4 1
Q 3 5 1
Q 4 4 0
Q 2 5 2
4
4
10
20
6
14
21
28
210
For the ﬁrst query of this test case, “Q 1 3 1”, the subsequence is 12 10 16. Eliminating a single
item results in three item sets, {12, 10} , {12, 16} , and {10, 16} . Their GCDs are 2, 4, and 2,
respectively, and thus the output should be their LCM, 4.
Note that, the update given as the ﬁfth instruction, “U 3 21”, changes the answer to the same
query, “Q 1 3 1”, given as the sixth instruction. The update makes the subsequence to 12 10 21.
Thus the item sets after eliminating a single item are {12, 10} , {12, 21} , and {10, 21} . Their
GCDs are 2, 3, and 1, respectively, and thus the output for this query should be their LCM, 6.
21
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2021–03–17
Problem I
High-Tech Detective
Time Limit: 2 seconds
The problem set document for the Yokohama Chinatown Gluttony Contest was kept in a safe
at the headquarters of the Kanagawa Gourmendies Foundation. It was considered to be quite
secure, but, in the morning of the very day of the contest, the executive director of the foundation
found that the document was missing!
The director checked that the document was in the safe when she left the headquarters in the
evening of the day before. To open the door of the headquarters oﬃce, a valid ID card has to
be touched on the reader inside or outside of the door. As the door and its lock are not broken,
the thief should have used a valid ID card.
Normally, all the entries and exits through the door are recorded with the ID. The system,
however, has been compromised somehow, and some of the recorded ID’s are lost.
It is sure that nobody was in the oﬃce when the director left, but, many persons visited the
oﬃce since then to prepare the contest materials. It is sure that the same ID card was used only
once for entry and then once for exit.
The director is planning inquiries to grasp all the visits during the night. You are asked to write
a program that calculates the number of possible combinations of ID’s to ﬁll the lost parts of
the records.
Input
The input consists of a single test case of the following format.
n
c1 x1
...
c2n x2n
The ﬁrst line contains an integer n (1 ≤ n ≤ 5000), representing the number of visitors during
the night. Each visitor has a unique ID numbered from 1 to n. The following 2n lines provide
(incomplete) entry and exit records in chronological order. The i-th line (1 ≤ i ≤ 2n) contains
a character ci and an integer xi (0 ≤ xi ≤ n). Here, ci denotes the type of the event, where ci =
I and O indicate some visitor entered and exited the oﬃce, respectively. xi denotes the visitor
ID, where xi ≥ 1 indicates the ID of the visitor is xi, and xi = 0 indicates the ID is lost. At
least one of them is 0. It is guaranteed that there is at least one consistent way to ﬁll the lost
ID(s) in the records.
22
Output
Output a single integer in a line which is the number of the consistent ways to ﬁll the lost ID(s)
modulo 109 + 7.
Sample Input 1
Sample Output 1
3
4
I 1
I 0
O 0
I 0
O 2
I 4
O 0
O 4
Sample Input 2
Sample Output 2
3
I 0
I 0
I 0
O 0
O 0
O 0
36
23
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2021–03–17
Problem J
Formica Sokobanica
Time Limit: 3 seconds
A new species of ant, named Formica sokobanica, was discovered recently. It attracted entomol-
ogists’ attention due to its unique habit. These ants do not form colonies. Rather, individuals
make up their private nests and keep their food, nuts, in the nests. A nest comprises a lot
of small rooms connected with tunnels. They build the rooms only a little bigger than a nut
leaving just enough space for air ﬂow; they cannot enter a room with a nut in it. To save the
labor, tunnels are so narrow that it exactly ﬁts the size of a nut, and thus nuts should not be
left in the tunnels to allow air ﬂow through.
To enter a room with a nut in it, the nut has to be pushed away to any of the vacant rooms
adjacent to that room through the tunnel connecting them. When no adjacent rooms are vacant
except the room which the ant came from, the nut cannot be pushed away, and thus the ant
cannot enter the room.
Dr. Myrmink, one of the entomologists enthused about the ants, has drawn a diagram of a
typical nest. The diagram also shows which rooms store nuts in them, and which room the ant
is initially in. Your job is to write a program that counts up how many rooms the ant can reach
and enter. Pushing a nut into one of the vacant adjacent rooms may make some of the rooms
unreachable, while choosing another room to push into may keep the rooms reachable. There
can be many combinations of such choices. In such cases, all the rooms should be counted that
are possibly reached by one or more choice combinations.
You may assume that there is no nut in the room the ant is initially in, and that there is no
cyclic path in the nest.
Input
The input consists of a single test case of the following format, representing the diagram of a
nest.
n m
x1 y1
...
xn−1 yn−1
a1
...
am
Here, n and m are the numbers of rooms and nuts. They satisfy 1 ≤ n ≤ 2 × 105 and 0 ≤ m < n.
Rooms are numbered from 1 to n. The ant is initially in the room 1.
24
Each of the following n − 1 lines has two integers xi and yi (1 ≤ i ≤ n − 1) indicating that a
tunnel connects rooms numbered xi and yi. 1 ≤ xi ≤ n, 1 ≤ yi ≤ n, and xi (cid:54)= yi hold. No two
tunnels connect the same pair of rooms.
Each of the remaining m lines has an integer ak (1 ≤ k ≤ m, 2 ≤ ak ≤ n) which indicates that
the room numbered ak has a nut in it. The numbers ak’s are all distinct.
Output
The output should be a single line containing a single integer, the number of rooms that the ant
can reach and enter.
Sample Input 1
Sample Output 1
2
7 2
1 2
2 3
3 4
4 5
5 6
5 7
2
4
Sample Input 2
Sample Output 2
8 2
1 2
2 3
3 4
2 5
5 6
6 7
2 8
2
6
7
25
Sample Input 3
Sample Output 3
2
7 3
1 2
2 3
3 4
3 5
4 6
5 7
2
4
5
Sample Input 4
Sample Output 4
11 3
1 2
2 3
3 4
2 5
5 6
6 7
7 8
6 9
9 10
6 11
2
3
7
9
26
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2021–03–17
Problem K
Suﬃxes may Contain Preﬁxes
Time Limit: 2 seconds
You are playing a game on character strings. At the start of a game, a string of lowercase letters,
called the target string, is given. Each of the players submits one string of lowercase letters,
called a bullet string, of the speciﬁed length. The winner is the one whose bullet string marks
the highest score.
The score of a bullet string is the sum of the points of all of its suﬃxes. When the bullet
string is “b1b2 . . . bn”, the point of its suﬃx sk starting with the k-th character (1 ≤ k ≤ n),
“bkbk+1 . . . bn”, is the length of its longest common preﬁx with the target string. That is, with
the target string “t1t2 . . . tm”, the point of sk is p when tj = bk+j−1 for 1 ≤ j ≤ p and either
p = m, k + p − 1 = n, or tp+1 (cid:54)= bk+p holds.
You have to win the game today by any means, as Alyssa promises to have a date with the
winner! The game is starting soon. Write a program in a hurry that ﬁnds the highest achievable
score for the given target string and the bullet length.
Input
The input consists of a single test case with two lines. The ﬁrst line contains the non-empty
target string of at most 2000 lowercase letters. The second line contains the length of the bullet
string, a positive integer not exceeding 2000.
Output
Output the highest achievable score for the given target string and the given bullet length.
Sample Input 1
Sample Output 1
ababc
6
10
Sample Input 2
Sample Output 2
aabaacaabaa
102
251
27
For the ﬁrst sample, “ababab” is the best bullet string. Three among its six suﬃxes, “ababab”,
“abab”, and “ab” obtain 4, 4, and 2 points, respectively, achieving the score 10. A bullet string
“ababca” may look promising, but its suﬃxes “ababca”, “abca”, and “a” get 5, 2, and 1,
summing up only to 8.
28
