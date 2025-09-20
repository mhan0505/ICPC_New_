BAPC 2021
The 2021 Benelux Algorithm Programming Contest
Problems
Arm Coordination
BnPC
Cangaroo
A
B
C
D Decelerating Jump
Evolutionary Excerpt
E
Fair Play
F
G
Gyrating Glyphs
H Hamiltooonian Hike
Implementation Irregularities
I
Jail or Joyride
J
K Kinking Cables
L
Lopsided Lineup
Copyright © 2021 by The BAPC 2021 jury. This work is licensed under the
Creative Commons Attribution-ShareAlike 4.0 International License.
https://creativecommons.org/licenses/by-sa/4.0/
Stick ﬁgures in the BAPC logo are licensed CC BY-NC 2.5 by xkcd.com.
https://creativecommons.org/licenses/by-nc/2.5/
Problem A: Arm Coordination
A Arm Coordination
All the cool kids in town want to become a member of the Bots
and Androids Programmer Club (BAPC). To become a member
of the club, applicants must show a feat of their skills with a
home-made robot that is programmed to perform some tricks.
Just like your older brother, you want to become a member of
the BAPC, so it’s time to lock yourself in the hobby basement
and start building some robots!
3
Time limit: 1s
Since your older brother has used up almost all of the parts for
his own projects at the BAPC, you will have to get creative
with whatever is still left. You ﬁnd a robotic arm that has only a single purpose: ﬁtting
circle-shaped objects into square-shaped holes. Not exactly what you had in mind, but it will
have to do. After all, you only have ﬁve hours left to apply for your BAPC membership.
By Sergey ‘maxuser’ Soldatov
on Shutterstock
The memory chip of the robotic arm seems to be wiped, but luckily you do know the pro-
gramming interface of its ARM processor. Firstly, the robotic arm only supports integer
coordinates. Secondly, when the arm picks up a circle-shaped object, you need to calculate
the smallest possible square that it could ﬁt the object in, after which it will autonomically
ﬁnd a suitable square-shaped hole.
Given the location of a circle-shaped object, calculate the smallest possible square which
encloses the object.
Input
The input consists of:
• One line containing two integers x and y (−109 ≤ x, y ≤ 109), the coordinates of the
center of the circle.
• One line containing one integer r (1 ≤ r ≤ 109), the radius of the circle.
Output
Output four lines, each line containing two integers, representing the x- and y-coordinates of
one of the corners of the square. The coordinates should be printed in either clockwise or
counter-clockwise order.
If there are multiple valid solutions, you may output any one of them.
Sample Input 1
-3 6
5
Sample Output 1
-10 7
-2 13
4 5
-4 -1
4
Problem A: Arm Coordination
Sample Input 2
0 0
10
Sample Output 2
-14 -2
-2 14
14 2
2 -14
Problem B: BnPC
B BnPC
5
Time limit: 2s
You are playing your favorite game, Basements and
Pigeonlike Creatures, for the umpteenth time. You
know the game pretty well, but you have never spent
enough time on it to ﬁgure out the best strategy. That
is, until now. The game consists of a certain sequence
of events, such as battling a monster or saving a cat
from a tree, and you need to complete all events to
win. Attached to each event is an attribute, such as strength, and a threshold, some positive
integer. If your attribute score matches or exceeds the threshold, you successfully complete
the event! If not, it is unfortunately game over and your total score will be zero.
CC BY-NC 2.5 by xkcd.com
If you complete all the events successfully, your score depends on how well you did during
these events.
If your attribute score matches the threshold of an event exactly, you get 0
points, barely scraping by that event. If you exceed the threshold, you get points equal to
your attribute score that was used for that event.
You are now at the ﬁnal part of the game, but ﬁrst you have some attribute points to spend
to increase your attribute scores. You know what events will happen during the ﬁnal part of
the game, so all that is left is to ﬁgure out what attributes to increase.
Input
The input consists of:
• One line containing an integer n (1 ≤ n ≤ 105) and an integer k (1 ≤ k ≤ 109), the
number of attributes and the number of attribute points you can still spend.
• n lines, each containing a distinct attribute name, and an integer s (0 ≤ s ≤ 109), the
current score you have in that attribute.
• One line containing an integer l (1 ≤ l ≤ 105), the number of events.
• l lines each describing one event, containing the name of the attribute that is used, and
an integer t (0 ≤ t ≤ 109), the threshold for this event.
Attribute names consist of upper case English letters (A-Z), and have a length between 1 and
20 characters inclusive.
Output
Output the maximum score you can get from the events.
6
Problem B: BnPC
Sample Output 1
0
Sample Output 2
31
Sample Input 1
2 3
STR 15
CON 12
2
STR 17
CON 14
Sample Input 2
3 7
JUMP 5
RUN 7
FLY 0
4
FLY 0
JUMP 6
RUN 10
RUN 8
Problem C: Cangaroo
C Cangaroo
Let us talk about the big elephant in the room1: you’ve
had a kangaroo in your room for a while now and you need
to hide it without raising suspicion, since you want to keep
if
the animal. Hiding an animal of this size is diﬃcult:
you use a lot of space, it is obvious that you are hiding
something from your friends. Hence, you want to use as
little space as possible to hide the kangaroo.
7
Time limit: 4s
When the kangaroo was placed against the wall, you took
a black and white picture of the animal. Looking around
in the house, the only tools you found to hide the kangaroo with were empty tin cans. The
dimensions of the tin cans correspond with 2 × 2 pixels in the picture and these cans cannot
overlap. So, you can make a cangaroo and if someone asks why you have cans in the shape of
a kangaroo, you simply say it is a bad joke of yours.
Pixabay License by pen\_ash on Pixabay
The position of each can has to exactly correspond to a block of 2 × 2 pixels in the picture,
and they cannot be shifted or rotated to only partially cover some pixels. Furthermore, cans
cannot ﬂoat in the air, so every can has to be supported either by the ﬂoor, which is just
below the bottom row of the picture, or by another can, for which at least one of the left and
right half must directly rest on another can. The structure does not otherwise need to be
balanced.
What is the minimum number of cans needed to hide the kangaroo?
Input
The input consists of:
• One line containing two integers n (2 ≤ n ≤ 100) and m (2 ≤ m ≤ 10), the height and
width of your room. Both n and m are even.
• n lines, each containing m characters that are either ‘.’ or ‘#’, where ‘#’ marks a
position that needs to be hidden by a can.
Output
Output the minimal number of 2 × 2 cans that is required to hide the kangaroo in the room.
1You also wanted an elephant but this did not ﬁt with the kangaroo in your room, sadly.
8
Problem C: Cangaroo
Sample Output 1
3
Sample Output 2
4
Sample Output 3
15
Sample Input 1
4 4
....
..#.
.##.
##..
Sample Input 2
4 4
#.#.
....
#...
....
Sample Input 3
14 8
........
....##..
...###..
....##..
.....#..
...####.
..#####.
.######.
.#####..
.###....
.##.....
..##....
...#....
.###....
Problem D: Decelerating Jump
D Decelerating Jump
An athlete is participating in a new sport that is the perfect
mix of hopscotch and triple jumping. For this jury sport, n
squares are laid out on the ground in a line, with equal distances
between them. The ﬁrst phase is the approach, where an athlete
sprints towards the ﬁrst square, in which they start their ﬁrst
jump. Then, they may jump on any number of other squares,
and must ﬁnally land in the last square.
9
Time limit: 3s
The jury has given a predetermined number of points to jump-
ing in each square, and the score of the athlete will be the sum
of the scores of all the squares they jump in, including the very ﬁrst and last squares.
A typical hopscotch court, the
inspiration for this new sport.
Due to the nature of this sport, once the athlete starts jumping, they can not accelerate any-
more, and the length of consecutive jumps can never increase. Naturally, it is also impossible
to reverse direction.
Given the points the jury has allocated to each square, ﬁnd the maximal possible score an
athlete can get on this event.
Input
The input consists of:
• One line with an integer n (2 ≤ n ≤ 3000), the number of squares.
• One line with n integers p1, p2, . . . , pn (−109 ≤ pi ≤ 109), the number of points the jury
awards for jumping on each of the squares.
Output
Output the maximum score that an athlete can get.
Sample Input 1
4
1 -1 1 1
Sample Input 2
4
1 1 -1 1
Sample Input 3
3
-1 1 -1
Sample Output 1
3
Sample Output 2
2
Sample Output 3
-1
10
Problem D: Decelerating Jump
Sample Input 4
3
-1 -1 -1
Sample Output 4
-2
Problem E: Evolutionary Excerpt
E Evolutionary Excerpt
Being a renowned Bacteria and Protein Collector, you
are leading research into the spread of bacteria and
virus proteins. As part of this research, public loca-
tions spread over the entire world have been swabbed
for DNA samples.
11
Time limit: 1s
The sequenced DNA samples have just come back
from the lab, and you would now like to prove your hy-
pothesis that even though the samples have been taken
in diﬀerent continents, they are still related. However,
as it turns out, they are not related. In fact, the samples are independent uniformly random
DNA sequences containing characters in “ACGT”. This means that each character in each
sequence has a probability of exactly 25% of being each of ‘A’, ‘C’, ‘G’, or ‘T’.
Some possibly related DNA fragments
Nevertheless, you would still like to convince your colleagues that the samples are related.
You decided that two pieces of DNA are related when they share at least half of their code: if
the sequences both have length n they are related when they share a common subsequence2
of length at least 1
2 n.
Given two independent uniformly random DNA sequences A and B, your task is to ﬁnd
a common subsequence to prove that they are related. You already did some analysis, and
conﬁrmed that the probability of failure is in fact less than 10−1000 per instance when n = 106.
Input
The input consists of:
• One line with an integer n, the length of the DNA sequences.
• One line with a string A consisting of n independent uniformly random characters in
“ACGT”.
• One line with a string B consisting of n independent uniformly random characters in
“ACGT”.
Your submission will be run on exactly 100 test cases, all of which will have n = 106. The
samples are smaller and for illustration only.
Each of your submissions will be run on new random test cases.
A testing tool is provided to run your submission on large random inputs. It does not verify
the correctness of your answer.
2A sequence S is a subsequence of a sequence A when S can be obtained from A by deleting some or none
of the elements of A while preserving the order of the remaining elements.
12
Output
Problem E: Evolutionary Excerpt
Output a common subsequence of length at least 1
2 n.
If there are multiple valid solutions, you may output any one of them.
Sample Input 1
20
TCCGATCGCTCTAGAACTAG
CTCACTAGCTCTTCGCCGAC
Sample Input 2
20
AGGCTTGAACGATAGACAAC
AGCTAAAGCTAGCTAGACTT
Sample Output 1
TCATGCTCTGCG
Sample Output 2
AGCTAACATAGAC
Problem F: Fair Play
F Fair Play
Together with your coworker, Larry, you are organizing the ex-
citing Billiards and Pool Competition for your coworkers in your
small company. You and Larry are usually on the same page,
and surely he will approve of your latest idea. You even bought
a nice prize for your coworkers to win and you hope that they
are as excited as you are. You want to maximise fun.
13
Time limit: 2s
It would thus be nice to try to avoid complete walkovers: that
is no fun for either player. After some thought, you think it is
good to suggest to Larry to divide the players into groups of
two. That way, you can compensate for a player’s strength by
pairing them with a weaker player. In fact, it would be perfect if every team had the exact
same strength! Before you tell Larry your plans, you decide to ﬁrst ﬁgure out whether this is
possible.
Balanced scales
(from WikiMedia Commons)
According to your model, synergy plays a negligible role in determining team strength, and
the strength of a team is simply determined by the strength of its individual members. Every
coworker has a certain skill level in both billiards and pool, as indicated by two integers.
When two coworkers are teamed up, their total skill is the sum of their individual skills. Can
you divide everyone into teams of two such that every team has the exact same skill in both
pool and billiards?
Input
The input consists of:
• A line with an integer n (2 ≤ n ≤ 105), the number of coworkers you have.
• Then follow n lines containing two integers b and p (−106 ≤ b, p ≤ 106), the skill in
billiards and pool, respectively, of each coworker.
Output
Output “possible” if it is possible to divide all coworkers into teams of two with equal skill.
Output “impossible” otherwise.
Sample Output 1
possible
Sample Input 1
6
2 1
3 0
3 0
4 2
4 2
5 1
14
Problem F: Fair Play
Sample Input 2
4
1 0
0 1
-2 0
0 -2
Sample Output 2
impossible
Problem G: Gyrating Glyphs
G Gyrating Glyphs
15
Time limit: 6s
rocking the
animated fonts.
latest breakthrough in Computer
You are
Science:
Suddenly, all of your col-
leagues’ code looks amazing, and you are ﬁnally moti-
vated to review it.
Unfortunately, due to the constant
it is hard to distinguish between the + (plus)
rotations,
and the × (multiply) operators
the other charac-
ters are still readable).
The function you are reviewing
takes as input n + 1 integers a0, a1, . . . , an and returns the
value
(all
By Wessel van Woerden
(cid:18)
. . .
(cid:16)(-)(a0 op1 a1) op2 a2
(cid:1) op3 a3
(cid:17)
. . . opn an
(cid:19)
mod 109 + 7,
where the n operators op1, op2, . . . , opn are either + or ×. For example when given input
(a0, a1, a2) = (1, 1, 2) with hidden operators (op1, op2) = (+, ×), then the function returns
((1 + 1) × 2) = 4 mod 109 + 7.
You can still execute the function a few times on some input and read the returned value.
Use this to recover the operators.
Interaction
This is an interactive problem. Your submission will be run against an interactor, which reads
the standard output of your submission and writes to the standard input of your submission.
This interaction needs to follow a speciﬁc protocol:
The interactor ﬁrst sends one line containing one integer n (1 ≤ n ≤ 4000), the number of
hidden operators.
Then, your program should make at most 275 queries to determine the operators. Each query
is made by printing one line of the form “? a0 a1 . . . an” (0 ≤ ai < 109 + 7). The interactor
will respond by printing one line with an integer, the value of
(cid:18)
. . .
(cid:16)(-)(a0 op1 a1) op2 a2
(cid:1) op3 a3
(cid:17)
. . . opn an
(cid:19)
mod 109 + 7.
Make sure you ﬂush the buﬀer after each write.
When you have determined the operators, print a single line of the form “! s”, where s is a
string consisting of exactly n characters, which are all “+” (plus) or “x” (multiply)3. The ith
character of this string should be opi. This line does not count as one of your queries.
Using more than 275 queries will result in a wrong answer verdict.
A testing tool is provided to help you develop your solution.
3This is the lowercase letter “x”, not the Unicode “×” symbol.
abcdefghijklmnopqrstuvwxyz+×!?16
Read
2
4
6
Read
10
5
6224
640750
Problem G: Gyrating Glyphs
Sample Interaction 1
Write
? 1 1 2
? 1 1 3
! +x
Sample Interaction 2
Write
? 1 1 1 1 1 1 1 1 1 1 1
? 0 4 2 4 2 4 2 4 2 4 2
? 1 2 3 4 5 6 7 8 9 10 11
! ++xxx+x+xx
Problem H: Hamiltooonian Hike
H Hamiltooonian Hike
Alice loves hiking. She often travels through forests and
over mountains for several days, bringing only a backpack.
For next year’s summer, she decided to travel to a beautiful
area which contains a large number of cabins: places where
hikers can lay down a sleeping bag and stay for the night.
These cabins are connected by hiking trails, paths along
the scenery in the area which lead to a next cabin.
17
Time limit: 2s
Alice’s plan is to perform a multi-day hike. Every day, she
will walk along the trails to a new cabin to spend the night.
She can walk up to three trails in one day—walking four trails is too exhausting. In order
to experience as much of the cabins as possible, Alice has decided that she wants to sleep in
every cabin at least once. However, the summer has a limited number of days: she does not
have the time to visit a cabin multiple times.
Alice, backpacking in the mountains.
Alice has noticed that this requires careful planning of her hike and wonders how to ﬁnd
such a route. Determine which cabin Alice should walk to for every day. Figure H.1 shows a
possible route for the second sample case.
Input
The input consists of:
• One line containing two integers n (2 ≤ n ≤ 2 · 105) and m (1 ≤ m ≤ 2 · 105), the
number of cabins and hiking trails.
• m lines each containing two integers x, y (1 ≤ x, y ≤ n, x 6= y), indicating that there is
a hiking trail between cabins x and y.
It is guaranteed that every cabin is reachable from every other cabin. There is at most one
hiking trail between any two cabins.
Output
Output the order in which Alice should visit the n cabins.
You do not need to minimize the total number of hiking trails.
If there are multiple valid solutions, you may output any one of them.
Sample Input 1
4 3
1 2
1 3
1 4
Sample Output 1
2 1 3 4
18
Problem H: Hamiltooonian Hike
Figure H.1: The input and a possible route (dashed red arrows) for the second sample case.
Sample Output 2
1 4 2 5 7 6 3
Sample Input 2
7 8
1 2
1 7
2 3
2 4
3 4
4 5
5 6
5 7
12345671234567Problem I: Implementation Irregularities
I
Implementation Irregularities
Impressed by the performance of the top teams at
the recent BAPC preliminaries, you started to won-
der whether teams were allowed to use one or multiple
computers to implement their solutions.
Instead of unnecessarily bothering the organization
with more questions, you will ﬁgure this out by your-
self. Being a jury member, you already have estimates
for the computer time required to solve each problem.
Using this information, and the time in the contest at
which the top team solved each of their solved prob-
lems, compute the minimal number of computers used
by the team.
19
Time limit: 1s
Scoreboard of the BAPC 2021 preliminaries
The team may work on multiple problems before getting any one of them accepted. Further-
more, the contestants are great multitaskers and can work on a single problem using multiple
computers at the same time, but each computer can only be used for one problem at a time.
Input
The input consists of:
• One line containing an integer n (1 ≤ n ≤ 105), the number of problems in the contest.
• One line containing n integers t1, t2, . . . , tn (1 ≤ ti ≤ 104), the computer time required
to solve problem i.
• One line containing n integers s1, s2, . . . , sn (1 ≤ si ≤ 109 or si = −1), the time at
which problem i was solved, or −1 if it was not solved.
It is guaranteed that the team solved at least one problem.
Output
Output the minimum number of computers used by the team.
Sample Input 1
11
50 8 10 6 300 5 6 3 18 5 12
117 23 63 6 -1 48 80 42 37 13 131
Sample Output 1
1
20
Problem I: Implementation Irregularities
Sample Input 2
1
10
3
Sample Input 3
2
2 4
3 3
Sample Input 4
2
4 6
10 10
Sample Output 2
4
Sample Output 3
2
Sample Output 4
1
Problem J: Jail or Joyride
J Jail or Joyride
A group of teenagers has stolen a fast sports car for a Saturday
night joyride. The local police department has only one car
available to catch the teenagers red handed and put them in a
youth detention center.
21
Time limit: 4s
The city consists of a set of junctions and bidirectional roads,
each of a certain length. The teenagers stay at a certain junction
until just before the police car arrives at this junction. At
that moment, the teenagers want to get to a junction as far
as possible from their current location, without using the road
the police car is on. They quickly look at a map to determine
all junctions within the city which are reachable without using
the road with the police car. Then the teenagers determine the distance to each of these
junctions using their satnav system and randomly pick one of the furthest located junctions.
Note that the satnav system does not know about the location of the police car, and will
not take it into account when computing the distance. The sports car then drives instantly
to that junction using any route which does not pass by the police car, while the police is
left behind dumbfounded. The youngsters will wait there until the police car makes a new
approach. The only way for the police to catch the teenagers is by approaching them while
they are in a dead end (a junction with only one incoming road). Figure J.1 shows how the
police can capture the teenagers in the ﬁrst sample case.
Generated using
imgflip.com/memegenerator
/Left-Exit-12-Off-Ramp
Since time is precious for the police, they need you to ﬁnd out if it is possible to catch the
joyriders with absolute certainty. And if so, what is the minimal distance they need to drive
to be guaranteed to catch the youngsters, assuming the police uses an optimal strategy?
Input
The input consists of:
• One line containing four integers: n (2 ≤ n ≤ 300), the number of junctions, m (1 ≤
), the number of roads, p (1 ≤ p ≤ n) the initial position of the police car,
m ≤ n(n−1)
and t (1 ≤ t ≤ n, t 6= p) the initial position of the group of teenagers.
2
• Then follow m lines, each containing three integers a, b and ‘ (1 ≤ a, b ≤ n, a 6= b, and
1 ≤ ‘ ≤ 109), indicating a road between junctions a and b with a length of ‘.
There is at most one road between every pair of junctions and you can reach any junction
from any other junction by making use of the roads.
Output
If it is possible to catch the teenagers with absolute certainty, output the minimal distance
that the police car needs to cover to achieve this. Otherwise, output “impossible”.
22
Problem J: Jail or Joyride
Figure J.1: Possible movements of the police (P) and teenagers (T) in the ﬁrst sample case. The
movement of the police (solid blue arrows) takes time according to the length of the edges, while the
movement of the teenagers (dashed red arrows) is instant.
Sample Input 1
5 5 1 2
1 2 2
2 3 2
3 4 3
4 5 1
2 5 2
Sample Input 2
5 5 1 3
1 2 2
2 3 2
3 4 3
4 5 1
2 5 2
Sample Output 1
10
Sample Output 2
impossible
1234522312PTX1234522312PT1234522312PTProblem K: Kinking Cables
K Kinking Cables
23
Time limit: 1s
You need to lay a cable to connect two computers with each
other. This cable however has a very speciﬁc length and you
need to use exactly the full length of the cable. Moreover, the
cable cannot intersect itself and one part of the cable cannot be
too close to another part. Can you connect the two computers
with each other using the full length of the cable?
The two computers are standing in an n × m rectangular two-
dimensional room. Computer 1 is always positioned at (0, 0)
(the upper left corner) and Computer 2 at (n, m) (the lower
right corner). The cable is speciﬁed by a sequence of marked points p1, p2, . . . , ps. The path
of the cable is then obtained by connecting the consecutive points of this sequence with
(straight) line segments. The cable path should satisfy the following constraints:
CC BY-SA 2.0 by Martin Abegglen
on https://flic.kr/p/7AUF3h
• None of the line segments within the cable path should intersect.
• The marked points of the path should not be too close to each other: given a point
pi there should be no other marked points strictly within a radius of 1 of pi, except
possibly pi−1 and pi+1 (the two consecutive points).
• The path should always start at (0, 0) and end at (n, m).
• All points should lie somewhere in the n × m room.
Input
The input consists of:
• One line with two integers n and m (2 ≤ n, m ≤ 100), the width and height of the room.
• One line with a ﬂoating-point number ‘ (
√
n2 + m2 ≤ ‘ ≤ n · m), the length that the
cable should have.
Output
Output the number of points k (2 ≤ k ≤ 500) that the cable path contains, followed by the k
points of the path, in their respective order. Each point consists of two ﬂoating-point numbers
x and y (0 ≤ x, y ≤ 100), the x- and y-coordinates of this point in the path.
The total length of the path should be exactly ‘, up to a relative or absolute error of 10−6.
If there are multiple valid solutions, you may output any one of them.
24
Problem K: Kinking Cables
Sample Input 1
3 4
5.0
Sample Input 2
3 4
7.0
Sample Input 3
5 5
11.5
Sample Output 1
2
0 0
3 4
Sample Output 2
3
0 0
3 0
3 4
Sample Output 3
7
0 0
2 0
2 1.75
4 1.75
4 1
5 1
5 5
Problem L: Lopsided Lineup
L Lopsided Lineup
Together with your coworker, Sergey, you are organizing the
exciting Billiards and Pool Competition for your coworkers in
your small company. However, communication has not been
great between you two. You are not sure you and Sergey think
alike, but as far as you are concerned, this would be a great
opportunity to do some team building. The actual prizes are
meaningless, but there is possibly a lot to be gained from this
in team bonding. You want to maximise result.
25
Time limit: 2s
You start reading some pseudo-scientiﬁc books on team man-
agement, and after some research, you conclude that there are
two good ways of team bonding: people feel more connected after either a triumphant victory
or a crushing defeat. This gives you a great idea: if you divide your coworkers into two groups
that are as far apart in skill level as possible, both teams will experience improved bonding!
You therefore think it is optimal to try to make the teams as unbalanced as possible. Make
sure, however, that the teams are of equal size.
Unbalanced scales
(from WikiMedia Commons)
With a bit of work you come up with a nice model for the strength of a team. You think team
strength is mainly determined by how well two players play together, whether they encourage
one another and complement each other’s weaknesses. Whenever two players i and j are in
the same team, they increase the team score by an integer ci,j. The total score of a team is
thus equal to the sum of ci,j, over all unordered pairs of players i and j in the team.
Input
The input consists of:
• One line with an even integer n (2 ≤ n ≤ 1000), the total number of players.
• n lines, the ith of which contains n integers ci,1, ci,2, . . . , ci,n (−106 ≤ ci,j ≤ 106).
For any i and j, it is guaranteed that ci,i = 0 and ci,j = cj,i.
Output
Output the maximum possible diﬀerence in strength between two teams of equal size.
Sample Output 1
0
Sample Input 1
6
0 4 -6 2 3 -3
4 0 2 -6 0 0
-6 2 0 0 2 2
2 -6 0 0 -1 5
3 0 2 -1 0 -4
-3 0 2 5 -4 0
26
Problem L: Lopsided Lineup
Sample Input 2
4
0 1 2 2
1 0 8 -3
2 8 0 5
2 -3 5 0
Sample Output 2
6
# 