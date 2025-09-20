ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2019–11–17
Problem A
Fast Forwarding
Time Limit: 2 seconds
Mr. Anderson frequently rents video tapes of his favorite classic ﬁlms. Watching the ﬁlms so
many times, he has learned the precise start times of his favorite scenes in all such ﬁlms. He
now wants to ﬁnd how to wind the tape to watch his favorite scene as quickly as possible on his
video player.
When the [play] button is pressed, the ﬁlm starts at the normal playback speed. The video
player has two buttons to control the playback speed: The [3x] button triples the speed, while
the [1/3x] button reduces the speed to one third. These speed control buttons, however, do not
take eﬀect on the instance they are pressed. Exactly one second after playback starts and every
second thereafter, the states of these speed control buttons are checked. If the [3x] button is
pressed on the timing of the check, the playback speed becomes three times the current speed. If
the [1/3x] button is pressed, the playback speed becomes one third of the current speed, unless
it is already the normal speed.
For instance, assume that his favorite scene starts at 19 seconds from the start of the ﬁlm.
When the [3x] button is on at one second and at two seconds after the playback starts, and
the [1/3x] button is on at three seconds and at ﬁve seconds after the start, the desired scene
can be watched in the normal speed ﬁve seconds after starting the playback, as depicted in the
following chart.
Your task is to compute the shortest possible time period after the playback starts until the
desired scene starts. The playback of the scene, of course, should be in the normal speed.
Input
The input consists of a single test case of the following format.
t
The given single integer t (0 ≤ t < 250) is the start time of the target scene.
1
Output
Print an integer that is the minimum possible time in seconds before he can start watching the
target scene in the normal speed.
Sample Input 1
19
Sample Input 2
13
Sample Input 3
123456789098765
Sample Input 4
51
Sample Input 5
0
Sample Input 6
3
Sample Input 7
4
Sample Output 1
5
Sample Output 2
5
Sample Output 3
85
Sample Output 4
11
Sample Output 5
0
Sample Output 6
3
Sample Output 7
2
2
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2019–11–17
Problem B
Estimating the Flood Risk
Time Limit: 2 seconds
Mr. Boat is the owner of a vast extent of land. As many typhoons have struck Japan this year,
he became concerned of ﬂood risk of his estate and he wants to know the average altitude of his
land. The land is too vast to measure the altitude at many spots. As no steep slopes are in the
estate, he thought that it would be enough to measure the altitudes at only a limited number
of sites and then approximate the altitudes of the rest based on them.
Multiple approximations might be possible based on the same measurement results, in which
case he wants to know the worst case, that is, one giving the lowest average altitude.
Mr. Boat’s estate, which has a rectangular shape, is divided into grid-aligned rectangular areas
of the same size. Altitude measurements have been carried out in some of these areas, and
the measurement results are now at hand. The altitudes of the remaining areas are to be
approximated on the assumption that altitudes of two adjoining areas sharing an edge diﬀer at
most 1.
In the ﬁrst sample given below, the land is divided into 5 × 4 areas. The altitudes of the areas at
(1, 1) and (5, 4) are measured 10 and 3, respectively. In this case, the altitudes of all the areas
are uniquely determined on the assumption that altitudes of adjoining areas diﬀer at most 1.
In the second sample, there are multiple possibilities, among which one that gives the lowest
average altitude should be considered.
In the third sample, no altitude assignments satisfy the assumption on altitude diﬀerences.
10
2
0
0
8
3
3
Sample 1
Sample 2
Sample 3
Your job is to write a program that approximates the average altitude of his estate. To be
precise, the program should compute the total of approximated and measured altitudes of all
the mesh-divided areas. If two or more diﬀerent approximations are possible, the program should
compute the total with the severest approximation, that is, one giving the lowest total of the
altitudes.
3
Input
The input consists of a single test case of the following format.
w d n
x1 y1 z1
...
xn yn zn
Here, w, d, and n are integers between 1 and 50, inclusive. w and d are the numbers of areas in
the two sides of the land. n is the number of areas where altitudes are measured. The i-th line
of the following n lines contains three integers, xi, yi, and zi satisfying 1 ≤ xi ≤ w, 1 ≤ yi ≤ d,
and −100 ≤ zi ≤ 100. They mean that the altitude of the area at (xi, yi) was measured to be
zi. At most one measurement result is given for the same area, i.e., for i (cid:54)= j, (xi, yi) (cid:54)= (xj, yj).
Output
If all the unmeasured areas can be assigned their altitudes without any conﬂicts with the mea-
sured altitudes assuming that two adjoining areas have the altitude diﬀerence of at most 1,
output an integer that is the total of the measured or approximated altitudes of all the areas. If
more than one such altitude assignment is possible, output the minimum altitude total among
the possible assignments.
If no altitude assignments satisfy the altitude diﬀerence assumption, output No.
Sample Input 1
5 4 2
1 1 10
5 4 3
Sample Input 2
5 4 3
2 2 0
4 3 0
5 1 2
Sample Output 1
130
Sample Output 2
-14
Sample Input 3
Sample Output 3
3 3 2
1 1 8
3 3 3
Sample Input 4
2 2 1
1 1 -100
No
Sample Output 4
-404
4
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2019–11–17
Problem C
Wall Painting
Time Limit: 6 seconds
Here stands a wall made of a number of vertical panels. The panels are not painted yet.
You have a number of robots each of which can paint panels in a single color, either red, green, or
blue. Each of the robots, when activated, paints panels between a certain position and another
certain position in a certain color. The panels painted and the color to paint them are ﬁxed for
each of the robots, but which of them are to be activated and the order of their activation can
be arbitrarily decided.
You’d like to have the wall painted to have a high aesthetic value. Here, the aesthetic value
of the wall is deﬁned simply as the sum of aesthetic values of the panels of the wall, and the
aesthetic value of a panel is deﬁned to be:
• 0, if the panel is left unpainted.
• The bonus value speciﬁed, if it is painted only in a single color, no matter how many times
it is painted.
• The penalty value speciﬁed, if it is once painted in a color and then overpainted in one or
more diﬀerent colors.
Input
The input consists of a single test case of the following format.
n m x y
c1 l1 r1
...
cm lm rm
Here, n is the number of the panels (1 ≤ n ≤ 109) and m is the number of robots (1 ≤ m ≤
2 × 105). x and y are integers between 1 and 105, inclusive. x is the bonus value and −y is the
penalty value. The panels of the wall are consecutively numbered 1 through n. The i-th robot,
when activated, paints all the panels of numbers li through ri (1 ≤ li ≤ ri ≤ n) in color with
color number ci (ci ∈ {1, 2, 3}). Color numbers 1, 2, and 3 correspond to red, green, and blue,
respectively.
Output
Output a single integer in a line which is the maximum achievable aesthetic value of the wall.
5
Sample Input 1
Sample Output 1
8 5 10 5
1 1 7
3 1 2
1 5 6
3 1 4
3 6 8
Sample Input 2
26 3 9 7
1 11 13
3 1 11
3 18 26
Sample Input 3
21 10 10 5
1 10 21
3 4 16
1 1 7
3 11 21
3 1 16
3 3 3
2 1 17
3 5 18
1 7 11
2 3 14
Sample Input 4
21 15 8 7
2 12 21
2 1 2
3 6 13
2 13 17
1 11 19
3 3 5
1 12 13
3 2 2
1 12 15
1 5 17
1 2 3
1 1 9
1 8 12
3 8 9
3 2 9
70
Sample Output 2
182
Sample Output 3
210
Sample Output 4
153
6
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2019–11–17
Problem D
Twin Trees Bros.
Time Limit: 3 seconds
To meet the demand of ICPC (International Cacao Plantation Consortium), you have to check
whether two given trees are twins or not.
Example of two trees in the three-dimensional space.
The term tree in the graph theory means a connected graph where the number of edges is one
less than the number of nodes. ICPC, in addition, gives three-dimensional grid points as the
locations of the tree nodes. Their deﬁnition of two trees being twins is that, there exists a
geometric transformation function which gives a one-to-one mapping of all the nodes of one tree
to the nodes of the other such that for each edge of one tree, there exists an edge in the other tree
connecting the corresponding nodes. The geometric transformation should be a combination of
the following transformations:
• translations, in which coordinate values are added with some constants,
• uniform scaling with positive scale factors, in which all three coordinate values are multi-
plied by the same positive constant, and
• rotations of any amounts around either x−, y−, and z−axes.
Note that two trees can be twins in more than one way, that is, with diﬀerent correspondences
of nodes.
Write a program that decides whether two trees are twins or not and outputs the number of
diﬀerent node correspondences.
Hereinafter, transformations will be described in the right-handed xyz-coordinate system.
Trees in the sample inputs 1 through 4 are shown in the following ﬁgures. The numbers in the
ﬁgures are the node numbers deﬁned below.
7
Sample Input 1
Sample Input 2
Sample Input 3
Sample Input 4
For the sample input 1, each node of the red tree is mapped to the corresponding node of the blue
tree by the transformation that translates (−3, 0, 0), rotates −π/2 around the z-axis, rotates
π/4 around the x-axis, and ﬁnally scales by
2. By this mapping, nodes #1, #2, and #3 of
the red tree at (0, 0, 0), (1, 0, 0), and (3, 0, 0) correspond to nodes #6, #5, and #4 of the blue
tree at (0, 3, 3), (0, 2, 2), and (0, 0, 0), respectively. This is the only possible correspondence of
the twin trees.
√
For the sample input 2, red nodes #1, #2, #3, and #4 can be mapped to blue nodes #6, #5,
#7, and #8. Another node correspondence exists that maps nodes #1, #2, #3, and #4 to #6,
#5, #8, and #7.
For the sample input 3, the two trees are not twins. There exist transformations that map nodes
of one tree to distinct nodes of the other, but the edge connections do not agree.
For the sample input 4, there is no transformation that maps nodes of one tree to those of the
other.
8
Input
The input consists of a single test case of the following format.
n
x1 y1 z1
...
xn yn zn
u1 v1
...
un−1 vn−1
xn+1 yn+1 zn+1
...
x2n y2n z2n
un vn
...
u2n−2 v2n−2
The input describes two trees. The ﬁrst line contains an integer n representing the number of
nodes of each tree (3 ≤ n ≤ 200). Descriptions of two trees follow.
Description of a tree consists of n lines that give the vertex positions and n − 1 lines that show
the connection relation of the vertices.
Nodes are numbered 1 through n for the ﬁrst tree, and n + 1 through 2n for the second tree.
The triplet (xi, yi, zi) gives the coordinates of the node numbered i. xi, yi, and zi are integers in
the range between −1000 and 1000, inclusive. Nodes of a single tree have distinct coordinates.
The pair of integers (uj, vj) means that an edge exists between nodes numbered uj and vj
(uj (cid:54)= vj). 1 ≤ uj ≤ n and 1 ≤ vj ≤ n hold for 1 ≤ j ≤ n − 1, and n + 1 ≤ uj ≤ 2n and
n + 1 ≤ vj ≤ 2n hold for n ≤ j ≤ 2n − 2.
Output
Output the number of diﬀerent node correspondences if two trees are twins. Output a zero,
otherwise.
9
Sample Input 1
Sample Output 1
1
3
0 0 0
1 0 0
3 0 0
1 2
2 3
0 0 0
0 2 2
0 3 3
4 5
5 6
Sample Input 2
Sample Output 2
4
1 0 0
2 0 0
2 1 0
2 -1 0
1 2
2 3
2 4
0 1 1
0 0 0
0 2 0
0 0 2
5 6
5 7
5 8
2
10
Sample Input 3
Sample Output 3
0
4
1 0 0
2 0 0
2 1 0
2 -1 0
1 2
1 3
2 4
0 1 1
0 0 0
0 2 0
0 0 2
5 6
5 7
5 8
Sample Input 4
Sample Output 4
4
1 0 0
2 0 0
2 2 0
2 -1 0
1 2
2 3
2 4
0 1 1
0 0 0
0 2 0
0 0 2
5 6
5 7
5 8
0
11
Sample Input 5
Sample Output 5
1
3
0 0 0
0 0 1
0 0 2
1 2
1 3
10 4 6
0 0 0
5 2 3
4 5
5 6
Sample Input 6
Sample Output 6
4
0 0 0
1 3 3
-1 5 5
-10 2 2
1 2
1 3
1 4
1 1 6
0 0 0
-1 -1 10
-10 -10 4
5 6
6 7
6 8
1
12
Sample Input 7
Sample Output 7
7
0 0 0
1 0 0
-1 0 0
0 1 0
0 -1 0
0 0 1
0 0 -1
1 2
1 3
1 4
1 5
1 6
1 7
0 0 0
2 0 0
-2 0 0
0 2 0
0 -2 0
0 0 2
0 0 -2
8 9
8 10
8 11
8 12
8 13
8 14
24
13
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2019–11–17
Problem E
Reordering the Documents
Time Limit: 4 seconds
Susan is good at arranging her dining table for convenience, but not her oﬃce desk.
Susan has just ﬁnished the paperwork on a set of documents, which are still piled on her desk.
They have serial numbers and were stacked in order when her boss brought them in. The
ordering, however, is not perfect now, as she has been too lazy to put the documents slid out
of the pile back to their proper positions. Hearing that she has ﬁnished, the boss wants her
to return the documents immediately in the document box he is sending her. The documents
should be stowed in the box, of course, in the order of their serial numbers.
The desk has room just enough for two more document piles where Susan plans to make two
temporary piles. All the documents in the current pile are to be moved one by one from the top
to either of the two temporary piles. As making these piles too tall in haste would make them
tumble, not too many documents should be placed on them. After moving all the documents to
the temporary piles and receiving the document box, documents in the two piles will be moved
from their tops, one by one, into the box. Documents should be in reverse order of their serial
numbers in the two piles to allow moving them to the box in order.
For example, assume that the pile has six documents #1, #3, #4, #2, #6, and #5, in this order
from the top, and that the temporary piles can have no more than three documents. Then, she
can form two temporary piles, one with documents #6, #4, and #3, from the top, and the
other with #5, #2, and #1 (Figure E.1). Both of the temporary piles are reversely ordered.
Then, comparing the serial numbers of documents on top of the two temporary piles, one with
the larger number (#6, in this case) is to be removed and stowed into the document box ﬁrst.
Repeating this, all the documents will be perfectly ordered in the document box.
Figure E.1. Making two temporary piles
Susan is wondering whether the plan is actually feasible with the documents in the current pile
and, if so, how many diﬀerent ways of stacking them to two temporary piles would do. You
14
are asked to help Susan by writing a program to compute the number of diﬀerent ways, which
should be zero if the plan is not feasible.
As each of the documents in the pile can be moved to either of the two temporary piles, for n
documents, there are 2n diﬀerent choice combinations in total, but some of them may disturb
the reverse order of the temporary piles and are thus inappropriate.
The example described above corresponds to the ﬁrst case of the sample input. In this case, the
last two documents, #5 and #6, can be swapped their destinations. Also, exchanging the roles
of two temporary piles totally will be OK. As any other move sequences would make one of the
piles higher than three and/or make them out of order, the total number of diﬀerent ways of
stacking documents to temporary piles in this example is 2 × 2 = 4.
Input
The input consists of a single test case of the following format.
n m
s1 . . . sn
Here, n is the number of documents in the pile (1 ≤ n ≤ 5000), and m is the number of
documents that can be stacked in one temporary pile without committing risks of making it
tumble down (n/2 ≤ m ≤ n). Numbers s1 through sn are the serial numbers of the documents
in the document pile, from its top to its bottom. It is guaranteed that all the numbers 1 through
n appear exactly once.
Output
Output a single integer in a line which is the number of ways to form two temporary piles suited
for the objective. When no choice will do, the number of ways is 0, of course.
If the number of possible ways is greater than or equal to 109 + 7, output the number of ways
modulo 109 + 7.
Sample Input 1
6 3
1 3 4 2 6 5
Sample Input 2
6 6
1 3 4 2 6 5
Sample Output 1
4
Sample Output 2
8
Sample Input 3
Sample Output 3
4 4
4 3 1 2
0
15
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2019–11–17
Problem F
Halting Problem
Time Limit: 3 seconds
A unique law is enforced in the Republic of Finite Loop. Under the law, programs that never
halt are regarded as viruses. Releasing such a program is a cybercrime. So, you want to make
sure that your software products always halt under their normal use.
It is widely known that there exists no algorithm that can determine whether an arbitrary given
program halts or not for a given arbitrary input. Fortunately, your products are based on a
simple computation model given below. So, you can write a program that can tell whether a
given program based on the model will eventually halt for a given input.
The computation model for the products has only one variable x and N + 1 states, numbered
1 through N + 1. The variable x can store any integer value. The state N + 1 means that the
program has terminated. For each integer i (1 ≤ i ≤ N ), the behavior of the program in the
state i is described by ﬁve integers ai, bi, ci, di and ei (ci and ei are indices of states).
On start of a program, its state is initialized to 1, and the value of x is initialized by x0, the
input to the program. When the program is in the state i (1 ≤ i ≤ N ), either of the following
takes place in one execution step:
• if x is equal to ai, the value of x changes to x + bi and the program state becomes ci;
• otherwise, the value of x changes to x + di and the program state becomes ei.
The program terminates when the program state becomes N + 1.
Your task is to write a program to determine whether a given program eventually halts or not
for a given input, and, if it halts, to compute how many steps are executed. The initialization
is not counted as a step.
Input
The input consists of a single test case of the following format.
N x0
a1 b1 c1 d1 e1
...
aN bN cN dN eN
16
The ﬁrst line contains two integers N (1 ≤ N ≤ 105) and x0 (−1013 ≤ x0 ≤ 1013). The number
of the states of the program is N + 1. x0 is the initial value of the variable x. Each of the next N
lines contains ﬁve integers ai, bi, ci, di and ei that determine the behavior of the program when
it is in the state i. ai, bi and di are integers between −1013 and 1013, inclusive. ci and ei are
integers between 1 and N + 1, inclusive.
Output
If the given program eventually halts with the given input, output a single integer in a line
which is the number of steps executed until the program terminates. Since the number may be
very large, output the number modulo 109 + 7.
Output −1 if the program will never halt.
Sample Input 1
Sample Output 1
2 0
5 1 2 1 1
10 1 3 2 2
9
Sample Input 2
Sample Output 2
3 1
0 1 4 2 3
1 0 1 1 3
3 -2 2 1 4
-1
Sample Input 3
Sample Output 3
3 3
1 -1 2 2 2
1 1 1 -1 3
1 1 4 -2 1
-1
17
Sample Input 4
Sample Output 4
13 3
15 -10 4 4 2
19 0 4 4 3
23 -20 4 4 1
6 1 2 1 5
6 17 3 -1 6
3 2 9 4 7
7 0 9 4 8
11 -5 9 4 6
6 1 7 1 10
6 5 8 -8 11
1 2 11 1 12
6 1 14 2 13
6 -4 11 1 12
26
18
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2019–11–17
Problem G
Ambiguous Encoding
Time Limit: 2 seconds
A friend of yours is designing an encoding scheme of a set of characters into a set of variable
length bit sequences. You are asked to check whether the encoding is ambiguous or not. In
an encoding scheme, characters are given distinct bit sequences of possibly diﬀerent lengths as
their codes. A character sequence is encoded into a bit sequence which is the concatenation of
the codes of the characters in the string in the order of their appearances. An encoding scheme
is said to be ambiguous if there exist two diﬀerent character sequences encoded into exactly the
same bit sequence. Such a bit sequence is called an “ambiguous binary sequence”.
For example, encoding characters “A”, “B”, and “C” to 0, 01 and 10, respectively, is ambiguous.
This scheme encodes two diﬀerent character strings “AC” and “BA” into the same bit sequence
010.
Input
The input consists of a single test case of the following format.
n
w1
...
wn
Here, n is the size of the set of characters to encode (1 ≤ n ≤ 1000). The i-th line of the
following n lines, wi, gives the bit sequence for the i-th character as a non-empty sequence of at
most 16 binary digits, 0 or 1. Note that diﬀerent characters are given diﬀerent codes, that is,
wi (cid:54)= wj for i (cid:54)= j.
Output
If the given encoding is ambiguous, print in a line the number of bits in the shortest ambiguous
binary sequence. Output zero, otherwise.
Sample Input 1
Sample Output 1
3
0
01
10
3
19
Sample Input 2
Sample Output 2
3
00
01
1
0
Sample Input 3
Sample Output 3
3
00
10
1
0
Sample Input 4
Sample Output 4
13
10
1001
1011
01000
00011
01011
1010
00100
10011
11110
0110
Sample Input 5
Sample Output 5
3
1101
1
10
4
20
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2019–11–17
Problem H
Parentheses Editor
Time Limit: 2 seconds
You are working with a strange text editor for texts consisting only of open and close parentheses.
The editor accepts the following three keys as editing commands to modify the text kept in it.
• ‘(’ appends an open parenthesis (‘(’) to the end of the text.
• ‘)’ appends a close parenthesis (‘)’) to the end of the text.
• ‘-’ removes the last character of the text.
A balanced string is one of the following.
• “()”
• “(X)” where X is a balanced string
• “XY ” where both X and Y are balanced strings
Initially, the editor keeps an empty text. You are interested in the number of balanced substrings
in the text kept in the editor after each of your key command inputs. Note that, for the same
balanced substring occurring twice or more, their occurrences should be counted separately.
Also note that, when some balanced substrings are inside a balanced substring, both the inner
and outer balanced substrings should be counted.
Input
The input consists of a single test case given in a line containing a number of characters, each of
which is a command key to the editor, that is, either ‘(’, ‘)’, or ‘-’. The number of characters
does not exceed 200 000. They represent a key input sequence to the editor.
It is guaranteed that no ‘-’ command comes when the text is empty.
Output
Print the numbers of balanced substrings in the text kept in the editor after each of the key
command inputs are applied, each in one line. Thus, the number of output lines should be the
same as the number of characters in the input line.
21
Sample Input 1
(()())---)
Sample Input 2
()--()()----)(()()))
Sample Output 1
0
0
1
1
3
4
3
1
1
2
Sample Output 2
0
1
0
0
0
1
1
3
1
1
0
0
0
0
0
1
1
3
4
4
22
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2019–11–17
Problem I
One-Way Conveyors
Time Limit: 2 seconds
You are working at a factory manufacturing many diﬀerent products. Products have to be
processed on a number of diﬀerent machine tools. Machine shops with these machines are
connected with conveyor lines to exchange unﬁnished products. Each unﬁnished product is
transferred from a machine shop to another through one or more of these conveyors.
As the orders of the processes required are not the same for diﬀerent types of products, the
conveyor lines are currently operated in two-way. This may induce ineﬃciency as conveyors have
to be completely emptied before switching their directions. Kaizen (eﬃciency improvements)
may be found here!
Adding more conveyors is too costly. If all the required transfers are possible with currently in-
stalled conveyors operating in ﬁxed directions, no additional costs are required. All the required
transfers, from which machine shop to which, are listed at hand. You want to know whether
all the required transfers can be enabled with all the conveyors operated in one-way, and if yes,
directions of the conveyor lines enabling it.
Input
The input consists of a single test case of the following format.
n m
x1 y1
...
xm ym
k
a1 b1
...
ak bk
The ﬁrst line contains two integers n (2 ≤ n ≤ 10 000) and m (1 ≤ m ≤ 100 000), the number
of machine shops and the number of conveyors, respectively. Machine shops are numbered 1
through n. Each of the following m lines contains two integers xi and yi (1 ≤ xi < yi ≤ n),
meaning that the i-th conveyor connects machine shops xi and yi. At most one conveyor
is installed between any two machine shops. It is guaranteed that any two machine shops are
connected through one or more conveyors. The next line contains an integer k (1 ≤ k ≤ 100 000),
which indicates the number of required transfers from a machine shop to another. Each of the
following k lines contains two integers ai and bi (1 ≤ ai ≤ n, 1 ≤ bi ≤ n, ai (cid:54)= bi), meaning that
transfer from the machine shop ai to the machine shop bi is required. Either ai (cid:54)= aj or bi (cid:54)= bj
holds for i (cid:54)= j.
23
Output
Output “No” if it is impossible to enable all the required transfers when all the conveyors are
operated in one-way. Otherwise, output “Yes” in a line ﬁrst, followed by m lines each of which
describes the directions of the conveyors. All the required transfers should be possible with
the conveyor lines operated in these directions. Each direction should be described as a pair of
the machine shop numbers separated by a space, with the start shop number on the left and
the end shop number on the right. The order of these m lines do not matter as far as all the
conveyors are speciﬁed without duplicates or omissions. If there are multiple feasible direction
assignments, whichever is ﬁne.
Sample Input 1
Sample Output 1
3 2
1 2
2 3
3
1 2
1 3
2 3
Yes
1 2
2 3
Sample Input 2
Sample Output 2
No
3 2
1 2
2 3
3
1 2
1 3
3 2
Sample Input 3
Sample Output 3
4 4
1 2
1 3
1 4
2 3
7
1 2
1 3
1 4
2 1
2 3
3 1
3 2
Yes
1 2
2 3
3 1
1 4
24
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2019–11–17
Problem J
Fun Region
Time Limit: 2 seconds
Dr. Ciel lives in a planar island with a polygonal coastline. She loves strolling on the island
along spiral paths. Here, a path is called spiral if both of the following are satisﬁed.
• The path is a simple planar polyline with no self-intersections.
• At all of its vertices, the line segment directions turn clockwise.
Four paths are depicted below. Circle markers represent the departure points, and arrow heads
represent the destinations of paths. Among the paths, only the leftmost is spiral.
Dr. Ciel ﬁnds a point fun if, for all of the vertices of the island’s coastline, there exists a spiral
path that starts from the point, ends at the vertex, and does not cross the coastline. Here, the
spiral path may touch or overlap the coastline.
In the following ﬁgure, the outer polygon represents a coastline. The point (cid:63) is fun, while the
point × is not fun. Dotted polylines starting from (cid:63) are valid spiral paths that end at coastline
vertices.
25
Figure J.1. Samples 1, 2, and 3.
We can prove that the set of all the fun points forms a (possibly empty) connected region, which
we call the fun region. Given the coastline, your task is to write a program that computes the
area size of the fun region.
Figure J.1 visualizes the three samples given below. The outer polygons correspond to the
island’s coastlines. The fun regions are shown as the gray areas.
Input
The input consists of a single test case of the following format.
n
x1 y1
...
xn yn
n is the number of vertices of the polygon that represents the coastline (3 ≤ n ≤ 2000). Each
of the following n lines has two integers xi and yi, which give the coordinates (xi, yi) of the i-th
vertex of the polygon, in counterclockwise order. xi and yi are between 0 and 10 000, inclusive.
Here, the x-axis of the coordinate system directs right and the y-axis directs up. The polygon is
simple, that is, it does not intersect nor touch itself. Note that the polygon may be non-convex.
It is guaranteed that the inner angle of each vertex is not exactly 180 degrees.
Output
Output the area of the fun region in one line. Absolute or relative errors less than 10−7 are
permissible.
Sample Input 1
4
10 0
20 10
10 30
0 10
Sample Output 1
300.00
26
Sample Input 2
10
145 269
299 271
343 193
183 139
408 181
356 324
176 327
147 404
334 434
102 424
Sample Input 3
6
144 401
297 322
114 282
372 178
197 271
368 305
Sample Output 2
12658.3130191
Sample Output 3
0.0
27
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2019–11–17
Problem K
Draw in Straight Lines
Time Limit: 3 seconds
You plan to draw a black-and-white painting on a rectangular canvas. The painting will be a
grid array of pixels, either black or white. You can paint black or white lines or dots on the
initially white canvas.
You can apply a sequence of the following two operations in any order.
• Painting pixels on a horizontal or vertical line segment, single pixel wide and two or more
pixel long, either black or white. This operation has a cost proportional to the length (the
number of pixels) of the line segment multiplied by a speciﬁed coeﬃcient in addition to a
speciﬁed constant cost.
• Painting a single pixel, either black or white. This operation has a speciﬁed constant cost.
You can overpaint already painted pixels as long as the following conditions are satisﬁed.
• The pixel has been painted at most once before. Overpainting a pixel too many times
results in too thick layers of inks, making the picture look ugly. Note that painting a pixel
with the same color is also counted as overpainting. For instance, if you have painted a
pixel with black twice, you can paint it neither black nor white anymore.
• The pixel once painted white should not be overpainted with the black ink. As the white
ink takes very long to dry, overpainting the same pixel black would make the pixel gray,
rather than black. The reverse, that is, painting white over a pixel already painted black,
has no problem.
Your task is to compute the minimum total cost to draw the speciﬁed image.
Input
The input consists of a single test case. The ﬁrst line contains ﬁve integers n, m, a, b, and c,
where n (1 ≤ n ≤ 40) and m (1 ≤ m ≤ 40) are the height and the width of the canvas in the
number of pixels, and a (0 ≤ a ≤ 40), b (0 ≤ b ≤ 40), and c (0 ≤ c ≤ 40) are constants deﬁning
painting costs as follows. Painting a line segment of length (cid:96) costs a(cid:96) + b and painting a single
pixel costs c. These three constants satisfy c ≤ a + b.
The next n lines show the black-and-white image you want to draw. Each of the lines contains
a string of length m. The j-th character of the i-th string is ‘#’ if the color of the pixel in the
i-th row and the j-th column is to be black, and it is ‘.’ if the color is to be white.
28
Output
Output the minimum cost.
Sample Input 1
Sample Output 1
3 3 1 2 3
.#.
###
.#.
10
Sample Input 2
Sample Output 2
2 7 0 1 1
###.###
###.###
3
Sample Input 3
Sample Output 3
24
Sample Output 4
256
5 5 1 4 4
..#..
..#..
##.##
..#..
..#..
Sample Input 4
7 24 1 10 10
###...###..#####....###.
.#...#...#.#....#..#...#
.#..#......#....#.#.....
.#..#......#####..#.....
.#..#......#......#.....
.#...#...#.#.......#...#
###...###..#........###.
29
