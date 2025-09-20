Northwestern European
Regional Contest 2019
NWERC 2019
Eindhoven, November 17
Problems
A Average Rank
B Balanced Cut
C Canvas Line
D Disposable Switches
E Expeditious Cubing
F Firetrucks Are Red
G Gnoll Hypothesis
H Height Proﬁle
I
Inverted Deck
J Jackdaws And Crows
K Kitesurﬁng
Do not open before the contest has started.
This page is intentionally left blank.
NWERC 2019
Problem A
Average Rank
Time limit: 5 seconds
The National Weekly Escape Room Challenge (NWERC) is a long-running competition held in
Eindhoven. Every week a new escape room is presented, and anyone who completes it in their
ﬁrst attempt gains one point.
At the end of each week, competitors are ranked by the total number of points accumulated
so far, highest ﬁrst. In case of a tie, they share the same rank. In other words, the rank of a
competitor is one more than the number of people with a strictly larger number of points.
Figure A.1: Illustration of Sample Input 3.
In total there have been n participants in the contest, and the contest has been going for w weeks.
For each week you are given a list of the competitors that gained a point that week. Your task is
to calculate the average rank during the w-week competition for each competitor.
Figure A.1 illustrates the score progression in the third sample.
Input
The input consists of:
•
•
One line with two integers n and w (1
the number of weeks. The competitors are numbered from 1 to n.
w lines (one for each week), each containing an integer k (0
k distinct integers c1, . . . , ck (1
≤
c1, . . . , ck each gained a point that week.
n, w
≤
≤
≤
ci
3
·
n) followed by
≤
n for all i), indicating that the k competitors
≤
k
105), the number of competitors and
The total number of points awarded is at most 1 million.
Output
Output n lines, the ith of which contains the average rank of the ith competitor during the
w-week competition. Your answers should have an absolute or relative error of at most 10−6.
Sample Input 1
Sample Output 1
3 2
2 1 2
2 1 3
1.000000
1.500000
2.500000
NWERC 2019 Problem A: Average Rank
1
+1+1+1+1+1+1+1+1+1+1+1+1Rank1:competitor3Rank2:competitor5Rank3:competitor2,4Rank5:competitor1(4points)(3points)(2points)(1point)NWERC 2019
Sample Input 2
Sample Output 2
3 1
0
1.000000
1.000000
1.000000
Sample Input 3
Sample Output 3
5 6
2 3 5
2 3 1
0
3 3 5 2
3 5 4 2
2 3 4
3.166666667
3.333333333
1.000000000
3.833333333
1.666666667
NWERC 2019 Problem A: Average Rank
2
NWERC 2019
Problem B
Balanced Cut
Time limit: 4 seconds
Professor Anna van Lier is preparing to give a lecture on balanced binary search trees. Recall
that these are binary trees with two properties:
•
•
Balanced tree: For every node, the height of its left subtree and the height of its right
subtree differ by at most 1. For instance in Figure B.1, the left and right subtrees of node
7 have heights 2 and 1, respectively. If a node does not have a left (or right) subtree then
that subtree is considered to have height 0.
Search tree: Each node has a value. The value of a node is greater than all the values in
the left subtree of the node, and smaller than all the values in the right subtree of the node.
For instance in Figure B.1, the left subtree of node 7 contains the values 4, 5 and 6 which
are all smaller than 7.
Anna got a picture of such a tree from a colleague. This tree has n nodes with the values 1 to n.
However, it turns out to be too big to ﬁt on her slides so she would like to make it smaller. In
particular, she would like to erase some nodes from the tree such that it has exactly k remaining
nodes. Whenever she erases a node, she also erases the subtrees of that node. Of course, the
resulting tree must still be a balanced binary search tree.
For pedagogical purposes, Anna would like the node values in her ﬁnal tree to be small.
Therefore, she wants the list of the k remaining node values to be the lexicographically smallest
possible. For example she would prefer a tree containing values 2, 5, 9 over a tree containing
values 2, 6, 7.
As Anna is far too busy doing more important things, the task of ﬁnding which nodes to erase
falls upon one of her teaching assistants, i.e., you.
Figure B.1: Illustration of Sample Input 2 and its solution.
Input
The input consists of:
•
•
One line with two integers n and k (2
·
nodes in the tree and the number of nodes to keep.
n lines, the ith of which contains an integer pi (1
node with value i or
≤
≤
n
5
≤
1 if the node with value i is the root.
pi
≤
−
It is guaranteed that the given tree is a balanced binary search tree.
105, 1
k
n
−
≤
≤
1), the number of
n or pi =
1), the parent of the
−
NWERC 2019 Problem B: Balanced Cut
3
31278546⇒31278546NWERC 2019
Output
Output a single line with a binary string of length n. The ith character should be ‘1’ if the node
with value i should be kept, and ‘0’ if it should be erased.
Sample Output 1
010
Sample Output 2
11101010
Sample Input 1
3 1
2
-1
2
Sample Input 2
8 5
3
1
-1
5
7
5
3
7
NWERC 2019 Problem B: Balanced Cut
4
NWERC 2019
Problem C
Canvas Line
Time limit: 1 second
Your friend Charmion asked you to hang some canvases out to dry on a straight washing line for
an art project she has been working on. The canvases are artfully arranged such that none of
them overlap, although they may touch along the edges. For stability, each canvas must be held
by two pegs, but because the canvases are very rigid, they can be held from anywhere.
Each canvas is an integral number of centimetres wide (at least 10 cm). Each peg is slightly less
than 1 cm wide. Canvases and pegs are all placed at integral centimetre positions along the line.
Unnecessary things touching any canvas is a smudge risk, thus every canvas should be held by
exactly two pegs, no more and no less. Given all of the pegs that are already attached to the line,
place as few as possible additional pegs as necessary to hold all of the canvases.
Figure C.1: Illustration of a solution to Sample Input 2. Pre-existing pegs are marked in
white.
Input
The input consists of:
103), the number of canvases on the line.
109 and
ri), the positions of the left and the right end of the ith canvas in centimetres.
(cid:96)i < ri
≤
≤
•
•
•
•
n
≤
One line with an integer n (1
≤
n lines, the ith of which contains two integers (cid:96)i and ri (0
(cid:96)i + 10
One line with an integer p (0
2
≤
One line with p integers x1, . . . , xp (0
existing peg in centimetres.
·
≤
≤
≤
≤
p
103), the number of pegs already used.
xi < xi+1
109 for each i), the position of each
Canvases are given from left to right and may touch only at edges, that is ri
(cid:96)i+1 for each i.
≤
Output
If the canvases can be secured, output the smallest number of extra pegs needed to secure all of
the canvases while touching each exactly twice. On the next line output the integer positions of
all of the new pegs.
Otherwise, output “impossible”.
If there are multiple optimal solutions, you may output any one of them.
NWERC 2019 Problem C: Canvas Line
5
NWERC 2019
Sample Input 1
Sample Output 1
4
0 18
18 28
28 40
49 60
4
6 12 35 60
Sample Input 2
5
2 15
15 25
25 40
42 52
52 62
3
5 29 52
Sample Input 3
3
0 60
60 120
120 140
4
20 60 80 120
3
28 19 49
Sample Output 2
4
15 25 49 58
Sample Output 3
impossible
NWERC 2019 Problem C: Canvas Line
6
NWERC 2019
Problem D
Disposable Switches
Time limit: 4 seconds
Having recently been hired by Netwerc Industries as
a network engineer, your ﬁrst task is to assess their
large and dated ofﬁce network. After mapping out the
entire network, which consists of network switches
and cables between them, you get a hunch that, not
only are some of the switches redundant, some of
them are not used at all! Before presenting this to
your boss, you decide to make a program to test your
claims.
The data you have gathered consists of the map of the
network, as well as the length of each cable. While
you do not know the exact time it takes to send a
network packet across each cable, you know that it can be calculated as (cid:96)/v + c, where
Picture by Ted Sakshaug on Flickr, cc by
(cid:96) is the length of the cable,
v is the propagation speed of the cable, and
c is the overhead of transmitting the packet on and off the cable.
•
•
•
You have not been able to measure v and c. The only thing you know about them is that they
are real numbers satisfying v > 0 and c
0, and that they are the same for all cables. You also
know that when a network packet is being transmitted from one switch to another, the network
routing algorithms will ensure that the packet takes an optimal path—a path that minimises the
total transit time.
≥
Given the map of the network and the length of each cable, determine which switches could
never possibly be part of an optimal path when transmitting a network packet from switch 1 to
switch n, no matter what the values of v and c are.
Input
The input consists of:
One line with two integers n, m (2
≤
and the number of cables in the network. The switches are numbered from 1 to n.
m lines, each with three integers a, b and (cid:96) (1
≤
network cable of length (cid:96) connecting switches a and b.
2 000, 1
n, 1
a, b
m
≤
≤
≤
≤
≤
≤
n
(cid:96)
104), the number of switches
109), representing a
•
•
There is at most one cable connecting a given pair of switches, and no cable connects a switch
to itself. It is guaranteed that there exists a path between every pair of switches.
Output
First output a line with an integer k, the number of switches that could never possibly be part of
an optimal path when a packet is transmitted from switch 1 to switch n. Then output a line with
k integers, the indices of the k unused switches, in increasing order.
NWERC 2019 Problem D: Disposable Switches
7
NWERC 2019
Sample Input 1
Sample Output 1
2
4 6
7 8
1 2 2
1 3 1
1 4 3
2 6 1
2 7 2
3 5 1
4 7 2
5 7 1
Sample Input 2
Sample Output 2
0
5 6
1 2 2
2 3 2
3 5 2
1 4 3
4 5 3
1 5 6
Sample Input 3
Sample Output 3
5 6
1 2 2
2 3 1
3 5 2
1 4 3
4 5 3
1 5 6
1
4
NWERC 2019 Problem D: Disposable Switches
8
NWERC 2019
Problem E
Expeditious Cubing
Time limit: 2 seconds
Your friend Claire has dragged you along to a speedcubing
event that is happening in Eindhoven. These events are all
about solving the Rubik’s cube and similar twisty puzzles as
quickly as possible. The attendants of the event can enter into
various competitions based on the type and size of the puzzle,
and there are even special competitions where the puzzles need
to be solved one-handed or blindfolded.
3
×
×
Claire is competing in the most popular competition: speed-
3 Rubik’s cube, pictured on the right. Each
solving the 3
contestant needs to solve the cube ﬁve times, each time with a
different random scramble. After all solves are completed, the
best and the worst times are discarded and the ﬁnal score is the
average of the remaining three times. The contestant with the
smallest ﬁnal score wins.
The classic Rubik’s cube.
Picture by Keqs on Wikimedia Commons, cc-by sa
Claire has done well in the competition so far and is among the contenders for the overall
victory. All the other contestants have already ﬁnished their ﬁve solves, but Claire has one solve
remaining. By looking at the ﬁnal scores of the other contestants, she has deduced her own
target ﬁnal score. As long as her ﬁnal score is less than or equal to this target score, she will be
declared the overall winner. Is it possible for her to win the competition, and if so, what is the
worst time she can have on her last solve in order to do so?
Input
The input consists of:
•
•
One line with four real numbers t1, t2, t3 and t4, the times Claire got on her ﬁrst four
solves.
One line with a real number t, Claire’s target ﬁnal score, the worst ﬁnal score she can
have in order to be declared the overall winner.
Each number is between 1 and 20, inclusive, and is given with exactly two decimal places.
Output
If it is not possible for Claire to win the event, output “impossible”. If she will win regardless
of the time she gets on her last solve, output “infinite”. Otherwise, output the worst time
she can have on her last solve in order to be declared the overall winner. Output the number to
exactly two decimal places.
Sample Input 1
6.38 7.20 6.95 8.11
7.53
Sample Output 1
infinite
NWERC 2019 Problem E: Expeditious Cubing
9
NWERC 2019
Sample Output 2
6.82
Sample Output 3
impossible
Sample Input 2
6.38 7.20 6.95 8.11
6.99
Sample Input 3
6.38 7.20 6.95 8.11
6.45
NWERC 2019 Problem E: Expeditious Cubing
10
NWERC 2019
Problem F
Firetrucks Are Red
Time limit: 5 seconds
Lily is fascinated by numbers. She believes the whole world
revolves around them, and that everything is connected by
numbers. Her friends, Alice, Bob, Charlie and Diane, are
not convinced. But she gives them an example:
Alice lives in house number 25 on her street, but
that is exactly Bob’s age. Bob is born on June
4th, and Charlie was his parents’ fourth child.
Finally, Diane has ﬁve ﬁngers on her left hand,
which happens to be the same as the number of
toes that Bob has on his right foot!
Numbers by Ksayer1 on Flickr, cc by-sa
This shows that her friends are all connected—either directly or indirectly—by numbers. But
she still has to convince her family as well as her coworkers.
Given a group of n individuals, and a set of numbers that describe each individual, help Lily
come up with a proof that shows that everyone in this group is either directly or indirectly
connected by numbers, or determine that this is not possible.
Input
The input consists of:
105), the number of individuals in the group. The
•
•
·
n
≤
≤
One line with an integer n (2
2
individuals are numbered from 1 to n.
n lines, describing the individuals in the group.
The ith such line starts with an integer mi (1
that describe individual i.
The remainder of the line has mi distinct integers di,1, . . . , di,mi (1
j), the set of numbers that describe individual i.
mi
≤
≤
2
·
105), the number of numbers
di,j
≤
≤
109 for each
It is guaranteed that the sum over all mi is at most 2
105.
·
Output
−
Output a proof in the form of n
1 lines, each of which contains three integers p, q and r,
where p and q are distinct individuals that are both described by the number r. Using only these
relations, it must be possible to show that any pair of individuals in the group are connected
either directly or indirectly.
If no such proof exists, output “impossible”. If there are multiple proofs, you may output
any one of them.
NWERC 2019 Problem F: Firetrucks Are Red
11
NWERC 2019
Sample Output 1
impossible
Sample Input 1
6
2 17 10
1 5
2 10 22
3 17 22 9
2 17 8
3 9 22 16
Sample Input 2
Sample Output 2
6
2 17 10
2 5 10
2 10 22
3 17 22 9
2 17 8
3 9 22 16
1 3 10
2 3 10
3 4 22
4 5 17
4 6 9
NWERC 2019 Problem F: Firetrucks Are Red
12
NWERC 2019
Problem G
Gnoll Hypothesis
Time limit: 2 seconds
You are a huge fan of the RPG The Eldest Scrolls: Earthrim and know all of the game’s internal
mechanics. For instance, when spawning a new monster, each of the n different types of
monsters in the game has some ﬁxed probability of appearing, and you know exactly what this
probability distribution over monster types is.
However, in the latest update the developers seem to have changed the way monsters are spawned.
After some testing and reverse engineering, you realise that instead of spawning all n types of
monsters, each spawn location only has a spawn pool of k monster types. These spawn pools
are chosen randomly at the start of the game, independently for each spawn location, with every
monster type having the same chance of being chosen for the spawn pool. And apparently a
developer was lazy with adjusting the spawn chances. Instead of normalising the spawn chances
of the k chosen types, the developer decided that if a type of monster is not chosen, its spawn
chance is added to the next chosen monster type in the list of types (and if monster types at the
end of the list are not chosen, their spawn chances are added to the ﬁrst chosen monster type
in the list). For example, Figure G.1 shows a small example with n = 5 monsters, a possible
random choice of k = 3 of those monsters, and the resulting spawn probabilities for those 3
monsters.
After the update, some monster types seem to appear less often than before, and some more
often (for instance now there seem to be Gnolls all over the place). You believe that the new
spawning logic may be responsible for this by having changed the effective spawn chances of
the monsters. In order to test this hypothesis, you decide to compute these effective spawn
chances after the update.
Figure G.1: Sample Input 1 and one possible spawn pool with adjusted spawn chances.
Input
The input consists of:
•
•
n
One line with two integers n and k (1
k
500), the number of different types
of monsters and the number of monsters that are randomly chosen for the spawn pool of
each spawn location.
One line with n real numbers s1, s2, . . . , sn (si
j=1 sj = 100), where
si is the spawn chance in percent for the ith type in the list of monster types. Every real
number has at most six digits after the decimal point.
0 for each i, (cid:80)n
≤
≤
≤
≥
NWERC 2019 Problem G: Gnoll Hypothesis
13
1%25%39%12%23%5432124%25%0%51%0%54321NWERC 2019
Output
Output a single line containing n real numbers, the effective spawn chance in percent of each
type of monster. The ith number in your output should correspond to the ith type of monster.
Your answers should have an absolute or relative error of at most 10−6.
Sample Input 1
5 3
1 25 39 12 23
Sample Output 1
8.7 17.6 31 21.4 21.3
Sample Input 2
Sample Output 2
3 2
2.019 87.51234 10.46866
4.8355533 59.01456 36.1498867
NWERC 2019 Problem G: Gnoll Hypothesis
14
NWERC 2019
Problem H
Height Proﬁle
Time limit: 6 seconds
The cycling classic Amstel Gold Race is held annually in the nearby Dutch province of Limburg.
It features frequent short climbs giving contestants little time to recover in between. For instance
the last 42 kilometres of the race has 8 steep climbs of average length roughly 1 kilometre each.
The incline grade for each climb is given in percent. An incline grade of 100% means that for
every 1 horizontal metre travelled, you also travel 1 vertical metre upwards. An incline grade
of 0% is perfectly ﬂat. In general, an incline grade of p% has p/100 vertical metres for each
horizontal metre. Note that the incline grade can also be negative.
You know the height of the road at integer horizontal kilometres from the start of the race, and
for simplicity we model the heights as being piecewise-linear in between these points. In other
words, the incline grade is assumed to be constant between 0 and 1 km, and between 1 and 2
km, and so on. For example, in Figure H.1, the height at the horizontal distance 2.5 kilometres
is exactly 20 metres.
Figure H.1: Illustration of Sample Input 1. The incline grades of the ﬁrst 3 horizontal
3.5%.
kilometres are in order 0%, 1% and 2%. The last kilometer has an incline grade of
−
The Amstel Gold Race cannot be compared with some hilly stages of the Tour de France or the
Giro d’Italia, but you are still interested in a comparison. For each one-day race, whether it is
the Amstel Gold Race or one of the stages of the Tour de France, you would like to know the
length of the longest horizontal interval with at least a given incline grade. Actually, you would
like to know the answer for multiple incline grades.
The incline grade of a horizontal interval is measured between the two endpoints. For example,
the incline grade between kilometers 1 and 4 of the race in Figure H.1 is 2%, as 60 vertical
metres are gained in 2 kilometres. This horizontal interval is also the longest one with an incline
grade of at least 2%.
Input
The input consists of:
105, 1
n
One line with two integers n and k (2
the race in kilometres and the number of incline grades you have chosen.
One line with n + 1 integers h0, h1, . . . , hn (0
≤
route in metres i horizontal kilometres from the start.
k lines each containing a real number g (
g
≤
after the decimal point), an incline grade you care about.
100
hi
≤
≤
≤
≤
≤
−
≤
k
•
•
•
109), where hi is the height of the
100 and g has exactly one digit
50), the horizontal length of
NWERC 2019 Problem H: Height Proﬁle
15
012345678distance(km)020406080height(m)NWERC 2019
Output
For each of the k given incline grades, in the same order as in the input, output the length in
kilometres of the longest horizontal interval with at least this incline grade. If no suitable interval
exists, output “impossible”.
Your answers should have an absolute or relative error of at most 10−6.
Sample Input 1
8 2
0 0 10 30 60 45 75 65 30
2.0
3.1
Sample Input 2
2 2
0 30 30
3.0
2.0
Sample Output 1
3.000000000
impossible
Sample Output 2
1.000000000
1.500000000
NWERC 2019 Problem H: Height Proﬁle
16
NWERC 2019
Problem I
Inverted Deck
Time limit: 5 seconds
As a huge fan of the popular collectible card game Numinous Wilds: the
Elven Reign Chronicles (NWERC), you have a large collection of cards
which you carefully organise by their rarity. One day you notice that
someone has touched your collection, and that some of the cards are now
out of order. The most natural suspect, of course, is your little brother
Billy, who was absolutely 100% forbidden from playing with your cards.
After a few minutes of interrogation Billy confesses that he indeed took
a few consecutive cards from the middle of the stack, but he swears that
he put them back in exactly the same order as they were. You suspect that
Billy, being so young, may have simply mistakenly reversed the order of
the cards that he took. Now you want to check your theory and decide if
you can ﬁnd the batch of cards that Billy took to play with.
Elf by LadyofHats via Wikimedia
Commons, public domain
Is it possible to restore the order of the cards into non-decreasing order of their rarity by reversing
just one contiguous batch of cards?
Input
The input consists of:
•
•
One line containing an integer n (1
≤
One line containing n integers v1, . . . , vn (1
cards’ rarity values.
≤
n
≤
≤
106), the number of cards in your collection.
109 for all i), the current order of the
vi
Output
If the cards can be sorted by reversing exactly one contiguous subsequence of the list, then output
the 1-based start and end indices of such a subsequence. Otherwise, output “impossible”. If
there are multiple valid solutions you may output any one of them.
Sample Input 1
7
10 13 19 19 15 14 20
Sample Input 2
6
9 1 8 2 7 3
Sample Input 3
3
1 2 3
Sample Output 1
3 6
Sample Output 2
impossible
Sample Output 3
2 2
NWERC 2019 Problem I: Inverted Deck
17
This page is intentionally left blank.
NWERC 2019
Problem J
Jackdaws And Crows
Time limit: 6 seconds
Nick is a bird watcher and often visits the forum
“CrowFinders” to discuss his hobby with like-minded
people. CrowFinders has a voting system where users
can upvote or downvote comments, which increases
or decreases their score by 1. This means that each
comment can end up with any integer score (including
negative scores). Once when Nick was browsing a
heated discussion about the classiﬁcation of jackdaws
as crows, he found something very pleasing: a chain
of comments that alternated between positive and neg-
ative scores. But a few days later, he found that the
comment chain was no longer alternating. Now Nick
wants to make it alternating again.
A Clattering of Jackdaws by Dun.can on ﬂickr, cc by
A comment chain is alternating if the scores s1, s2, . . . , sn of the comments all are non-zero, and
every pair of adjacent scores si, si+1 have opposite signs. In particular, a single comment with a
non-zero score or even a comment chain without any comment is an alternating comment chain.
There are two operations Nick can do to make the comment chain alternating:
1. Create a fake account and upvote/downvote some of the comments. This increases/de-
creases their respective scores by 1. Each fake account can only upvote/downvote each
comment at most once, but it can vote on any subset of the comments. It takes c sec-
onds to create an account and use it to vote (regardless of how many comments are
upvoted/downvoted).
2. Report one speciﬁc comment to remove it from the chain. Thinking of convincing reasons
for the report takes r seconds. (Nick is an excellent arguer, so once the report is ﬁled, the
comment is guaranteed to be removed.)
Nick can apply these operations in any order, any number of times. How fast can he make the
comment chain alternating?
−
For example, consider Sample Input 1 below, where the scores in the comment chain are
8, 8, 2,
2, and it takes Nick 10 seconds to create an account and 50 seconds to ﬁle a report for
one comment. In this case it is optimal to ﬁrst create 3 fake accounts and use them to upvote the
fourth comment and downvote the third, followed by reporting the ﬁrst comment. This results in
the scores 8,
1, 1, which is an alternating chain. The time used for this is 80 seconds.
−
Input
The input consists of:
109), the number of
One line with three integers n, c, and r (1
≤
comments in the chain, the time it takes to create a fake account and the time it takes to
report one comment respectively.
One line with n integers s1, . . . , sn (
comment in the chain.
109 for all i), the current score of each
105, 1
109
c, r
≤
≤
≤
−
≤
≤
si
n
5
·
•
•
NWERC 2019 Problem J: Jackdaws And Crows
19
NWERC 2019
Output
Output the smallest time to make the comment chain alternating by applying the operations
above.
Sample Input 1
4 10 50
8 8 2 -2
Sample Input 2
6 100 33
5 -13 0 0 -12 0
Sample Output 1
80
Sample Output 2
132
NWERC 2019 Problem J: Jackdaws And Crows
20
NWERC 2019
Problem K
Kitesurﬁng
Time limit: 4 seconds
Nora the kitesurfer is taking part in a race across the Frisian islands, a very long and thin
archipelago in the north of the Netherlands. The race takes place on the water and follows a
straight line from start to ﬁnish. Any islands on the route must be jumped over – it is not allowed
to surf around them.
The length of the race is s metres and the archipelago consists of a number of non-intersecting
intervals between start and ﬁnish line. During the race, Nora can move in two different ways:
1. Nora can surf between any two points at a speed of 1 metre per second, provided there
are no islands between them.
2. Nora can jump between any two points if they are at most d metres apart and neither of
them is on an island. A jump always takes t seconds, regardless of distance covered.
While it is not possible to land on or surf across the islands, it is still allowed to visit the end
points of any island.
Figure K.1: Illustration of the two sample cases.
Your task is to ﬁnd the shortest possible time Nora can complete the race in. You may assume
that no island is more than d metres long. In other words it is always possible to ﬁnish the race.
Input
The input consists of:
•
s, d, t
109), where s is the length of the
One line with three integers s, d and t (1
≤
race in metres, d is the maximal jump distance in metres, and t is the time needed for each
jump in seconds.
One line with an integer n (0
n lines, the ith of which contains two integers (cid:96)i and ri (0 < (cid:96)i < ri < s and ri
giving the boundaries of the ith island in metres, relative to the starting point.
The islands do not touch and are given from left to right, that is ri < (cid:96)i+1 for each valid i.
500), the number of islands.
•
•
≤
−
≤
≤
≤
(cid:96)i
n
d),
Output
Output one number, the shortest possible time in seconds needed to complete the race. It can be
shown that this number is always an integer.
NWERC 2019 Problem K: Kitesurﬁng
21
1296309630NWERC 2019
Sample Input 1
Sample Output 1
9 3 4
2
2 4
7 8
11
Sample Input 2
Sample Output 2
12 5 3
3
1 3
5 7
8 11
9
NWERC 2019 Problem K: Kitesurﬁng
22
