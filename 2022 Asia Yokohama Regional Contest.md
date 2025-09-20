(-)fi(f)fi(cid:4)(-)(cid:5)(cid:6)(cid:7)(cid:8)(cid:5)(A)(cid:6)(-)(cid:10)(cid:5)(A)(cid:11)(cid:4)fi(cid:10)(cid:11)(cid:11)(cid:7)(cid:12)(-)(A)(cid:6)(cid:13)
(f)(cid:8)(cid:10)(cid:12)(cid:8)(A)(cid:14)(cid:14)(-)(cid:5)(cid:12)(cid:4)fi(cid:10)(cid:5)(cid:6)(cid:7)(cid:15)(cid:6)
(cid:16)(cid:17)(cid:18)(cid:17)(cid:4)(cid:19)(cid:15)(-)(A)(cid:4)(cid:18)(A)fi(-)$\leq$(-)fi(cid:4)(cid:17)(cid:10)(cid:5)(cid:6)(cid:7)(cid:15)(cid:6)(cid:15)
(cid:19)(cid:15)(-)(A)(cid:4)(cid:21)(cid:10)(cid:22)(cid:10)(cid:23)(A)(cid:14)(A)(cid:4)(cid:24)(cid:7)(cid:12)(-)(cid:10)(cid:5)(A)(cid:11)(cid:4)(cid:17)(cid:10)(cid:5)(cid:6)(cid:7)(cid:15)(cid:6)
(cid:25)$\leq$$\leq$(-)fi(-)(A)(cid:11)(cid:4)(cid:18)(cid:8)(cid:10)(cid:26)(cid:11)(cid:7)(cid:14)(cid:4)(cid:27)(cid:7)(cid:6)
(cid:15)(-)(A)(cid:4)
!(A)fi(-)$\leq$(-)fi
(cid:28)(cid:29)(cid:28)(cid:30)
(cid:28)(cid:29)(cid:28)(cid:31)
(-)fi(f)fi"$\leq$(cid:10)#(cid:5)$(A)(cid:6)(-)(cid:10)(cid:5)
(-)fi(f)fi(cid:4)(cid:12)(cid:11)(cid:10)(cid:26)(A)(cid:11)(cid:4)(cid:15)(f)(cid:10)(cid:5)(cid:15)(cid:10)%
(f)(cid:8)(cid:10)(cid:12)(cid:8)(A)(cid:14)(cid:14)(-)(cid:5)(cid:12)(cid:4)(cid:6)(cid:10)(cid:10)(cid:11)(cid:15)
(-)fi(f)fi(cid:4)$(-)(A)(cid:14)(cid:10)(cid:5)&
(cid:14)#(cid:11)(cid:6)(-)’(cid:8)(cid:7)(cid:12)(-)(cid:10)(cid:5)(A)(cid:11)(cid:4)(cid:15)(f)(cid:10)(cid:5)(cid:15)(cid:10)(cid:8)
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2022–12–28
Problem A
Hasty Santa Claus
Time Limit: 2 seconds
Hasty Santa Claus has arrived at the town on December 1st. Realizing that it is a little bit
too early for Christmas, he plans to leave the presents before (or even after) Christmas while
families are out on vacation trips.
Santa knows which families depart and return on which days, but he can visit only a limited
number of houses a day. He is stuck with finding which houses are to be visited on which days
to distribute the presents to every family. Please help him solving the problem, not only for
Santa but also for kids anxiously awaiting for the presents!
Input
The input consists of a single test case of the following format.
n k
a1 b1
...
an bn
The first line has two positive integers, n and k, the number of houses to leave the presents and
the maximum number of houses that Santa Claus can visit a day, respectively.
The i-th line of the following n lines has two positive integers ai and bi. They indicate that he
can visit the i-th house between the ai-th and bi-th days, inclusive.
n and k satisfy 1 ≤ k ≤ n ≤ 1000. For each i, ai and bi satisfy 1 ≤ ai ≤ 25 ≤ bi ≤ 31.
Output
Print n lines of one integer describing a plan for Santa to complete his task. The integer on the
i-th line means the date on which Santa should visit the i-th house.
At least one solution is guaranteed to exist. If there are two or more solutions, any of them is
accepted.
1
Sample Input 1
Sample Output 1
5 1
23 25
23 27
24 25
25 25
25 26
23
27
24
25
26
Sample Input 2
Sample Output 2
7 2
1 31
1 31
1 31
1 31
1 31
1 31
1 31
1
1
2
2
3
3
4
Sample Input 3
Sample Output 3
6 2
24 25
24 25
24 25
25 26
25 26
25 26
24
25
24
26
25
26
The first sample is depicted in the figure below. Santa can leave the presents during the periods
shown as horizontal lines with short vertical markers at both ends. For the House 4, Santa can
visit only on a specific day. The triangles show the days on which Santa should visit each house.
Figure A.1. Sample 1
2
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2022–12–28
Problem B
Interactive Number Guessing
Time Limit: 2 seconds
This is an interactive problem.
Your task is to write a program that guesses a secret number through repetitive queries and
responses. The secret number is a non-negative integer less than 1018.
Let x be the secret number. In a query, you specify a non-negative integer a. In response to
this, the digit sum of (x + a) will be returned. Here, the digit sum of a number means the sum
of all the digits in its decimal notation. For example, the digit sum of 4096 is 4 + 0 + 9 + 6 = 19.
Interaction
You should start with sending a query to the standard output and receiving the response from
the standard input. This interaction can be repeated a number of times. When you have become
confident of your guess through these interactions, you can send your answer.
A query should be in the following format, followed by a newline.
query a
Here, a is an integer between 0 and 1018 −1, inclusive. In response to this query, the digit sum of
(x + a), where x is the secret number, is sent back to the standard input, followed by a newline.
You should send your answer to the standard output in the following format, followed by a
newline.
answer y
Here, y is the secret number you have identified, an integer between 0 and 1018 − 1, inclusive.
You can send the answer only once, so you have to become sure of your guess through repeated
interactions before sending the answer. However, you can send no more than 75 queries, and
thus you have to choose your queries cleverly. After sending the answer, your program should
terminate without any extra output.
Notes on interactive judging
When your output violates any of the conditions above (invalid format, a or y being out of the
range, too many queries, an extra output after sending your answer, and so on), your submission
will be judged as a wrong answer. As some environments require flushing the output buffers,
make sure that your outputs are actually sent. Otherwise, your outputs will never reach the
judge.
3
Read
Sample Interaction
Write
15
1
query 3
query 25
answer 75
In this example, the secret number x is 75. In response to the first query, 15 is returned because
x + a = 75 + 3 = 78 and its digit sum is 7 + 8 = 15. After the second response, you can conclude
that the only possible secret number is 75.
4
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2022–12–28
Problem C
Secure the Top Secret
Time Limit: 2 seconds
You are responsible for the security of ICPC (the Institute for Computer Program Critiques).
The institute is in a one-storied building. Its rectangular floor is partitioned into square sections
of the same size in a grid form. Two sections are said to be adjacent if they share an edge.
Some of the sections in the building are blocked. All the sides of a blocked section are walled up
and no entry is possible. All the other sections have no walls in between, and adjacent sections
normally intercommunicate. However, roll-down shutters are equipped between some of the
adjacent sections, so that closing such a shutter makes direct moves between the two sections
impossible.
The top-secret research is being conducted in one of the outermost sections of the building.
The section is called the top-secret section. The building has only one entrance at one of its
outermost sections, which should be the only entry to the building. However, you have noticed
that a window of one of the outermost sections is so fragile that it may allow trespassers to enter
the building.
You must secure the top secret from trespassers. To do so, you may have to close some of
the shutters so that breaking two or more closed shutters is required to make a route from the
section with the fragile window to the top-secret section. In addition, there should exist at least
one route from the entrance section to the top-secret section with no shutters closed on it.
You are to write a program that finds the minimum number of shutters to close to secure the
top secret.
Input
The input consists of a single test case of the following format.
n m
s1
...
sn
k
r1 c1 d1
...
rk ck dk
n and m are integers between 2 and 100, inclusive, representing that the building floor has n
rows and m columns of sections. The section in the j-th column of the i-th row is identified
5
as section (i, j). The i-th line of the following n lines has a string si of length m describing the
sections in the i-th row. Each character of si is one of ., #, S, T, and U. If the j-th character of
si is #, section (i, j) is blocked and is impassable; otherwise, the section is passable. The j-th
character of si being S means that section (i, j) is the entrance section, T means the top-secret
section, and U means the entry point of the trespassers, that is, the section with a fragile window.
Each of S, T, and U occurs exactly once in the input as an outermost section. The top-secret
section is reachable from the entrance through passable sections with no shutters closed.
k is the number of the shutters in the building. The i-th line in the following k lines describes
a shutter by two integers ri and ci, and a character di. di is either r or b. If di is r, 1 ≤ ri ≤ n
and 1 ≤ ci < m hold, and a shutter is equipped between sections (ri, ci) and (ri, ci + 1). If di
is b, 1 ≤ ri < n and 1 ≤ ci ≤ m hold, and a shutter is equipped between sections (ri, ci) and
(ri + 1, ci). The same combination of ri, ci, and di appears only once. Each shutter is equipped
only between two unblocked adjacent sections.
Output
Output a single integer in a line which is the minimum number of shutters to close to secure
the top secret. If that is not possible, output −1. If trespassing to the top-secret section is not
possible with all shutters open, output 0.
Sample Input 1
Sample Output 1
3
3 3
S..
#..
U.T
7
1 2 b
1 3 b
2 2 b
2 2 r
2 3 b
3 1 r
3 2 r
Sample Input 2
Sample Output 2
2 2
ST
.U
4
1 1 r
1 1 b
1 2 b
2 1 r
-1
6
Sample Input 3
Sample Output 3
14
7 10
U.........
..........
###.......
..........
.......###
..........
S........T
18
4 4 r
5 4 r
6 7 r
7 7 r
3 4 b
3 5 b
3 6 b
3 7 b
3 8 b
3 9 b
3 10 b
5 1 b
5 2 b
5 3 b
5 4 b
5 5 b
5 6 b
5 7 b
Sample Input 1 is depicted in the following figure. The dotted lines represent where the shutters
are equipped.
Figure C.1. Sample Input 1
7
SUTICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2022–12–28
Problem D
Move One Coin
Time Limit: 2 seconds
Some coins are placed on grid points on a two-dimensional plane. No two coins are stacked on
the same point. Let’s call this placement of coins the source pattern. Another placement of the
same number of coins, called the target pattern, is also given.
The source pattern does not match the target pattern, but by moving exactly one coin in the
source pattern to an empty grid point, the resulting new pattern matches the target pattern.
Your task is to find out such a coin move.
Here, two patterns are said to match if one pattern is obtained from the other by applying some
number of 90-degree rotations on the plane and a parallel displacement if necessary, but without
mirroring. For example, in the source pattern on the left of Figure D.1, by moving the coin
at (1, 0) to (3, 1), we obtain the pattern on the right that matches the target pattern shown in
Figure D.2.
Figure D.1. Source pattern and a move
Figure D.2. Target Pattern
Input
The input consists of a single test case of the following format.
h w
p0,0 · · · p0,w−1
...
ph−1,0 · · · ph−1,w−1
H W
P0,0 · · · P0,W −1
...
PH−1,0 · · · PH−1,W −1
8
The first line consists of two integers h and w, both between 1 and 500, inclusive. h is the
height and w is the width of the source pattern description. The next h lines each consisting
of w characters describe the source pattern. The character py,x being ‘o’ means that a coin is
placed at (x, y), while ‘x’ means no coin is there.
The following lines with integers H and W, and characters Py,x describe the target pattern in
the same way.
Output
If the answer is to move the coin at (x0, y0) to (x1, y1), print x0 and y0 in this order separated
by a space character in the first line, and print x1 and y1 in this order separated by a space
character in the second line.
It is ensured there is at least one move that satisfies the requirement. When multiple solutions
exist, print any one of them.
Note that 0 ≤ x0 < w and 0 ≤ y0 < h always hold but x1 and/or y1 can be out of these ranges.
Sample Input 1
Sample Output 1
1 0
3 1
2 3
xox
ooo
4 2
ox
ox
ox
ox
Sample Input 2
Sample Output 2
3 3
xox
oxo
xox
4 4
oxxx
xxox
xoxo
xxxx
1 2
-1 -1
9
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2022–12–28
Problem E
Incredibly Cute Penguin Chicks
Time Limit: 6 seconds
The Incredibly Cute Penguin Chicks love to eat worms. One day, their mother found a long
string-shaped worm with a number of letters on it. She decided to cut this worm into pieces
and feed the chicks.
The chicks somehow love International Collegiate Programming Contest and want to eat pieces
with ICPC-ish character strings on them. Here, a string is ICPC-ish if the following conditions
hold.
• It consists of only C’s, I’s, and P’s.
• Two of these three characters appear the same number of times (possibly zero times) in
the string and the remaining character appears strictly more times.
For example, ICPC and PPPPPP are ICPC-ish, but PIC, PIPCCC and PIPE are not.
You are given the string on the worm the mother found. The mother wants to provide one or
more parts of the worm all with an ICPC-ish string, without wasting remains. Your task is to
count the number of ways the worm can be prepared in such a manner.
Input
The input is a single line containing a character string S consisting of only C’s, I’s, and P’s,
which is on the string-shaped worm the mother penguin found. The length of S is between 1
and 106, inclusive.
Output
Print in a line the number of ways to represent the string S as a concatenation of one or more
ICPC-ish strings modulo a prime number 998 244 353 = 223 × 7 × 17 + 1.
10
Sample Input 1
ICPC
Sample Input 2
CCCIIIPPP
Sample Input 3
PICCICCIPPI
Sample Output 1
2
Sample Output 2
69
Sample Output 3
24
In the first sample, the string “ICPC” can be represented in the following two ways.
• A single ICPC-ish string, “ICPC”.
• Concatenation of four ICPC-ish strings, “I”, “C”, “P”, and “C”.
11
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2022–12–28
Problem F
Make a Loop
Time Limit: 2 seconds
Taro is playing with a set of toy rail tracks. All of the tracks are arc-shaped with a right central
angle (an angle of 90 degrees), but with many different radii. He is trying to construct a single
loop using all of them. Here, a set of tracks is said to form a single loop when both ends of all
the tracks are smoothly joined to some other track, and all the tracks are connected to all the
other tracks directly or indirectly. Please tell Taro whether he can ever achieve that or not.
Tracks may be joined in an arbitrary order, but their directions are restricted by the directions
of adjacent tracks, as they must be joined smoothly. For example, if you place a track so that
a train enters eastward and turns 90 degrees northward, you must place the next track so that
the train enters northward and turns 90 degrees to either east or west (Figure F.1). Tracks may
cross or even overlap each other as elevated construction is possible.
Figure F.1. Example of smoothly joining tracks
Input
The input consists of a single test case in the following format.
n
r1 · · · rn
n represents the number of tracks, which is an even integer satisfying 4 ≤ n ≤ 100. Each ri
represents the radius of the i-th track, which is an integer satisfying 1 ≤ ri ≤ 10000.
Output
If it is possible to construct a single loop using all of the tracks, print Yes; otherwise, print No.
12
Sample Input 1
4
1 1 1 1
Sample Input 2
6
1 3 1 3 1 3
Sample Input 3
6
2 2 1 1 1 1
Sample Input 4
8
99 98 15 10 10 5 2 1
Sample Output 1
Yes
Sample Output 2
Yes
Sample Output 3
No
Sample Output 4
Yes
Possible loops for the sample inputs 1, 2, and 4 are depicted in the following figures.
(a) Sample 1
(b) Sample 2
Figure F.2. Possible loops for the sample inputs
(c) Sample 4
13
01201201234560123456050100050100ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2022–12–28
Problem G
Remodeling the Dungeon
Time Limit: 2 seconds
The Queen of Icpca resides in a castle peacefully. One day, she heard that many secret agents
had been active in other nations, and got worried about the security of the castle.
The castle has a rectangular dungeon consisting of h rows of w square rooms. Adjacent rooms are
separated by a wall. Some walls have doorways making the separated rooms intercommunicate.
The entrance and the exit of the dungeon are in the rooms located at two diagonal extreme
corners. The dungeon rooms form a tree, that is, the exit room is reachable from every room in
the dungeon through a unique route that passes all the rooms on the route only once.
In order to enhance the security of the castle, the Queen wants to remodel the dungeon so
that the number of rooms on the route from the entrance room to the exit room is maximized.
She likes the tree property of the current dungeon, so it must be preserved. Due to the cost
limitation, what can be done in the remodeling is to block one doorway to make it unavailable
and to construct one new doorway instead on a wall (possibly on the same wall).
Your mission is to find a way to remodel the dungeon as the Queen wants.
Input
The input consists of a single test case in the following format.
h w
c1,1c1,2 · · · c1,2w+1
c2,1c2,2 · · · c2,2w+1
...
c2h+1,1c2h+1,2 · · · c2h+1,2w+1
h and w represent the size of the dungeon, each of which is an integer between 2 and 500,
inclusive. The characters ci,j (1 ≤ i ≤ 2h + 1, 1 ≤ j ≤ 2w + 1) represent the configuration of
the dungeon as follows:
• c2i,2j = ‘.’ for 1 ≤ i ≤ h and 1 ≤ j ≤ w, which corresponds to the room i-th from the
north end and j-th from the west end of the dungeon; such a room is called the room (i, j).
• c2i+1,2j = ‘.’ or ‘-’ for 1 ≤ i ≤ h − 1 and 1 ≤ j ≤ w, which represents the wall between
the rooms (i, j) and (i + 1, j); the character ‘.’ means that the wall has a doorway and ‘-’
means it has no doorway.
14
• c2i,2j+1 = ‘.’ or ‘|’ for 1 ≤ i ≤ h and 1 ≤ j ≤ w − 1, which represents the wall between
the rooms (i, j) and (i, j + 1); the character ‘.’ means that the wall has a doorway and ‘|’
means it has no doorway.
• c1,2j = c2h+1,2j = ‘-’ (1 ≤ j ≤ w) and c2i,1 = c2i,2w+1 = ‘|’ (1 ≤ i ≤ h), which correspond
to the outer walls of the dungeon.
• c2i+1,2j+1 = ‘+’ for 0 ≤ i ≤ h and 0 ≤ j ≤ w, which corresponds to an intersection of walls
or outer walls.
The entrance and the exit of the dungeon are in the rooms (1, 1) and (h, w), respectively. The
configuration satisfies the tree property stated above.
Output
Output the maximum length of the route from the entrance room to the exit room achievable
by the remodeling, where the length of a route is the number of rooms passed including both
the entrance and exit rooms.
Sample Input 1
Sample Output 1
2 3
+-+-+-+
|.....|
+.+.+.+
|.|.|.|
+-+-+-+
6
Sample Input 2
Sample Output 2
2 3
+-+-+-+
|...|.|
+.+.+.+
|.|...|
+-+-+-+
4
15
Sample Input 3
Sample Output 3
15
5 5
+-+-+-+-+-+
|...|...|.|
+-+.+.+.+.+
|...|.|.|.|
+.+.+.+-+.+
|.|...|.|.|
+.+.+-+.+.+
|.|.....|.|
+-+.+.+-+.+
|...|.....|
+-+-+-+-+-+
In the first sample, if you block the doorway between the rooms (1, 1) and (1, 2) and construct
a new doorway between the rooms (2, 1) and (2, 2), then the unique route from (1, 1) to (2, 3)
passes all of the 6 rooms, which is obviously the maximum.
In the second sample, any remodeling keeps the length of the unique route from (1, 1) to (2, 3)
to be exactly 4.
In the third sample, one of the optimal ways is blocking the doorway between the rooms (4, 2)
and (4, 3) and constructing a new doorway between the rooms (2, 4) and (3, 4).
The configurations after the remodeling described above are as follows.
+-+-+-+
|.|...|
+.+.+.+
|...|.|
+-+-+-+
+-+-+-+
|...|.|
+.+.+.+
|.|...|
+-+-+-+
+-+-+-+-+-+
|...|...|.|
+-+.+.+.+.+
|...|.|.|.|
+.+.+.+.+.+
|.|...|.|.|
+.+.+-+.+.+
|.|.|...|.|
+-+.+.+-+.+
|...|.....|
+-+-+-+-+-+
16
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2022–12–28
Problem H
Cake Decoration
Time Limit: 10 seconds
You are ordering a cake to celebrate the New Year. You have to decide the numbers of decoration
items to be topped on the cake. Available items are dog figures, cat figures, red candies, and
blue candies.
You want all four items to decorate the cake, and all the numbers of the four items to be different
from each other. You also want the number of figures (the sum of dogs and cats) to be within
a certain range.
An extra charge for the decoration items is added to the price of the cake. The extra is, although
quite queer, the product of the numbers of the four decoration items. You want the cake to look
gorgeous as far as the budget allows. Thus, you are not satisfied with a decoration if you can
add any of the four items without violating the budget constraint.
The conditions stated above are summarized as follows. Let d, c, r, and b be the numbers of
dog figures, cat figures, red candies, and blue candies, respectively. All these numbers should
be different positive integers satisfying the following conditions for given X, L, and R :
• L ≤ d + c < R,
• d × c × r × b ≤ X,
• (d + 1) × c × r × b > X,
• d × (c + 1) × r × b > X,
• d × c × (r + 1) × b > X, and
• d × c × r × (b + 1) > X.
More than one combination of four numbers of decoration items may satisfy the conditions.
Your task is to find how many such combinations exist.
Input
The input consists of a single test case of the following format.
X L R
Here, X, L, and R are integers appearing in the conditions stated above. They satisfy 1 ≤ X ≤
1014 and 1 ≤ L < R ≤ 1014.
17
Output
Output the number of combinations of four numbers of decoration items that satisfy the condi-
tions stated above modulo a prime number 998 244 353 = 223 × 7 × 17 + 1.
Sample Input 1
24 4 6
Sample Input 2
30 5 6
Sample Input 3
30 9 20
Sample Output 1
12
Sample Output 2
4
Sample Output 3
0
Sample Input 4
Sample Output 4
100000000000000 1 100000000000000
288287412
For Sample Input 2, four combinations of (d, c, r, b) = (2, 3, 1, 5), (2, 3, 5, 1), (3, 2, 1, 5), and
(d, c, r, b) = (1, 4, 2, 3) is not eligible because its extra
(3, 2, 5, 1) satisfy all the conditions.
cost for the decoration items does not exceed X = 30 even after adding one more cat figure.
(d, c, r, b) = (1, 5, 2, 3) is also ineligible because d + c < R = 6 does not hold.
18
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2022–12–28
Problem I
Quiz Contest
Time Limit: 8 seconds
The final round of the annual World Quiz Contest is now at the climax!
In this round, questions are asked one by one, and the competitor correctly answering the goal
number of questions first will be the champion. Many questions have already been asked and
answered. The numbers of questions correctly answered so far by competitors may differ, and
thus the numbers of additional questions to answer correctly to win may be different.
The questions elaborated by the judge crew are quite difficult, and the competitors have com-
pletely distinct areas of expertise. Thus, for each question, exactly one competitor can find the
correct answer.
Who becomes the champion depends on the order of the questions asked. The judge crew know
all the questions and who can answer which, but they do not know the order of the remaining
questions, as the questions have been randomly shuffled. To help the judge crew guess the
champion of this year, count the number of possible orders of the remaining questions that
would make each competitor win. Note that the orders of the questions left unused after the
decision of the champion should also be considered.
Input
The input consists of a single test case of the following format.
n m
a1 · · · an
b1 · · · bn
Here, n is the number of competitors and m is the number of remaining questions. Both n and
m are integers satisfying 1 ≤ n ≤ m ≤ 2 × 105. Competitors are numbered 1 through n. The
following line contains n integers, a1, . . . , an, meaning that the number of remaining questions
that the competitor i can answer correctly is ai, where (cid:80)n
i=1 ai = m holds. The last line contains
n integers, b1, . . . , bn, meaning that the competitor i has to answer bi more questions correctly
to win. 1 ≤ bi ≤ ai holds.
Output
Let ci be the number of question orders that make the competitor i the champion. Output n
lines, each containing an integer. The number on the i-th line should be ci modulo a prime
number 998 244 353 = 223 × 7 × 17 + 1. Note that (cid:80)n
i=1 ci = m! holds.
19
Sample Input 1
Sample Output 1
2 4
2 2
1 2
20
4
Sample Input 2
Sample Output 2
4 6
1 1 2 2
1 1 1 2
Sample Input 3
4 82
20 22 12 28
20 22 7 8
168
168
336
48
Sample Output 3
746371221
528486621
148054814
913602744
20
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2022–12–28
Problem J
Traveling Salesperson in an Island
Time Limit: 2 seconds
You are a salesperson at one of the ports in an island. You have to visit all the ports of the
island and then come back to the starting port. Because you cannot swim and are scared of the
sea, you have to stay on the land during your journey.
The island is modeled as a polygon on a two-dimensional plane. The polygon is simple, that is,
its vertices are distinct and no two edges intersect or touch, other than consecutive edges which
touch at their common vertex. In addition, no two consecutive edges are collinear. Each port
in the island is modeled as a point on the boundary of the polygon. Your route is modeled as a
closed curve that does not go outside of the polygon.
In preparation for the journey, you would like to compute the minimum length of a route to
visit all the ports and return to the starting port.
Input
The input consists of a single test case of the following format.
n m
x1 y1
...
xn yn
x′
1 y′
1
...
m y′
x′
m
The first line contains two integers n and m, which satisfy 3 ≤ n ≤ 100 and 2 ≤ m ≤ 100.
Here, n is the number of vertices of the polygon modeling the island, and m is the number of
the ports in the island. Each of the next n lines consists of two integers xi and yi, which are
the coordinates of the i-th vertex of the polygon, where 0 ≤ xi ≤ 1000 and 0 ≤ yi ≤ 1000.
The vertices of the polygon are given in counterclockwise order. Each of the m following lines
consists of two integers x′
j, which are the coordinates of the j-th port. The route starts
and ends at (x′
1, y′
1). It is guaranteed that all the ports are on the boundary of the polygon and
pairwise distinct.
j and y′
Output
Output in a line the minimum length of a route to visit all the ports and return to the starting
port. The relative error of the output must be within 10−6.
21
Sample Output 1
5.656854249492381
Sample Output 2
16.64911064067352
Sample Input 1
4 4
0 0
2 0
2 2
0 2
1 0
1 2
2 1
0 1
Sample Input 2
8 2
0 0
4 0
4 4
0 4
0 3
3 3
3 1
0 1
0 0
0 4
These samples are depicted in the following figures. The shortest routes are depicted by the
thick lines. The gray polygons represent the islands. The small disks represent the ports in the
islands. Note that the route does not have to be simple, i.e., the route may intersect or overlap
itself as in the second sample, in which the same path between the two ports is used twice.
Figure J.1. Sample 1
Figure J.2. Sample 2
22
ICPC — International Collegiate Programming Contest
Asia Regional Contest, Yokohama, 2022–12–28
Problem K
New Year Festival
Time Limit: 7 seconds
The ICPC (Incredibly Colossal and Particularly Comfortable) Theater is giving a number of
traditional events to celebrate the New Year!
Each of the events has its own unalterable duration. Start times of the events are flexible as
long as no two events overlap. An event may start immediately after another event ends.
Start times of the events influence the costs. The cost of an event is given by a continuous
piecewise linear function (a polygonal line function) of its start time. Different events may have
different cost functions.
You are asked to schedule all the events minimizing the total cost.
Input
The input consists of a single test case of the following format.
n
Description1
...
Descriptionn
The first line contains an integer n, representing the number of events. 2 ≤ n ≤ 11 holds. The
descriptions of the events follow. The description of the i-th event, Descriptioni (1 ≤ i ≤ n),
has the following format.
m l
x1 y1
...
xm ym
The integer m in the first line is the number of vertices of the cost function of the event. The
integer l in the same line is the duration of the event. 1 ≤ m ≤ 60 and 1 ≤ l ≤ 108 hold.
The following m lines describe the cost function. The j-th line of the m lines consists of the two
integers xj and yj specifying the j-th vertex of the cost function. 0 ≤ x1 < · · · < xm ≤ 108 and
0 ≤ yj ≤ 108 hold. In addition, (yj+1 − yj)/(xj+1 − xj) is an integer for any 1 ≤ j < m.
The start time t of the event must satisfy x1 ≤ t ≤ xm. For j (1 ≤ j < m) satisfying xj ≤ t ≤
xj+1, the cost of the event is given as yj + (t − xj) × (yj+1 − yj)/(xj+1 − xj).
The total number of the vertices of all the cost functions is not greater than 60.
23
Output
Output the minimum possible total cost of the events in a line.
It is guaranteed that there is at least one possible schedule containing no overlap. It can be
proved that the answer is an integer.
Sample Output 1
1460
Sample Output 2
2022
Sample Input 1
3
3 50
300 2500
350 0
400 3000
2 120
380 0
400 2400
4 160
0 800
400 0
450 100
950 4600
Sample Input 2
4
2 160
384 0
1000 2464
3 280
0 2646
441 0
1000 2795
1 160
544 0
2 240
720 0
1220 2000
For Sample Input 1, making the (start time, end time) pairs of the three events to be (330, 380),
(380, 500), and (170, 330), respectively, achieves the minimum total cost without event overlaps.
The cost of the event 1 is 2500 + (330 − 300) × (0 − 2500)/(350 − 300) = 1000. Similarly, the
costs of the events 2 and 3 are 0 and 460, respectively.
For Sample Input 2, the minimum cost is achieved by (384, 544), (104, 384), (544, 704), and
(720, 960) for the four events.
24
Figure K.1. Cost functions in Sample Input 1 and a sample schedule
Figure K.2. Cost functions in Sample Input 2 and a sample schedule
In Figures K.1 and K.2, polylines in the top figure represent cost functions, and rectangles in
the bottom figure represent event durations of a schedule achieving the minimum total cost.
25
01000200030004000Event 1Event 2Event 333038017001000Event 1Event 2Event 305001000150020002500Event 1Event 2Event 3Event 438410454472001000Event 1Event 2Event 3Event 4