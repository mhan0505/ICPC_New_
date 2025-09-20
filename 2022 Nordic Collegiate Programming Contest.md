Nordic Collegiate Programming Contest
NCPC 2022
October 8, 2022
Problems
A Ace Arbiter
B Berry Battle
C Coffee Cup Combo
D Disc District
E Enigmatic Enumeration
F Foreign Football
G Graduation Guarantee
H Highest Hill
Icy Itinerary
I
J Junk Journey
K Keyboard Queries
Do not open before the contest has started.
Advice, hints, and general information
• The problems are not sorted by difﬁculty.
• Your solution programs must read input from standard input (e.g. System.in in Java or
cin in C++) and write output to standard output (e.g. System.out in Java or cout
in C++). For further details and examples, please refer to the documentation in the help
pages for your favorite language on Kattis.
• For information about which compiler ﬂags and versions are used, please refer to the
documentation in the help pages for your favorite language on Kattis.
• Your submissions will be run multiple times, on several different inputs. If your submission
is incorrect, the error message you get will be the error exhibited on the ﬁrst input on which
you failed. E.g., if your instance is prone to crash but also incorrect, your submission
may be judged as either “Wrong Answer” or “Run Time Error”, depending on which is
discovered ﬁrst. The inputs for a problem will always be tested in the same order.
• If you think some problem is ambiguous or underspeciﬁed, you may ask the judges for a
clariﬁcation request through the Kattis system. The most likely response is “No comment,
read problem statement”, indicating that the answer can be deduced by carefully reading
the problem statement or by checking the sample test cases given in the problem, or that
the answer to the question is simply irrelevant to solving the problem.
• In general we are lenient with small formatting errors in the output, in particular whitespace
errors within reason, and upper/lower case errors are often (but not always) ignored. But
not printing any spaces at all (e.g. missing the space in the string “1 2” so that it becomes
“12”) is typically not accepted. The safest way to get accepted is to follow the output
format exactly.
• For problems with ﬂoating point output, we only require that your output is correct up to
some error tolerance. For example, if the problem requires the output to be within either
absolute or relative error of 10−4, this means that
– If the correct answer is 0.05, any answer between 0.0499 and .0501 will be accepted.
– If the correct answer is 500, any answer between 499.95 and 500.05 will be accepted.
Any reasonable format for ﬂoating point numbers is acceptable. For instance, “17.000000”,
“0.17e2”, and “17” are all acceptable ways of formatting the number 17. For the deﬁnition
of reasonable, please use your common sense.
Problem A
Ace Arbiter
Alice and Bob are playing a friendly game of ping pong. The game consists of several
rounds. At the end of each round, exactly one player gets one point. The ﬁrst player to 11 points
wins. When that happens, the game immediately ends. Alice start serving the ﬁrst round, then
Bob serves for the next two rounds, then Alice serves twice, then Bob serves twice, and so on.
At any time in the game, the current score is written X-Y , where X is the number of points
of the player who is currently serving, and Y is the number of points of the other player. This
constant switching of the scores back and forth can be a little bit error-prone. Eve is the umpire,
and she wrote down a log of the current scores at a few different times during the game. But
since Eve is a bit unreliable, you worry that she wrote down the wrong scores. Write a program
which, given the list of scores Eve wrote down, checks whether or not this list of scores can
appear in an actual game.
Input
The ﬁrst line of input contains an integer n (1 ≤ n ≤ 100), the number of lines in the log. Then
follow n lines, each containing a string of the from X-Y (0 ≤ X, Y ≤ 11), the list of scores
Eve wrote down, in chronological order.
Output
If the input is a valid log of a not necessarily ﬁnished game, output “ok”. Otherwise, output
“error i”, where 1 ≤ i ≤ n is the largest value such that the list of the ﬁrst i − 1 entries is valid,
but the list of the ﬁrst i entries is invalid.
Sample Input 1
Sample Output 1
5
0-0
1-0
1-0
2-0
1-2
Sample Input 2
2
1-0
0-0
Sample Input 3
4
11-0
11-0
11-1
11-11
ok
Sample Output 2
error 2
Sample Output 3
error 3
NCPC 2022 Problem A: Ace Arbiter
1
Sample Input 4
4
0-0
1-0
0-2
2-1
Sample Output 4
error 3
NCPC 2022 Problem A: Ace Arbiter
2
Problem B
Berry Battle
Berry picking is hard work, but also a peaceful and relaxing
experience. After a long day of picking, it is common to see
nothing but berries once you close your eyes to sleep. As your
mind drifts into unconciousness, the berries will start living their
own life and create all kinds of absurd scenarios.
You are given a tree with n vertices numbered from 1 to n.
Initially, there is one berry in each vertex. There is also one ant
in each vertex, guarding the berries. When picking the berry at
vertex v, all the ants that are on different vertices will walk one step towards v. The ants already
at v will stay where they are. Note that since the graph is a tree, there is always one unique path
the ants will take.
Picture by Jonas Bergsten, public domain
Your goal is to pick all the berries in the tree. The ants are no danger to you as long as they
stay separated. But if at any point all the n ants end up in the same vertex, they will attack you.
Find a permutation of the vertices, so that if you pick the berries in that order, all the ants will
not end up in the same vertex.
Input
The ﬁrst line contains an integer n (2 ≤ n ≤ 3 · 105).
The following n − 1 lines each contain two integers u and v (1 ≤ u (cid:54)= v ≤ n), meaning that
an edge goes between vertices u and v.
Output
If it is impossible to ﬁnd an answer, print “NO”.
Otherwise, ﬁrst print “YES” on one line. On the second line, print n integers p1, p2, · · · , pn,
the order in which to pick the berries (1 ≤ pi ≤ n). This means that the i:th berry you pick is
the one in vertex pi.
Sample Input 1
Sample Output 1
YES
1 5 6 3 4 9 8 7 10 2
10
1 2
2 3
3 4
3 9
3 7
7 10
1 5
5 6
1 8
NCPC 2022 Problem B: Berry Battle
3
Sample Input 2
Sample Output 2
3
1 2
2 3
NO
NCPC 2022 Problem B: Berry Battle
4
Problem C
Coffee Cup Combo
Jonna is a university student who attends n lectures every day. Since most lectures are way too
simple for an algorithmic expert such as Jonna, she can only stay awake during a lecture if she
is drinking coffee. During a single lecture she needs to drink exactly one cup of coffee to stay
awake.
Some of the lecture halls have coffee machines, so Jonna can always make sure to get coffee
there. Furthermore, when Jonna leaves a lecture hall, she can bring at most two coffee cups with
her to the following lectures (one cup in each hand). But note that she cannot bring more than
two coffee cups with her at any given time.
Given which of Jonna’s lectures have coffee machines, compute the maximum number of
lectures during which Jonna can stay awake.
Input
The ﬁrst line contains the integers n (1 ≤ n ≤ 105), the number of lectures Jonna attends.
The second line contains a string s of length n. The i’th letter is 1 if there is a coffee machine
in the i’th lecture hall, and otherwise it is 0.
Output
Print one integer, the maximum number of lectures during which Jonna can stay awake.
Sample Input 1
10
0100010100
Sample Input 2
10
1100000000
Sample Input 3
1
0
Sample Output 1
8
Sample Output 2
4
Sample Output 3
0
NCPC 2022 Problem C: Coffee Cup Combo
5
This page is intentionally left blank.
Problem D
Disc District
You live in the Disc District of Flatland and work for the
Nearest Convenient Plot Company (NCPC). Your job is to ﬁnd
the nearest convenient plot of land outside of the Disc District to
build on.
The Disc District can be described as a disc on a plane with
center (0, 0) and some radius r. So a point is outside of the Disc
District if the (Euclidean) distance from it to the origin is strictly
larger than r. A point (x, y) on the plane is a convenient plot if
x and y are integers.
Input
The only line of the input contains a single integer r (1 ≤ r ≤ 106).
Mount Taranaki in New Zealand. Image by NASA.
Output
The output should contain a single line with two integers, the x and y coordinates of a convenient
building location that is closest to the Disc District. If there are more than one answer, output
any of them.
Sample Input 1
1
Sample Input 2
8
Sample Input 3
90210
Sample Output 1
1 1
Sample Output 2
4 7
Sample Output 3
69551 57450
NCPC 2022 Problem D: Disc District
7
This page is intentionally left blank.
Problem E
Enigmatic Enumeration
Your friend Cajsa had a graph with n vertices, and she needed to ﬁnd its shortest cycle. To do
this, she just took a random sequence of vertices and luckily this happened to be a shortest cycle.
“What are the odds?”, she asked herself and wrote another program to calculate this probability.
To do this, Cajsa needed an algorithm to count the number of shortest cycles in a graph. She
uses a homemade randomized algorithm that runs in O(1). But you suspect that this algorithm
is incorrect, because surely it would have to consider every vertex of the graph (right?). You
think that Cajsa’s algorithm just prints random numbers that happen to be correct on some small
graphs.
In response to these doubts, Cajsa generated a bunch of graphs, and challenges you to check
that her answers are correct.
You are given an undirected graph with n vertices and m edges, and your task is to count the
number of shortest cycles in it.
A cycle in a graph is a path of distinct vertices where, additionally, there is an edge between
the ﬁrst and last vertices of the path. Two cycles are considered distinct if they don’t consist of
the same set of edges. Thus the cycles 3, 1, 2 and 3, 2, 1 are the same, and the cycles 1, 2, 3 and
2, 3, 1 are considered the same.
Input
The ﬁrst line of input contains two integers n and m (3 ≤ n ≤ 3000, 3 ≤ m ≤ 6000), the
number of vertices and the number of edges.
The following m lines each contain two integers ui and vi (1 ≤ ui (cid:54)= vi ≤ n), indicating
that an undirected edge goes between ui and vi. The graph will not contain duplicate edges or
self-loops.
It is guaranteed that the graph contains at least one cycle. However, note that the graph does
not have to be connected.
Output
Print one integer, the number of shortest cycles in the graph.
Sample Input 1
Sample Output 1
4 4
1 2
2 3
3 4
4 1
1
NCPC 2022 Problem E: Enigmatic Enumeration
9
Sample Input 2
Sample Output 2
10
5 10
1 2
1 3
1 4
1 5
2 3
2 4
2 5
3 4
3 5
4 5
Sample Input 3
Sample Output 3
2
6 6
1 2
2 3
3 1
4 5
5 6
6 4
NCPC 2022 Problem E: Enigmatic Enumeration
10
Problem F
Foreign Football
You are on vacation in a foreign country. This country has a local football league, and you don’t
know any of the team names. However, you have found a table of all the results from this season,
and next to every match is the concatenated names of the two teams that played.
There are n teams in total, named s1, s2, · · · , sn. You are given the concatenation si + sj for
every ordered pair i (cid:54)= j. Find the teams names s1, s2, · · · , sn. Team names must be nonempty,
but they do not need to be distinct.
Input
The ﬁrst line of input contains the integer n (2 ≤ n ≤ 500).
The following n lines each contain n strings, the table of concatenated team names. The
j:th string on the i:th of these lines will contain the string si + sj if i (cid:54)= j, and “\*” if i = j. The
concatenated team names will consist of lower case characters a-z.
The total number of characters in concatenated team names is at most 106.
Output
If there is no solution, print “NONE”.
If there is more than one solution, print “MANY”.
If there is one unique solution, print “UNIQUE”, followed by n lines containing s1, s2, · · · , sn.
Sample Input 1
Sample Output 1
3
\* difaik difhammarby
aikdif \* aikhammarby
hammarbydif hammarbyaik \*
UNIQUE
dif
aik
hammarby
Sample Input 2
2
\* aaaa
aaaa \*
Sample Input 3
3
\* a ab
a \* b
ba b \*
Sample Output 2
MANY
Sample Output 3
NONE
Sample Input 4
Sample Output 4
2
\* zz
zz \*
UNIQUE
z
z
NCPC 2022 Problem F: Foreign Football
11
This page is intentionally left blank.
Problem G
Graduation Guarantee
Gustav is studying to become an interpreter. In this line of work,
knowing several languages is a must, and Gustav is already ﬂuent
in French, Mandarin, Nahuatl and even Finnish. But there is
one language that Gustav struggles with: Norwegian. Before
Gustav can graduate, he must complete the infamous Norwegian
Conclusive Proﬁciency Check.
This exam consists of n yes/no questions. Answering cor-
rectly gives +1 point, answering incorrectly gives −1 point, and
not answering gives 0 points. To pass the exam, at least k points are needed. For each question,
Gustav has a guess that he knows is correct with probability pi (0.5 ≤ pi ≤ 1). Note that
pi ≥ 0.5, because otherwise guessing the opposite would be better.
Picture by Milford, public domain
What is the maximum possible probability of passing the exam, assuming we carefully
choose which questions to answer and which ones to leave unanswered? Note that unlike a
programming contest, the exam does not have instant feedback. So Gustav will answer the
questions, hand in his answers, and only later be told the results.
Input
The ﬁrst line contains the two integers n and k (1 ≤ k ≤ n ≤ 5000). The second line contains n
real numbers pi (0.5 ≤ pi ≤ 1.0). These numbers will have at most 6 digits after the decimal
point.
Output
Output the probability that we pass the exam. Your answer will be considered correct if it has an
absolute or relative error of at most 10−6.
Sample Input 1
3 3
0.5 0.5 0.5
Sample Input 2
4 1
0.9 0.5 0.9 0.9
Sample Output 1
0.125
Sample Output 2
0.972
NCPC 2022 Problem G: Graduation Guarantee
13
This page is intentionally left blank.
Problem H
Highest Hill
Sweden may not have a particularly impressive mountain range com-
pared to other NCPC countries such as Norway and Iceland, but at
least it beats the ﬂatlands of Denmark. The situation is not so clear
when comparing other member countries though. For example, is Es-
tonia more mountainous than Lithuania1? To settle this question, you
want to determine which of the two countries has the most impressive
mountain peak.
An old photograph of Suur Munamägi, public
domain
A mountain range is deﬁned by sampling the heights hi of n equidistant points. Within a
mountain range, we call a triple of indices 1 ≤ i < j < k ≤ n a peak if hi ≤ · · · ≤ hj ≥ · · · ≥
hk. The height of a peak is deﬁned as the smaller of hj − hi and hj − hk.
Given a mountain range, can you ﬁnd the height of its highest peak?
Input
The ﬁrst line contains a single integer N (3 ≤ n ≤ 200 000), the number of sampled points of
the mountain range.
The second and ﬁnal line contains the heights h1, . . . , hN (0 ≤ hi ≤ 318 · 109) of the
sampled points, in nanometers above sea level.
It is guaranteed that the mountain range contains at least one peak.
Output
Output a single integer: the height of the highest peak.
Sample Input 1
Sample Output 1
11
0 1 2 3 4 5 4 3 2 1 0
5
Sample Input 2
Sample Output 2
10
29 85 88 12 52 37 19 86 7 44
67
Sample Input 3
3
2147483647 318000000000 2147483647
Sample Output 3
315852516353
Sample Input 4
Sample Output 4
3
1 1 1
0
1Yes, but not by much! The highest point in Lithuania is Aukštojas Hill, 293.84 meters above sea level, while
Estonia has the highest peak in the Baltics: Suur Munamägi is 318 meters above sea level.
NCPC 2022 Problem H: Highest Hill
15
This page is intentionally left blank.
Problem I
Icy Itinerary
It is a harsh and cold winter, in a town consisting of n houses.
Everybody is asleep in the early morning hours. The snow lies
deep on the ground, except on the m roads that connect some
pairs of houses. Only Thomas is awake.
Thomas the mailman needs to deliver mail to each of the
n houses in the town. The houses are numbered from 1 to n.
Thomas will start in his own house (house 1), and then visit
all the other houses in some order. He can use a bicycle to get
between two houses connected by a road, and he can use skis if there is no road between the
houses. But it is not possible to use skis on roads and the bicycle outside of roads. Switching
between bicycle and skis is tedious, so Thomas would like to do this at most once.
Picture by Stöhrfall, public domain
Your task is to ﬁnd an ordering a1, a2, · · · , an of the n houses so that a1 = 1, and there is at
most one index i (2 ≤ i ≤ n − 1) such that either
1. ai−1 and ai are connected by a road, but ai and ai+1 are not, or
2. ai−1 and ai are not connected by a road, but ai and ai+1 are.
In other words, the sequence starts at 1 and switches between using roads and non-roads at most
once.
Input
The ﬁrst line contains two integers n, m (2 ≤ n ≤ 3 · 105, 0 ≤ m ≤ 3 · 105), the number of
houses and the number of roads.
The next m lines each contain two integers ui, vi (1 ≤ ui (cid:54)= vi ≤ n), meaning that ui and vi
are connected by a road. The roads can be used in both directions, and all the unordered pairs
{ui, vi} are distinct.
There exists a valid ordering for every case in the input.
Output
Print n integers a1, a2, · · · , an on one line, the order in which to visit the houses.
Remember that the ﬁrst number a1 should be 1.
Sample Input 1
4 4
1 2
1 3
1 4
3 4
Sample Output 1
1 4 3 2
Sample Input 2
5 0
Sample Output 2
1 2 3 4 5
NCPC 2022 Problem I: Icy Itinerary
17
This page is intentionally left blank.
Problem J
Junk Journey
You are MALL-E, the mall scooter scooper robot. Your job
is to fetch all the misplaced mall scooters at the end of the day
and return them to the scooter depot. The mall is an inﬁnite
grid, containing n scooters that need to be returned. You can
move in one of four directions: up, down, left, or right, and each
move takes one second. If you move to a location that contains
a scooter, that scooter moves to the next location in the same
direction you were moving. If a scooter moves into a location
that contains another scooter, the same thing happens, so there
is never more than one scooter at each location and you never
occupy the same location as a scooter. If a scooter moves to the
scooter depot, it disappears. However, the robot can freely move
over the scooter depot.
A picture of Sample Input 2. The two leftmost scooters
can be pushed in the depot by moving up three times
and moving right twice.
The mall will soon open. You need to ﬁnd a way to get all the scooters to the depot in at
most 105 seconds.
Input
The ﬁrst line of the input contains a single integer n (1 ≤ n ≤ 50). The next line contains
four integers x0, y0, xt, and yt (0 ≤ x0, y0, xt, yt ≤ 30). This indicates that you start at (x0, y0)
and the depot is located at (xt, yt). Then follow n lines, each containing two integers x and y
(0 ≤ x, y ≤ 30). This indicates that there is a scooter located at (x, y). You, the depot, and all
the scooters will all have distinct locations.
Output
The output should contain a sequence of instructions, each on its own line. An instruction is one
of the following strings: “up”. “down”, “left”, or “right”.
Sample Input 1
1
0 0 2 0
1 0
Sample Output 1
right
NCPC 2022 Problem J: Junk Journey
19
Sample Input 2
Sample Output 2
8
1 1 4 4
5 4
6 4
3 4
2 4
4 5
4 6
4 3
4 2
up
up
up
right
right
down
down
down
right
up
up
right
right
right
up
left
left
up
up
up
left
down
down
NCPC 2022 Problem J: Junk Journey
20
Problem K
Keyboard Queries
Katrín and her friends are university students, and they go to a seminar every week. At the
start of each seminar, the professor divides the students into groups randomly. Katrín and her
friends dislike random groups, they want to form a group together so they can chat with each
other and not get to know the other students. The professor has a secret string S consisting of n
characters on their computer. This string acts as a seed for the random group generation. When
generating groups, a program manager is ran with a substring of S as input. But sometimes,
the professor mistypes and writes manacher instead. This will indicate that the substring is a
palindrome. Maybe Katrín can use this information to predict what the group division will look
like?
There is a secret string S with n characters in an unknown alphabet. You are given q queries
of two types.
• 1 l r: This means that the substring of S at indices l through r is a palindrome.
• 2 a b x y: This means that you should determine whether the substring at indices
a though b is equal to the substring at indices x through y, given the information in the
previous queries.
Input
The ﬁrst line of input contains two integers n and q (1 ≤ n ≤ 105, 1 ≤ q ≤ 2 · 105), the number
of characters in the unknown string and the number of queries.
The following q lines each start with a 1 or a 2 indicating the type of query. For queries of
type 1, two integers l and r follow (1 ≤ l ≤ r ≤ n), meaning that the corresponding substring
of S is a palindrome. For queries of type 2, four integers a, b, x, y follow (1 ≤ a ≤ b ≤ n,
1 ≤ x ≤ y ≤ n), meaning that you should determine whether those two substrings are equal or
not.
Output
For each query of the second kind print “Equal” if the substrings must be equal, “Not equal”
if the substrings can’t be equal, and “Unknown” if either possibility could be true given the
information thus far.
Sample Input 1
Sample Output 1
6 8
1 1 6
2 1 1 6 6
2 1 2 5 6
2 1 3 5 6
1 1 3
2 1 3 4 6
2 4 4 6 6
2 2 3 4 5
Equal
Unknown
Not equal
Equal
Equal
Unknown
NCPC 2022 Problem K: Keyboard Queries
21
This page is intentionally left blank.
