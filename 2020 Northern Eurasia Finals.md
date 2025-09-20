ICPC 2020–2021, NERC – Northern Eurasia Finals, Onsite
St. Petersburg, Minsk, Tbilisi, Riga – April 4th, 2021
Problem A. ASCII Automata Art
3 seconds
512 megabytes
Time limit:
Memory limit:
This problem statement is quite wordy by itself and does not need a legend. You are given a regular
expression and your task is to render its corresponding automaton as an ASCII art text drawing following
the speciﬁcation in the problem statement. Please, see examples.
A regular expression in this problem consists of uppercase letters from A to Z, special characters +, ?, \*,
non-terminal
and parenthesis that are used for grouping. An input to the problem is given by an
of the following BNF grammar:
input
(cid:104)
(cid:105)
expr
(cid:104)
term
(cid:105)
(cid:104)
(cid:105)
atom
(cid:104)
(cid:105)
letter
(cid:104)
::=
(cid:105)
::=
::=
::=
input
(cid:104)
expr
(cid:104)
(cid:105)
term
(cid:105)
(cid:104)
atom
(cid:104)
(cid:105)
letter
(cid:104)
(cid:105)
(cid:105)
::= ‘A’ | ‘B’ | ... | ‘Z’
(cid:104)
(cid:105)
|
|
term
(cid:104)
(cid:105)
atom
(cid:104)
| ‘(’
‘|’
expr
(cid:104)
term
|
(cid:105)(cid:104)
expr
(cid:105)
‘)’ |
(cid:105)
term
(cid:104)
atom
(cid:104)
atom
(cid:105)(cid:104)
‘+’ |
(cid:105)
(cid:104)
(cid:105)
atom
‘?’ |
atom
(cid:104)
(cid:105)
‘\*’
(cid:105)
A regular expression is rendered as an ASCII art picture using the precise rules that are given below. They
recursively deﬁne a unique representation for each regular expression as a rectangular box of characters
with the speciﬁed number of rows and columns. Empty characters of the representation, including trailing
ones, must be ﬁlled with spaces.
(cid:105)
term
(cid:104)
A
that consists of a sequence of n uppercase letters is rendered as a box of 3 rows and 4+n columns
using + and - characters to render a border on the ﬁrst and the last rows and columns as shown in the
non-terminal in the grammar is intentionally ambiguous. The
example. The production rule for the
term
(cid:104)
non-terminals in the regular expression must be grouped
longest possible sequence of adjacent
into a
of ‘NERC’ is rendered as the following
3
and rendered as a single box. For example, a
term
(cid:104)
8 box:
(cid:105)
letter
term
(cid:105)
(cid:105)
(cid:104)
(cid:104)
(cid:105)
×
+------+
+ NERC +
+------+
(cid:105)
(cid:104)
(cid:105)
atom
term
(cid:104)
term
(cid:104)
non-terminals and
that consists of a sequence of
A
non-terminals with letters (as
described above) is rendered by laying out the constituent boxes left-to-right, aligned vertically to the top,
with 2 columns separating adjacent boxes. The height of the resulting box is equal to the maximum height
of the constituent boxes. Each pair of adjacent boxes is joined by rendering -> characters on the 2nd row
in the columns between them. For example, a
of ‘A’,
atom
(cid:104)
+---+
+---+ +----+
+ N +->+ E +->+ RC +
+---+ +----+
+---+
of ‘N(E)RC’ (consisting of a sequence:
20 box:
of ‘RC’) is rendered as the following 3
of ‘(E)’, and a letters-only
atom
(cid:104)
term
(cid:104)
term
(cid:104)
×
(cid:105)
(cid:105)
(cid:105)
(cid:105)
(cid:105)
An
expr
(cid:104)
(cid:105)
that consists of a single
term
is rendered as its
(cid:104)
(cid:105)
term
(cid:104)
term
.
(cid:105)
(cid:105)
(cid:104)
(cid:104)
term
that consists of a ‘|‘-separated sequence of
boxes. The width of the resulting box is equal to the maximum width of the
non-literals is rendered by laying out the
An
expr
boxes top-to-bottom, aligned to the left, with a single row separating adjacent
corresponding
boxes plus 6.
term
(cid:104)
There are 3 additional columns on the left, and 3 on the right. The ﬁrst column and the last column use
+ and | characters to join the 2nd rows of all the
boxes from the top to the bottom one, with +
box. The 2nd and the 3rd columns on the left and the 3rd-to-last
placed on the 2nd row of each
term
(cid:104)
term
term
(cid:105)
(cid:105)
(cid:104)
(cid:105)
(cid:104)
(cid:105)
(cid:105)
(cid:104)
(cid:105)
Page 1 of 14
ICPC 2020–2021, NERC – Northern Eurasia Finals, Onsite
St. Petersburg, Minsk, Tbilisi, Riga – April 4th, 2021
and the 2nd-to-last columns on the right have -> characters on the 2nd rows of the corresponding
boxes. Additionally, shorter
expr
rows. For example, an
(cid:104)
term
(cid:105)
(cid:104)
boxes are connected on the right with extra - characters on their 2nd
term
of ‘C|ON|TEST’ is rendered as the following 11
14 box:
(cid:104)
(cid:105)
×
(cid:105)
+---+
+---+
+----+
+->+ C +---->+
|
|
|
|
|
|
+->+ ON +--->+
|
|
|
|
|
+------+ |
+->+ TEST +->+
+------+
atom
+----+
of ‘(’
An
(cid:104)
(cid:105)
expr
(cid:104)
atom
(cid:104)
(cid:105)
‘)’ is rendered as its
(cid:105)
‘+’ is rendered as a box of its source
expr
(cid:104)
.
(cid:105)
of
atom
(cid:104)
with 2 additional rows at the bottom
An
and 6 additional columns (3 on the left and 3 on the right). The ﬁrst and the last columns, starting with
the 2nd row, and the last row are ﬁlled with the connecting characters as shown in the example.
atom
(cid:104)
(cid:105)
(cid:105)
The 2nd row starts with +-> and ends with ->+ to connect to the 2nd row of the source
The last row starts with +<- to represent a backwards edge in the automaton.
atom
(cid:104)
(cid:105)
box.
•
•
For example, an
atom
(cid:104)
(cid:105)
of ‘A+’ is rendered as the following 5
11 box.
×
+---+
+->+ A +->+
+---+ |
|
|
|
+<--------+
of
atom
atom
(cid:104)
An
with 3 additional rows at the top and
6 additional columns (3 on the left and 3 on the right). The ﬁrst and the last columns (from the 2nd to
the 5th row) and the 2nd row are ﬁlled with the connecting characters as shown in the example.
‘?’ is rendered as a box of its source
atom
(cid:104)
(cid:104)
(cid:105)
(cid:105)
(cid:105)
The ﬁrst row of
‘?’ is always empty (ﬁlled with spaces).
The 2nd row ends with ->+ to represent an epsilon-edge in the corresponding automaton.
The 5th row starts with +-> and ends with ->+ to connect to the 2nd row of the source
atom
(cid:105)
(cid:104)
atom
(cid:104)
•
•
•
box.
(cid:105)
For example, an
atom
(cid:104)
(cid:105)
of ‘B?’ is rendered as the following 6
11 box.
×
+-------->+
|
|
|
+---+ |
+->+ B +->+
+---+
of
atom
atom
(cid:104)
An
with 5 additional rows (3 at the top
and 2 at the bottom) and 6 additional columns (3 on the left and 3 on the right). The ﬁrst and the last
columns, with the 2nd and the last row, are ﬁlled with the connecting characters as shown in the example.
‘\*’ is rendered as a box of its source
atom
(cid:104)
(cid:105)
(cid:105)
(cid:105)
(cid:104)
atom
The ﬁrst row of
‘\*’ is always empty (ﬁlled with spaces).
The 2nd row ends with ->+ to represent an epsilon-edge in the corresponding automaton.
The 5th row starts with +-> and ends with ->+ to connect to the 2nd row of the source
The last row starts with +<- to represent a backwards edge in the automata.
(cid:105)
(cid:104)
atom
(cid:104)
box.
(cid:105)
•
•
•
•
For example, an
atom
(cid:104)
(cid:105)
of ‘C\*’ is rendered as the following 8
11 box.
×
Page 2 of 14
ICPC 2020–2021, NERC – Northern Eurasia Finals, Onsite
St. Petersburg, Minsk, Tbilisi, Riga – April 4th, 2021
+-------->+
|
|
|
+---+ |
+->+ C +->+
+---+ |
|
|
|
+<--------+
(cid:104)
(cid:105)
input
, with
is rendered as a box that has 6 more columns than the corresponding box of the
An
3 additional columns on the left, and 3 on the right. The 2nd row starts with S-> to represent the starting
state of the automaton and ends with ->F to represent the ﬁnal state of the automaton. See the example
output.
expr
(cid:105)
(cid:104)
Input
The input consists of a single line that corresponds to the
problem statement and has at most 100 characters in length.
input
(cid:104)
(cid:105)
non-terminal of the grammar given the
Output
On the ﬁrst line of the output, write two integers h and w — the height and the width, correspondingly,
of the h
. On each of the next h lines, write w characters
input
of the corresponding ASCII art rendering.
w box that corresponds to the given
×
(cid:104)
(cid:105)
Example
NE?(ER)C++|(IS)\*?|(CHA((LL))ENGING)
standard input
standard output
23 57
+---+
+----+
S->+->+ N +->+-------->+->+ ER +->+->+->+ C +->+->+->+->F
+---+
| |
+---+ |
+----+ |
+<--------+
| +---+ |
|
| +---+ |
+->+ E +->+
+---+
|
|
|
|
+->+--------->+->+
| |
|
|
| |
|
| |
|
|
|
|
|
|
|
+<--------------+
|
|
|
|
|
+->+--------------->+---------------------------->+
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
+->+ CHA +->+ LL +->+ ENGING +------------------->+
+--------+
|
|
| +----+ |
+->+ IS +->+
| +----+ |
|
|
+<---------+
+-----+ +----+ +--------+
+-----+
+----+
Page 3 of 14
ICPC 2020–2021, NERC – Northern Eurasia Finals, Onsite
St. Petersburg, Minsk, Tbilisi, Riga – April 4th, 2021
Problem B. Button Lock
Time limit:
Memory limit:
3 seconds
512 megabytes
You are standing in front of the room with great treasures. The only thing stopping you is the door with a
1. Whenever you press a
push-button combination lock. This lock has d buttons with digits from 0 to d
button, it stays pushed down. You can not pop back up just one button, but there is a “RESET” button —
pressing it pops up all other buttons. Initially, no buttons are pushed down.
−
The door instantly opens when some speciﬁc set of digits is pushed down. Sadly, you don’t know the
password for it. Having read the documentation for this speciﬁc lock, you found out that there are n
possible passwords for this particular lock.
Find the shortest sequence of button presses, such that all possible passwords appear at least once during
its execution. Any shortest correct sequence of button presses will be accepted.
Input
1). Next n lines describe possible
The ﬁrst line contains two integers d and n (1
≤
passwords. Each line contains a string si of d zeros and ones: for all j from 1 to d the j-th character is 1
iﬀ the button with the digit j
1 must be pushed down.
10; 1
≤
≤
−
≤
n
d
2d
All strings si are diﬀerent, and each string contains at least one 1.
−
Output
On the ﬁrst line, print the number k — the minimum number of button presses. On the second line, print
k tokens, describing the sequence. Whenever you press a button with a digit, print that digit. Whenever
you press “RESET”, print “R”.
standard input
standard output
2
0 1
6
2 0 R 1 2 0
Examples
2 2
10
11
3 4
001
111
101
011
Note
In the second example, the sequence 1 2 R 2 0 1 is also possible.
Page 4 of 14
ICPC 2020–2021, NERC – Northern Eurasia Finals, Onsite
St. Petersburg, Minsk, Tbilisi, Riga – April 4th, 2021
Problem C. Cactus Not Enough
Time limit:
Memory limit:
3 seconds
512 megabytes
There was no problem about a cactus at the NERC 2020 online round. That’s a bad mistake, so judges
decided to ﬁx it. You shall not pass to the World Finals 2021 without solving a problem about a cactus!
A cactus is a connected undirected graph in which every edge lies on at most one simple cycle. Intuitively,
a cactus is a generalization of a tree where some cycles are allowed. Multiedges (multiple edges between
a pair of vertices) and loops (edges that connect a vertex to itself) are not allowed in a cactus.
Cher has got a cactus. She calls cactus strong if it is impossible to add an edge to it in such a way that
it still remains a cactus. But Cher thinks her cactus is not strong enough. She wants to add the smallest
possible number of edges to it to make it strong, i. e. to create a new cactus with the same vertices, so
that the original cactus is a subgraph of the new one, and it is impossible to add another edge to it so
that the graph remains a cactus. Cher hired you to do this job for her. So. . . it’s on you!
Input
The input consists of one or more independent test cases.
105), where n is the
The ﬁrst line of each test case contains two integers n and m (1
number of vertices in the graph. Vertices are numbered from 1 to n. Edges of the graph are represented
by a set of edge-distinct paths, where m is the number of such paths.
105, 0
m
≤
≤
≤
≤
n
si
≤
Each of the following m lines contains a path in the graph. A path starts with an integer number si
1000) followed by si integers from 1 to n. These si integers represent vertices of a path.
(2
Adjacent vertices in a path are distinct. The path can go through the same vertex multiple times, but
every edge is traversed exactly once in the whole test case. There are no multiedges in the graph (there
is at most one edge between any two vertices).
≤
The last line of the input after all test cases always contains two zeros. It does not deﬁne a test case. It
just marks the end of the input and does not require any output.
All graphs in the input are cacti. The total sum of all values of n and the total sum of all values of m
throughout the input both do not exceed 105.
Output
For each test case, ﬁrst output the line with the minimal possible number of additional edges A. Then
output A lines, each describing one edge as ui vi, where ui and vi are the numbers of vertices to connect.
After adding these edges, the resulting graph must be a strong cactus.
Example
standard input
standard output
6 1
7 1 2 5 6 2 3 4
3 1
4 1 2 3 1
5 2
3 1 3 5
3 1 2 4
7 2
6 1 2 3 4 5 3
3 6 5 7
0 0
1
1 4
0
1
5 4
2
1 3
6 7
Page 5 of 14
ICPC 2020–2021, NERC – Northern Eurasia Finals, Onsite
St. Petersburg, Minsk, Tbilisi, Riga – April 4th, 2021
Problem D. Digits
Time limit:
Memory limit:
3 seconds
512 megabytes
Diana loves playing with numbers. She’s got n cards with positive integer numbers ai written on them.
She spends her free time multiplying the numbers on the cards. She picks a non-empty subset of the cards
and multiplies all the numbers ai written on them.
Diana is happy when the product of the numbers ends with her favorite digit d. Now she is curious what
cards she should pick so that the product of the numbers on them is the largest possible and the last
decimal digit of the product is d. Please, help her.
Input
The ﬁrst line contains the integers n and d (1
ai (1
1000).
ai
≤
≤
Output
n
≤
≤
105, 0
d
≤
≤
9). The second line contains n integers
On the ﬁrst line, print the number of chosen cards k (1
written on the chosen cards in any order.
k
≤
≤
n). On the next line, print the numbers
If it is impossible to choose a subset of cards with the product that ends with the digit d, print the single
line with
1.
−
Examples
standard input
standard output
6 4
4 11 8 2 1 13
3 1
2 4 6
5 7
1 3 1 5 3
6 3
8 9 4 17 11 5
5 6
2 2 2 2 2
Note
5
1 2 4 11 13
-1
-1
3
9 11 17
4
2 2 2 2
In the ﬁrst example, 1
13 = 1144, which is the largest product that ends with the digit 4.
The same set of cards without the number 1 is also a valid answer, as well as a set of 8, 11, and 13 with
or without 1 that also has the product of 1144.
11
×
×
×
×
4
2
In the second example, all the numbers on the cards are even and their product cannot end with an odd
digit 1.
In the third example, the only possible products are 1, 3, 5, 9, 15, and 45, none of which end with the
digit 7.
In the fourth example, 9
In the ﬁfth example, 2
×
×
2
×
2
×
×
11
17 = 1683, which ends with the digit 3.
2 = 16, which ends with the digit 6.
Page 6 of 14
ICPC 2020–2021, NERC – Northern Eurasia Finals, Onsite
St. Petersburg, Minsk, Tbilisi, Riga – April 4th, 2021
Problem E. Equilibrium Point /\/\
Time limit:
Memory limit:
3 seconds
512 megabytes
Consider a balanced bracket sequence s with one type of brackets: ‘(’ and ‘)’.
There is a common geometrical representation of such a sequence. Starting at the point (0, 0), you draw
a polyline, for each bracket moving along a vector (1, 1) if it is an opening bracket, and along (1,
1) if it
is a closing bracket.
−
y
2
1
0
(
)
(
(
)
)
(3.4,0.6)
1
2
3
4
5
x
6
Consider an area between this curve and the line y = 0. It is a set of polygons. This area has its center
of mass at some point (x, y). Note that the center of mass might be outside of the area.
You are to solve the reverse problem. Given the length n and a point (x, y), ﬁnd any balanced bracket
sequence of length n such that the center of mass of its geometrical representation is located at (x, y).
Input
The ﬁrst line contains three numbers n, x, and y (n is an even integer, 2
≤
length of the desired sequence and the coordinates of the desired center of mass.
≤
n
36; 0 < x, y < n) — the
It is guaranteed that (x, y) is the center of mass of some balanced bracket sequence of length n, with
Euclidean-distance error of no more than 10−9.
Output
Output a balanced bracket sequence with brackets ‘(’ and ‘)’ of length n such that the center of mass
of its geometrical representation is located at the point (x, y), with Euclidean-distance error of no more
than 10−7.
Example
6 3.4 0.6
standard input
standard output
()(())
Page 7 of 14
ICPC 2020–2021, NERC – Northern Eurasia Finals, Onsite
St. Petersburg, Minsk, Tbilisi, Riga – April 4th, 2021
Problem F. Fiber Shape
Time limit:
Memory limit:
3 seconds
512 megabytes
Imagine a board with n pins put into it, the i-th pin is located at (xi, yi). For simplicity, we will restrict
the problem to the case where the pins are placed in vertices of a convex polygon.
Then, take a non-stretchable string of length l, and put it around all the pins. Place a pencil inside the
string and draw a curve around the pins, trying to pull the string in every possible direction. The picture
below shows an example of a string tied around the pins and pulled by a pencil (a point P ).
Your task is to ﬁnd an area inside this curve. Formally, for a given convex polygon S and a length l let’s
deﬁne a ﬁber shape F (S, l) as a set of points t such that the perimeter of the convex hull of S
does
not exceed l. Find an area of F (S, l).
t
∪ {
}
Input
105) — the number of vertices of the
The ﬁrst line contains two integers n and l (3
105) —
polygon S and the length of the string. Next n lines contain integers xi and yi (
coordinates of polygon’s vertices in counterclockwise order. All internal angles of the polygon are strictly
less than π. The length l exceeds the perimeter of the polygon by at least 10−3.
104; 1
xi, yi
105
≤
≤
≤
≤
≤
≤
−
n
8
l
·
Output
Output a single ﬂoating-point number — the area of the ﬁber shape F (S, l). Your answer will be considered
correct if its absolute or relative error doesn’t exceed 10−6.
Examples
3 4
0 0
1 0
0 1
4 5
0 0
1 0
1 1
0 1
5 17
0 0
2 -1
3 0
4 3
-1 4
standard input
standard output
3.012712585980357
5.682061989789656
37.719371276930820
Page 8 of 14
PICPC 2020–2021, NERC – Northern Eurasia Finals, Onsite
St. Petersburg, Minsk, Tbilisi, Riga – April 4th, 2021
Note
The following pictures illustrate the example tests.
Page 9 of 14
−10101−1012−1012−3−2−10123456−2−1012345ICPC 2020–2021, NERC – Northern Eurasia Finals, Onsite
St. Petersburg, Minsk, Tbilisi, Riga – April 4th, 2021
Problem G. Guide
Time limit:
Memory limit:
3 seconds
512 megabytes
Mister Gooti is the world-famous guide of The Freezing Isles. The topology of the Isles can be represented
as a tree with cities at the vertices and two-way roads between them. Gooti prepares a new sightseeing
tour over the Isles. He wants to ﬁnd the shortest path that starts in the capital and visits k diﬀerent
cities, including the capital. Please, help him.
Input
The ﬁrst line of the input contains the number of tests T (1
100). Each test consists of two lines.
The ﬁrst line contains the overall number of cities n in the Isles and the requested number of cities k for
the tour (1
1
integers where the i-th integer, pi, is the parent of the city i + 1 (1
i). The capital is the city with
the number 1 — the root of the tree.
100). The second line contains the description of the tree in a rooted manner: n
pi
≤
≤
≤
≤
≤
≤
−
≤
n
T
k
Output
For each test, the ﬁrst line of the output shall contain the length of the path l. The second line shall
contain l + 1 integers — the cities that lie on the path in the order of the traversal.
Example
3
6 2
1 1 2 2 3
6 6
1 1 2 2 3
6 4
1 2 3 4 5
Note
standard input
standard output
1
1 2
8
1 3 6 3 1 2 5 2 4
3
1 2 3 4
The following pictures illustrate all the three tests from the example.
1
5
2
4
3
2
6
4
1
5
3
6
1
2
3
4
5
Page 10 of 14
ICPC 2020–2021, NERC – Northern Eurasia Finals, Onsite
St. Petersburg, Minsk, Tbilisi, Riga – April 4th, 2021
Problem H. Hard Optimization
Time limit:
Memory limit:
3 seconds
512 megabytes
You are given a set of n segments on a line [Li; Ri]. All 2n segment endpoints are pairwise distinct integers.
The set is laminar — any two segments are either disjoint or one of them contains the other.
Choose a non-empty subsegment [li, ri] with integer endpoints in each segment (Li
Ri) in
such a way that no two subsegments intersect (they are allowed to have common endpoints though) and
the sum of their lengths ((cid:80)n
li) is maximized.
li < ri
≤
≤
i=1 ri
−
Input
The ﬁrst line contains a single integer n (1
n
2
·
≤
≤
103) — the number of segments.
The i-th of the next n lines contains two integers Li and Ri (0
i-th segment.
Li < Ri
≤
≤
109) — the endpoints of the
All the given 2n segment endpoints are distinct. The set of segments is laminar.
Output
On the ﬁrst line, output the maximum possible sum of subsegment lengths.
On the i-th of the next n lines, output two integers li and ri (Li
subsegment of the i-th segment.
≤
li < ri
≤
Ri), denoting the chosen
Example
4
1 10
2 3
5 9
6 7
Note
standard input
standard output
7
3 6
2 3
7 9
6 7
The example input and the example output are illustrated below.
2
4
3
1
0
1
2
3
4
5
6
7
8
9
10
11
4
3
2
1
0
1
2
3
4
5
6
7
8
9
10
11
Page 11 of 14
ICPC 2020–2021, NERC – Northern Eurasia Finals, Onsite
St. Petersburg, Minsk, Tbilisi, Riga – April 4th, 2021
Problem I. Is It Rated?
Time limit:
Memory limit:
3 seconds
512 megabytes
The popular improv website Interpretation Impetus hosts regular improv contests and maintains a rating
of the best performers. However, since improv can often go horribly wrong, the website is notorious for
declaring improv contests unrated. It now holds a wager before each improv contest where the participants
try to predict whether it will be rated or unrated, and they are now more popular than the improv itself.
Izzy and n other participants take part in each wager. First, they each make their prediction, expressed as
1 (“rated”) or 0 (“unrated”). Izzy always goes last, so she knows the predictions of the other participants
when making her own. Then, the actual competition takes place and it is declared either rated or unrated.
You need to write a program that will interactively play as Izzy. There will be m wagers held in 2021,
and Izzy’s goal is to have at most 1.3
b + 100 wrong predictions after all those wagers, where b is the
smallest number of wrong predictions that any other wager participant will have after all those wagers.
·
The number b is not known in advance. Izzy also knows nothing about the other participants — they might
somehow always guess correctly, or their predictions might be correlated. Izzy’s predictions, though, do
not aﬀect the predictions of the other participants and the decision on the contest being rated or not — in
other words, in each test case, your program always receives the same inputs, no matter what it outputs.
Interaction Protocol
First, a solution must read two integers n (1
10 000). Then, the solution
≤
must process m wagers. For each of them, the solution must ﬁrst read a string consisting of n 0s and 1s,
in which the i-th character denotes the guess of the i-th participant. Then, the solution must print Izzy’s
guess as 0 or 1. Don’t forget to ﬂush the output after printing it! Then, the solution must read the actual
outcome, also as 0 or 1, and then proceed to the next wager, if this wasn’t the last one.
1000) and m (1
m
≤
≤
≤
n
b + 100 mistakes, where b is the smallest
Your solution will be considered correct if it makes at most 1.3
number of mistakes made by any other participant. Note that if a solution outputs anything except 0 or
1 for a wager, it will be considered incorrect even if it made no other mistakes.
·
There are 200 test cases in this problem.
Example
standard input
standard output
3 4
000
1
100
1
001
0
111
1
Note
0
0
1
1
In the example, the participants made 1, 2, and 3 mistakes respectively, therefore b = 1 (the smallest of
these numbers). Izzy made 3 mistakes, which were not more than 1.3
b + 100 = 101.3, so these outputs
·
are good enough to pass this test case (as are any other valid outputs).
Page 12 of 14
ICPC 2020–2021, NERC – Northern Eurasia Finals, Onsite
St. Petersburg, Minsk, Tbilisi, Riga – April 4th, 2021
Problem J. Japanese Game
Time limit:
Memory limit:
3 seconds
512 megabytes
Joseph really likes the culture of Japan. Last year he learned Japanese traditional clothes and visual arts
and now he is trying to ﬁnd out the secret of the Japanese game called Nonogram.
In the one-dimensional version of the game, there is a row of n empty cells, some of which are to be ﬁlled
with a pen. There is a description of a solution called a proﬁle — a sequence of positive integers denoting
the lengths of consecutive sets of ﬁlled cells. For example, the proﬁle of [4, 3, 1] means that there are sets
of four, three, and one ﬁlled cell, in that order, with at least one empty cell between successive sets.
A suitable solution for n = 12 and p = [4, 3, 1].
A wrong solution: the ﬁrst four ﬁlled cells should be consecutive.
A wrong solution: there should be at least one empty cell before the last ﬁlled cell.
Joseph found out that for some numbers n and proﬁles p there are lots of ways to ﬁll the cells to satisfy the
proﬁle. Now he is in the process of solving a nonogram consisting of n cells and a proﬁle p. He has already
created a mask of p — he has ﬁlled all the cells that must be ﬁlled in every solution of the nonogram.
The mask for n = 12 and p = [4, 3, 1]: all the ﬁlled cells above are ﬁlled in every solution.
After a break, he lost the source proﬁle p. He only has n and the mask m. Help Joseph ﬁnd any proﬁle p(cid:48)
with the mask m or say that there is no such proﬁle and Joseph has made a mistake.
Input
The only line contains a string m — the mask of the source proﬁle p. The length of m is n (1
The string m consists of symbols # and \_ — denoting ﬁlled and empty cells respectively.
n
≤
≤
100 000).
Output
1. Otherwise, on the ﬁrst line, output an
If there is no proﬁle with the mask m, output the number
integer k — the number of integers in the proﬁle p(cid:48). On the second line, output k integers of the proﬁle p(cid:48).
−
Examples
\_\_#\_\_\_\_\_
\_#
\_\_\_
standard input
standard output
2
3 2
-1
0
Page 13 of 14
ICPC 2020–2021, NERC – Northern Eurasia Finals, Onsite
St. Petersburg, Minsk, Tbilisi, Riga – April 4th, 2021
Problem K. King’s Task
Time limit:
Memory limit:
3 seconds
512 megabytes
The brave Knight came to the King and asked permission to marry the princess. The King knew that
the Knight was brave, but he also wanted to know if he was smart enough. So he asked him to solve the
following task.
There is a permutation pi of numbers from 1 to 2n. You can make two types of operations.
1. Swap p1 and p2, p3 and p4, ..., p2n−1 and p2n.
2. Swap p1 and pn+1, p2 and pn+2, ..., pn and p2n.
The task is to ﬁnd the minimal number of operations required to sort the given permutation.
The Knight was not that smart actually, but quite charming, so the princess asks you to help him to solve
the King’s task.
Input
The ﬁrst line contains the integer n (1
permutation of numbers from 1 to 2n.
n
≤
≤
1000). The second line contains 2n integers pi — the
Output
Print one integer — the minimal number of operations required to sort the permutation. If it is impossible
to sort the permutation using these operations, print
1.
−
Examples
standard input
standard output
3
6 3 2 5 4 1
2
3 4 2 1
4
1 2 3 4 5 6 7 8
Note
3
-1
0
In the ﬁrst example, you can sort the permutation in three operations:
1. Make operation 1: 3, 6, 5, 2, 1, 4.
2. Make operation 2: 2, 1, 4, 3, 6, 5.
3. Make operation 1: 1, 2, 3, 4, 5, 6.
Page 14 of 14
