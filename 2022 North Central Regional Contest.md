icpc international collegiate
programming contestICPC North America ContestsNorth Central NA Regional ContestOfficial Problem Set2022
2023NACicpc.foundationicpc global sponsor
programming toolsupsilon pi epsilon
honor societyProblems
A Repetitive Song
B Exponent Exchange
C Chocolate Chip Fabrication
D Advertising ICPC
E Sun and Moon
F Streets Ahead
G Restaurant Opening
H Triangle Containment
I Digits of Unity
J Bog of Eternal Stench
NCNA 2022/2023
2
NACicpc.foundationICPC North America Contestsicpc international collegiate
programming contesticpc global sponsor
programming toolsupsilon pi epsilon
honor societyNorth Central NA Regional ContestNorth Central North America Regional Programming Contest
25 February 2023
• The languages supported are C, C++ 17 (with Gnu extensions), Java, Python 3 (with pypy3),
and Kotlin.
• Python 2 and C# are not supported this year.
• For all problems, read the input data from standard input and write the results to standard
output.
• In general, when there is more than one integer or word on an input line, they will be sep-
arated from each other by exactly one space. No input lines will have leading or trailing
spaces, and tabs will never appear in any input.
• Submit only a single source ﬁle for each problem.
• Python may not have sufﬁcient performance for some of the problems; use it at your discre-
tion.
This page is intentionally left blank.
Problem A
Repetitive Song
Time limit: 1 second
Your younger sibling is obsessed with a fairly repetitive song. They claim that it is not repetitive,
so you decided to prove your point by ﬁnding the longest (in terms of the number of words)
subsequence of the song that your sibling cannot deﬁnitively identify within the full song lyrics.
More formally, a length-(cid:96) subsequence of a song with n words is a tuple of (cid:96) integers 1 ≤ s1 <
s2 < · · · < s(cid:96) ≤ n identifying the words in the subsequence. The subsequence is non-identiﬁable
if there exists a different length-(cid:96) subsequence 1 ≤ t1 < t2 < · · · < tL ≤ n (with si (cid:54)= ti for at
least one index i) where word s1 in the song is identical to word t1, word s2 is identical to word t2,
etc.
Given the lyrics for a song, print the length of the longest non-identiﬁable subsequence.
Input
The ﬁrst line of input contains a single integer n (1 ≤ n ≤ 105) specifying the number of words in
the song lyrics.
Each of the next n lines contains one word of the song lyrics, given in order. Each word consists
of up to 20 uppercase (A–Z) and lowercase (a–z) letters. The same word may appear on multiple
lines. If two words do not match exactly (including the use of upper and lower case) then they are
considered to be different words.
Output
Output a single integer (cid:96), the number of words in the longest non-identiﬁable song subsequence.
If all of the song’s subsequences are identiﬁable, print 0. When determining if a subsequence is
identiﬁable, treat two words in the lyrics as identical if each of their corresponding characters are
identical (in other words, case does matter).
NCNA 2022/2023 Problem A: Repetitive Song
3
NACicpc.foundationICPC North America Contestsicpc international collegiate
programming contesticpc global sponsor
programming toolsupsilon pi epsilon
honor societyNorth Central NA Regional ContestSample Input 1
Sample Output 1
9
10
bow
bow
chick
chicka
chicka
bow
bow
chick
chicka
chicka
NCNA 2022/2023 Problem A: Repetitive Song
4
NACicpc.foundationICPC North America Contestsicpc international collegiate
programming contesticpc global sponsor
programming toolsupsilon pi epsilon
honor societyNorth Central NA Regional ContestSample Output 2
29
Sample Input 2
31
head
shoulders
knees
and
toes
knees
and
toes
head
shoulders
knees
and
toes
knees
and
toes
eyes
and
ears
and
mouth
and
nose
head
shoulders
knees
and
toes
knees
and
toes
NCNA 2022/2023 Problem A: Repetitive Song
5
NACicpc.foundationICPC North America Contestsicpc international collegiate
programming contesticpc global sponsor
programming toolsupsilon pi epsilon
honor societyNorth Central NA Regional ContestThis page is intentionally left blank.
Problem B
Exponent Exchange
Time limit: 1 second
Alice and Bob are playing a cooperative game. They hold bp dollars between them, for given
integers b and p. Alice initially holds x dollars, and Bob holds bp − x dollars. Alice and Bob want
to consolidate their money, so one person holds all the money.
In each transaction, one player can choose to send the other player by dollars, for some integer y
with 0 ≤ y < p. But each player wants to initiate as few transactions as possible. They are willing
to cooperate such that the player that initiates the most transactions (the busiest player), initiates
as few as possible.
Alice and Bob want to know the fewest number of transactions that the busiest player needs to
initiate to complete the transfer.
Input
The ﬁrst line of input contains two integers b (2 ≤ b ≤ 100) and p (2 ≤ p ≤ 1000), where b is the
base, and p is the number of digits.
The next line contains p integers xp−1, xp−2, . . . , x0, separated by spaces, with 0 ≤ xi < b and
0 < xp−1. These are the base-b digits of the value of x, with the most signiﬁcant digit ﬁrst.
Speciﬁcally, x = (cid:80)
0≤i<p bixi. Note that they are given in order from the highest power to the
lowest. For example, in the sample, 4 2 7 8 6 with b = 10 represents the base 10 number
42,786.
Output
Output a single integer, which is the minimum number of transactions the busiest player must
initiate to transfer all the money to either Alice or Bob.
Sample Input 1
10 5
4 2 7 8 6
Sample Output 1
7
NCNA 2022/2023 Problem B: Exponent Exchange
7
NACicpc.foundationICPC North America Contestsicpc international collegiate
programming contesticpc global sponsor
programming toolsupsilon pi epsilon
honor societyNorth Central NA Regional ContestThis page is intentionally left blank.
Problem C
Chocolate Chip Fabrication
Time limit: 1 second
You are making a chocolate chip cookie using a machine that has a rectangular pan composed of
unit squares. You have determined the shape of your cookie, which occupies some squares in that
area. Each square of your cookie must be chocolate chipiﬁed.
To make the cookie you will repeatedly perform the following two steps:
1. You place cookie dough in some unit squares.
2. You expose the cookie dough to a shallow chocolate chip solution. Any cookie dough square
that does not have all four adjacent squares (up, down, left, right) ﬁlled with cookie dough
becomes chocolate chipiﬁed. Note that any cookie dough in a square on the boundary of the
pan always gets chipiﬁed.
The following example shows how to make a cookie of the shape shown on the left (s):
(s)
-X-X-
XXXXX
XXXXX
-XXX-
--X--
(a1)
-D-D-
-D-D-
-DDD-
--D--
-----
(a2)
-C-C-
-C-C-
-CCC-
--C--
-----
(b1)
-C-C-
DCDCD
DCCCD
-DCD-
--D--
(b2)
-C-C-
CCCCC
CCCCC
-CCC-
--C--
First you place cookie dough in 8 squares (a1). All squares become chipiﬁed after the ﬁrst solution
exposure (a2). You place cookie dough in 8 more squares (b1). The second exposure makes every
square chipiﬁed and completes the cookie (b2).
Your chocolate chip solution is expensive, so you want to ensure that you perform the exposure as
few times as possible. Given a cookie shape, determine the minimum number of chocolate chip
solution exposures required to make the cookie.
Input
The ﬁrst line of input contains two integers n and m (1 ≤ n, m ≤ 1,000), indicating the pan has n
rows and m columns of unit squares.
Each of the next n lines contains a string of exactly m characters, where each character is either
“X”, representing a square occupied by your cookie, or “-”, representing an empty square.
The shape of your cookie occupies at least one square. Note that the shape may consist of multiple
pieces that are disconnected.
NCNA 2022/2023 Problem C: Chocolate Chip Fabrication
9
NACicpc.foundationICPC North America Contestsicpc international collegiate
programming contesticpc global sponsor
programming toolsupsilon pi epsilon
honor societyNorth Central NA Regional ContestOutput
Output the minimum number of chocolate chip solution exposures required to make your cookie.
Sample Input 1
Sample Output 1
5 5
-X-X-
XXXXX
XXXXX
-XXX-
--X--
2
Sample Input 2
Sample Output 2
4 5
--XXX
--X-X
X-XXX
XX---
1
Sample Input 3
Sample Output 3
5 5
XXXXX
XXXXX
XXXXX
XXXXX
XXXXX
3
NCNA 2022/2023 Problem C: Chocolate Chip Fabrication
10
NACicpc.foundationICPC North America Contestsicpc international collegiate
programming contesticpc global sponsor
programming toolsupsilon pi epsilon
honor societyNorth Central NA Regional Contest
Problem D
Advertising ICPC
Time limit: 1 second
You’re making a ﬂag to try to advertise ICPC! The ﬂag takes the form of a grid that is already ﬁlled
with some “C”, “I”, and “P” letters. A ﬂag is advertising ICPC if there exists at least one 2 × 2
subgrid that looks exactly like the following:
IC
PC
The ﬂag cannot be rotated or reﬂected. Every square in the grid must be ﬁlled with either a “C”,
“I”, or “P”. Count the number of ways to ﬁll the unﬁlled locations on the ﬂag such that the ﬂag is
advertising ICPC.
Input
The ﬁrst line contains two integers, n and m (2 ≤ n, m ≤ 8), where n is the number of rows and
m is the number of columns in the grid.
The next n lines each contains a string of length m. Each character in the string is either a “C”,
“I”, “P”, or “?”. A “?” means that that location is not yet ﬁlled with a letter.
These n lines form the grid that represents the ﬂag.
Output
Output a single integer, which is the number of ways to ﬁll the ﬂag such that it is advertising ICPC,
modulo 998,244,353.
Sample Input 1
3 3
???
?I?
???
Sample Output 1
243
Sample Input 2
Sample Output 2
2 2
IC
PC
1
NCNA 2022/2023 Problem D: Advertising ICPC
11
NACicpc.foundationICPC North America Contestsicpc international collegiate
programming contesticpc global sponsor
programming toolsupsilon pi epsilon
honor societyNorth Central NA Regional ContestThis page is intentionally left blank.
Problem E
Sun and Moon
Time limit: 1 second
You recently missed an eclipse and are waiting for the next one! To see any eclipse from your
home, the sun and the moon must be in alignment at speciﬁc positions. You know how many years
ago the sun was in the right position, and how many years it takes for it to get back to that position.
You know the same for the moon. When will you see the next eclipse?
Input
The input consists of two lines.
The ﬁrst line contains two integers, ds and ys (0 ≤ ds < ys ≤ 50), where ds is how many years
ago the sun was in the right position, and ys is how many years it takes for the sun to be back in
that position.
The second line contains two integers, dm and ym (0 ≤ dm < ym ≤ 50), where dm is how many
years ago the moon was in the right position, and ym is how many years it takes for the moon to be
back in that position.
Output
Output a single integer, the number of years until the next eclipse. The data will be set in such a
way that there is not an eclipse happening right now and there will be an eclipse within the next
5,000 years.
Sample Input 1
Sample Output 1
3 10
1 2
7
NCNA 2022/2023 Problem E: Sun and Moon
13
NACicpc.foundationICPC North America Contestsicpc international collegiate
programming contesticpc global sponsor
programming toolsupsilon pi epsilon
honor societyNorth Central NA Regional ContestThis page is intentionally left blank.
Problem F
Streets Ahead
Time limit: 2 seconds
International Connecting Passage Causeway is a long, rutted two-way country road crossed by
streets at different points.
There are many drivers, and each will drive along the country road starting at some intersection
and ending at some other intersection. For each driver, how many intersections will they drive
through?
Input
The ﬁrst line contains two integers, n (2 ≤ n ≤ 105) and q (1 ≤ q ≤ 105), where n is the number
of cross streets and q is the number of drivers.
Each of the next n lines contains a string of at most ten lowercase letters representing the name
of one of the streets that crosses the country road. All street names are unique. Driving along the
country road in some direction, one sees these streets in exactly the order provided.
Each of the next q lines contains two strings of at most ten lowercase letters representing the start
and end intersection for each driver. Queries will be between distinct streets.
Output
Output q lines, the ith line containing the number of intersections that the ith driver drives through.
Sample Input 1
3 3
first
second
third
first second
third first
second third
Sample Output 1
0
1
0
NCNA 2022/2023 Problem F: Streets Ahead
15
NACicpc.foundationICPC North America Contestsicpc international collegiate
programming contesticpc global sponsor
programming toolsupsilon pi epsilon
honor societyNorth Central NA Regional ContestThis page is intentionally left blank.
Problem G
Restaurant Opening
Time limit: 1 second
It is said that the three most important factors for determining whether
or not a business will be successful are location, location, and location.
The Incredible Cooks Preparing Cuisine are opening a new restaurant
in the International City Promoting Cooking, and they have hired you
to ﬁnd the optimal location for their restaurant.
You decide to model the city as a grid, with each grid square having
a speciﬁed number of people living in it. The distance between two
grid squares (r1, c1) and (r2, c2) is |r1 − r2| + |c1 − c2|. In order to
visit the restaurant, each potential customer would incur a cost equal
to the minimum distance from the grid square in which they live to the
grid square containing the proposed location of the restaurant. The total
cost for a given restaurant location is deﬁned as the sum of the costs of
everyone living in the city to visit the restaurant.
Given the current city layout, compute the minimum total cost if the
Incredible Cooks Preparing Cuisine select their next restaurant location optimally.
Image by wirestock on Freepik
Input
The ﬁrst line of input contains two integers, n and m (1 < n, m ≤ 50), where n is the number of
rows in the city grid and m is the number of columns.
Each of the next n lines contains m integers gij (0 ≤ gij ≤ 50), which speciﬁes the number of
people living in the grid square at row i, column j.
Output
Output a single integer, which is the total cost if the restaurant is selected optimally.
Sample Input 1
Sample Output 1
2 2
1 2
3 4
7
NCNA 2022/2023 Problem G: Restaurant Opening
17
NACicpc.foundationICPC North America Contestsicpc international collegiate
programming contesticpc global sponsor
programming toolsupsilon pi epsilon
honor societyNorth Central NA Regional ContestSample Input 2
Sample Output 2
1 10
3 49 4 31 10 31 50 24 10 42
591
NCNA 2022/2023 Problem G: Restaurant Opening
18
NACicpc.foundationICPC North America Contestsicpc international collegiate
programming contesticpc global sponsor
programming toolsupsilon pi epsilon
honor societyNorth Central NA Regional Contest
Problem H
Triangle Containment
Time limit: 3 seconds
You recently discovered there is treasure buried on your farm land. A lot of treasure! You quickly
decide to put a fence around the land.
Alas, you have but a single fence post! You will have to drive to town to get more fencing material.
But you can’t just leave the land as open as it is, so you decide to create a makeshift fence to protect
some of the treasure while you are gone. You will place the post in the ground and run some wire
in a straight line between two sides of your barn wall and the fence post to section off a triangular
area. Also, the ground is very hard: only places that were dug up to bury a treasure are soft enough
for you to quickly place the fence post.
To ﬁgure out the best option, you ﬁrst calculate the following. For each of the treasures in your
ﬁeld, if you were to place the fence post at that treasure and complete the fence as described,
then what is the total value of all treasures that would be enclosed by the fence? Note that the
treasure under the post you place is not considered enclosed by the fence (it might not be safe
since someone could dig around the post).
Sample Input 1 is illustrated below. The triangle that includes the point (−1, 10) encloses exactly
two other treasure points which have total value 4 + 8 = 12.
Input
The ﬁrst line of input contains two integers n (1 ≤ n ≤ 105) and x (1 ≤ x ≤ 109), where n is the
number of treasure points and x ﬁxes the two corners of the barn wall at locations (0, 0) and (x, 0).
Each of the next n lines contains three integers x, y, and v (−109 ≤ x ≤ 109, 1 ≤ y ≤ 109, and
1 ≤ v ≤ 109) giving the location (x, y) and value v of one of the treasure points. All of these
points are distinct. It is also guaranteed that for each point, the triangle formed with the barn wall
will not contain any other treasure point on its boundary.
NCNA 2022/2023 Problem H: Triangle Containment
19
NACicpc.foundationICPC North America Contestsicpc international collegiate
programming contesticpc global sponsor
programming toolsupsilon pi epsilon
honor societyNorth Central NA Regional Contest(0,0)(8,0)(-1,10)(-8,1)(0,3)(7,1)(8,2)Output
Output n lines, one for each treasure point in the order of the input. For each point output a single
integer, which is the total value of all points in the interior of the triangle that point forms with the
barn wall. Note that the value of the point itself should be excluded from this sum.
Sample Input 1
Sample Output 1
5 8
-8 1 1
-1 10 2
0 3 4
7 1 8
8 2 16
0
12
0
0
8
Sample Input 2
Sample Output 2
6 6
0 1 1
2 3 10
2 5 100
3 1 1000
3 5 10000
4 5 100000
0
1000
1010
0
1010
1000
NCNA 2022/2023 Problem H: Triangle Containment
20
NACicpc.foundationICPC North America Contestsicpc international collegiate
programming contesticpc global sponsor
programming toolsupsilon pi epsilon
honor societyNorth Central NA Regional Contest
Problem I
Digits of Unity
Time limit: 6 seconds
At the beginning of the school year, the students in the International College of Paper Cutters
(ICPC) choose their student IDs. The students can choose any positive integer less than or equal
to some maximum number for their IDs, but no two students can choose the same student ID.
After some deliberation among the ranks, the students decided they wanted to ﬁnd some common
ground between all their IDs. In particular, they want to choose their IDs such that the bitwise AND
of all of their student IDs has at least some minimum number of 1-bits. The students of the ICPC
are asking you to write a program to compute the number of ways to do this. Two assignments are
different if there is at least one student that has a different student ID in each assignment.
The bitwise AND of two integers a and b is an integer c whose binary representation is as follows:
the ith bit of c is 1 if and only if the ith bits of both a and b are 1. C, C++, Java, and Python all
support computing the bitwise AND of two integers using the & operator.
This deﬁnition generalizes to sets of numbers. The bitwise AND of a set of integers S is an integer
c whose binary representation is as follows: the ith bit of c is 1 if and only if the ith bit of each
element of S is 1.
Input
The single line of input contains three integers n (1 ≤ n ≤ 5 × 105), k (1 ≤ k ≤ 5 × 105), and
m (n ≤ m ≤ 5 × 106), where n is the number of students, k is the required minimum number of
common bits, and m is the maximum number any student ID could be.
Output
Output a single integer, which is the number of ways to choose n distinct student IDs from the
range \[1, m\] such that the number of 1-bits in the bitwise AND of the student IDs has at least k
1-bits. Since the answer may be large, output it modulo 998,244,353.
Sample Explanation
There are 2 students, they want the bitwise AND of their student IDs to have at least 2 1-bits and the
maximum allowed student ID is 10. The valid ID assignments are {(3, 7), (5, 7), (6, 7), (7, 3), (7, 5), (7, 6)}.
NCNA 2022/2023 Problem I: Digits of Unity
21
NACicpc.foundationICPC North America Contestsicpc international collegiate
programming contesticpc global sponsor
programming toolsupsilon pi epsilon
honor societyNorth Central NA Regional ContestSample Input 1
2 2 10
Sample Input 2
3 4 14
Sample Input 3
2 1 100000
Sample Output 1
6
Sample Output 2
0
Sample Output 3
910073387
NCNA 2022/2023 Problem I: Digits of Unity
22
NACicpc.foundationICPC North America Contestsicpc international collegiate
programming contesticpc global sponsor
programming toolsupsilon pi epsilon
honor societyNorth Central NA Regional Contest
Problem J
Bog of Eternal Stench
Time limit: 2 seconds
You are trying to reach the center of a Labyrinth, which means you must cross the Bog of Eternal
Stench. Legend says that if you put so much as one toe in the Bog you will smell bad... forever.
You would of course prefer to make it through the Bog with the minimum level of stench possible.
Luckily, you have previously determined that the stench does eventually wear off, and that some
areas of the Bog transfer more stench to you than others. There are also small islands where you
can rest, without any effect on your stench level. The ﬁrst island is the starting location of your
journey through the Bog of Eternal Stench, and the last is your destination at the other side.
From each island, established bridges allow you to travel to other islands, but these bridges can
only be used in one direction. Because this is the Bog of Eternal Stench, traveling along most
bridges will increase your overall stench by a speciﬁc amount. However, some bridges are quite
pleasant, and will decrease your overall stench as you travel along them. But there is a catch—your
stench level can never drop below 0. (A bridge that would decrease your stench level below 0 sets
it to 0 instead).
You have carefully mapped out all of the islands and bridges, and measured the amount each bridge
will increase or decrease your stench. As a result, it may be possible to traverse the Bog of Eternal
Stench and emerge with no stench at all!
Your top priority is reaching the destination island with minimum stench; you are willing to take
a circuitous path that visits some islands multiple times if doing so achieves this goal. Your path
must end at the destination island, but you don’t have to leave the Bog immediately the ﬁrst time
your reach your destination, if taking an additional detour and returning to the island later would
decrease your ﬁnal stench value.
Input
The ﬁrst line of input contains two integers n and m (1 ≤ n, m ≤ 2,000), where n is the number
of islands and m is the number of direct bridges.
Each of the next m lines contains 3 integers u, v, and s (1 ≤ u, v ≤ n, −109 ≤ s ≤ 109), indicating
that there is a direct bridge from island u to island v that changes your overall stench level by s. It
is guaranteed that u (cid:54)= v, and that there is at most one direct bridge from u to v (but there can also
be another direct bridge from v to u).
You may assume that it is possible to reach island n (your destination) from island 1 (your starting
location).
NCNA 2022/2023 Problem J: Bog of Eternal Stench
23
NACicpc.foundationICPC North America Contestsicpc international collegiate
programming contesticpc global sponsor
programming toolsupsilon pi epsilon
honor societyNorth Central NA Regional ContestOutput
Output a single integer, which is the minimum stench level you can exit the Bog with, assuming
you begin with 0 stench.
Sample Input 1
Sample Output 1
4 4
1 2 5
1 3 -2
2 4 1
3 4 10
6
Sample Input 2
Sample Output 2
5 5
1 2 1000
2 3 -3
3 4 1
4 2 0
2 5 2
3
Sample Input 3
Sample Output 3
3 3
1 3 -10
3 2 2
2 3 -1
0
NCNA 2022/2023 Problem J: Bog of Eternal Stench
24
NACicpc.foundationICPC North America Contestsicpc international collegiate
programming contesticpc global sponsor
programming toolsupsilon pi epsilon
honor societyNorth Central NA Regional Contest