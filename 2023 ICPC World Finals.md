Problem A
Riddle of the Sphinx
Time limit: 2 seconds
One of the most remarkable landmarks in Egypt is the Great
Sphinx of Giza, a statue depicting a mythical creature with the
head of a human, the body of a lion, and the wings of an eagle.
Sphinxes were regarded as guardians in Egyptian and Greek
mythologies. Probably the most famous sphinx is the one who
guarded the Greek city of Thebes. According to myths, when
Oedipus tried to enter the city, the sphinx gave him the follow-
ing riddle: “Which creature has one voice, but has four feet in
the morning, two feet in the afternoon, and three feet at night?”
As you might have heard, Oedipus correctly answered, “Man
— who crawls on all fours as a baby, then walks on two feet as
an adult, and then uses a walking stick in old age.”
In this problem, you meet a different sphinx who gives you
a somewhat reversed riddle: “How many legs do an axex, a
basilisk, and a centaur have?” While you recognize these as
creatures from Egyptian and Greek mythology, you have no
clue how many legs each has (except that it is a nonnegative
integer). The sphinx sternly instructs you to not touch anything
so you are unable to search for the answer on your phone.
However, the sphinx allows you to ask her ﬁve questions. In
each question you can ask the sphinx how many legs some num-
ber of these creatures have in total. For instance, you could ask,
“How many legs do three basilisks and one axex have in to-
tal?” or “How many legs do ﬁve centaurs have?” Seems easy
enough, you think, but then you remember that sphinxes are
tricky creatures: one of the sphinx’s ﬁve answers might be an
outright lie, and you do not know which one.
Oedipus and the Sphinx by Gustave Moreau, 1864, public domain
Write a program to talk to the sphinx, ask the ﬁve questions, and solve the riddle.
Interaction
There are exactly ﬁve rounds of questions. In each question round, you must ﬁrst write a line containing
three space-separated integers a, b, and c (0 ≤ a, b, c ≤ 10), representing the question “How many legs
do a axex, b basilisks, and c centaurs have in total?” After the question is asked, an input line containing
a single integer r (0 ≤ r ≤ 105) is available on standard input, giving the sphinx’s answer to your
question.
After the ﬁve rounds of questions, output a line containing three space-separated nonnegative integers
(cid:96)a, (cid:96)b, and (cid:96)c, indicating the number of legs of an axex, a basilisk, and a centaur, respectively.
47th ICPC World Championship Problem A: Riddle of the Sphinx © ICPC Foundation
1
47th AnnualICPC WorldChampionshiphosted byAASTMTWorld Finals | ICPC 2023 Luxor Read
Sample Interaction 1
Write
12
13
24
4
8
Read
2023
0
42
2024
0
1 1 1
1 1 1
5 0 1
1 0 0
1 1 0
4 4 4
Sample Interaction 2
Write
4 4 4
1 0 0
0 1 0
0 0 1
0 0 0
0 42 2024
47th ICPC World Championship Problem A: Riddle of the Sphinx © ICPC Foundation
2
47th AnnualICPC WorldChampionshiphosted byAASTMTWorld Finals | ICPC 2023 Luxor
Problem B
Schedule
Time limit: 2 seconds
The Institute for Creative Product Combinations (ICPC) tries to ﬁnd unusual and innovative ways to
unite seemingly unrelated products or technologies, opening up new markets and creating new jobs. (For
instance, their most recent success was the “hairbachi,” a hair-dryer with a hibachi grill top attachment
for preparing on-the-go hot meals.) The company employs n teams of size 2 to research individual
products, then members of the different teams get together to explore ways of combining products.
During the pandemic, the ICPC management organized everyone’s schedule in such a way that there
were never more than n people in the ofﬁce at the same time, and things ran so smoothly that they
continued the process once things began to return to normal. Here is the scheme they used. Label the
teams with integers 1 through n and the two people on the ith team as (i, 1) and (i, 2) for each i from 1
to n. Each week, exactly one person from each team is allowed in the ofﬁce, while the other has to stay
away. The employees (i, 1) and (i, 2) know each other well and collaborate productively regardless of
being isolated from each other, so members of the same team do not need to meet in person in the ofﬁce.
However, isolation between members from different teams is still a concern.
Each pair of teams i and j for i (cid:54)= j has to collaborate occasionally. For a given number w of weeks and
for ﬁxed team members (i, a) and (j, b), let w1 < w2 < . . . < wk be the weeks in which these two team
members meet in the ofﬁce. The isolation of those two people is the maximum of
{w1, w2 − w1, w3 − w2, . . . , wk − wk−1, w + 1 − wk},
or inﬁnity if those two people never meet. The isolation of the whole company is the maximum isolation
across all choices of i, j, a, and b.
You have been tasked to ﬁnd a weekly schedule that minimizes the isolation of the whole company over
a given number w of weeks.
Input
The input consists of a single line containing two integers n (2 ≤ n ≤ 104) and w (1 ≤ w ≤ 52), where
n is the number of teams and w is the number of weeks that need to be scheduled.
Output
Output a line containing either an integer representing the minimum isolation achievable for n teams
or the word infinity if no schedule guarantees that every pair of individuals on different teams
can meet. If the isolation is ﬁnite, it is followed by w lines representing a schedule that achieves this
isolation. The jth line of the schedule is a string of length n containing only the symbols 1 and 2, where
the ith symbol indicates which of the two members from team i comes into the ofﬁce on week j.
47th ICPC World Championship Problem B: Schedule © ICPC Foundation
3
47th AnnualICPC WorldChampionshiphosted byAASTMTWorld Finals | ICPC 2023 Luxor Sample Input 1
2 6
Sample Output 1
4
11
12
21
22
11
12
Sample Input 2
2 1
Sample Output 2
infinity
47th ICPC World Championship Problem B: Schedule © ICPC Foundation
4
47th AnnualICPC WorldChampionshiphosted byAASTMTWorld Finals | ICPC 2023 Luxor 
Problem C
Three Kinds of Dice
Time limit: 1 second
See how they roll! According to a famous story, Warren Buffett
once challenged Bill Gates to a simple game of dice. He had three
dice; the ﬁrst player could examine them and choose one of the
three. The second player would then choose one of the remaining
dice, and both players would roll their dice against each other,
aiming for the highest numbers. Warren offered to let Bill go
ﬁrst, but this made Bill suspicious so he opted to go second. It
turned out to be a wise choice: these were intransitive dice. The
ﬁrst die had an advantage when rolling against the second, the
second had an advantage when rolling against the third, but the
ﬁrst did not have an advantage when rolling against the third!
Image from rawpixel, CC0
To formalize this: deﬁne a “die” as any shape with at least one face such that each face shows a positive
integer. When a die is rolled, one of its faces is selected uniformly at random. When two dice roll against
each other, the die whose selected face shows a higher number earns 1 point; if both numbers are equal,
each die earns 1
2 points. For dice D and D(cid:48), deﬁne score(D, D(cid:48)) as the expected number of points D
earns from a single roll against D(cid:48). If score(D, D(cid:48)) > 1
2 , we say that D has an advantage over D(cid:48); if
score(D, D(cid:48)) = 1
2 , the two dice are tied. For example, if D is the ﬁrst die in the sample input and D(cid:48) is
the second, score(D, D(cid:48)) = 4
9 , so D(cid:48) has an advantage over D.
9 and score(D(cid:48), D) = 5
Given two dice D1 and D2 such that D1 has an advantage over D2, you want a third die D3 that
forms an intransitive trio with the other two. Among all D3 that have an advantage over or tie with
D1, compute the lowest possible score(D3, D2). If this is less than 1
2 , you can make an intransitive
trio! Similarly, among all D3 such that D2 has an advantage over or ties with D3, compute the highest
possible score(D3, D1).
Input
The input contains two lines, each describing one die. One of the dice (the ﬁrst or the second) has an
advantage over the other. The die with the advantage is D1 and the other is D2.
The ﬁrst integer on a line gives n (1 ≤ n ≤ 105), the number of faces on the die. Then follow n integers
fi (1 ≤ fi ≤ 109 for each 1 ≤ i ≤ n), giving the integer on each face.
Output
Output one line containing the lowest score(D3, D2) and the highest score(D3, D1) under the above
conditions. The two scores do not need to use the same die D3. Your answer should have an absolute
error of at most 10−6.
Sample Input 1
6 1 1 6 6 8 8
3 2 4 9
Sample Output 1
0.291666667 0.750000000
47th ICPC World Championship Problem C: Three Kinds of Dice © ICPC Foundation
5
47th AnnualICPC WorldChampionshiphosted byAASTMTWorld Finals | ICPC 2023 Luxor Sample Input 2
4 9 3 7 5
3 4 2 3
Sample Output 2
0.500000000 0.500000000
47th ICPC World Championship Problem C: Three Kinds of Dice © ICPC Foundation
6
47th AnnualICPC WorldChampionshiphosted byAASTMTWorld Finals | ICPC 2023 Luxor 
Problem D
Carl’s Vacation
Time limit: 1 second
Carl the ant is back! After traversing meandering paths (Problem A, 2004 World Finals) and wandering
over octahedrons (Problem C, 2009 World Finals) it is time for a little vacation — time to see the sights!
And where better to see the sights than at the tips of tall structures like, say, pyramids!! And where
better to see tall pyramids but Egypt!!! (This is so exciting!!!!!)
After taking in the view from the tip of one pyramid, Carl would like to go to the tip of another. Since
ants do not do particularly well in the hot sun, he wants to ﬁnd the minimum distance to travel between
the tips of these two pyramids, assuming he can only walk on the surfaces of the pyramids and the plane
which the pyramids sit upon. The pyramids are, geometrically, right square pyramids, meaning the apex
of the pyramid lies directly above the center of a square base.
Figure D.1: Illustration of two pyramids corresponding to Sample Input 1. The black line
shows the shortest path between their apexes.
Input
The ﬁrst line of input contains ﬁve integers x1, y1, x2, y2, h where x1, y1, x2, y2 (−105 ≤ x1, x2, y1, y2 ≤
105 and (x1, y1) (cid:54)= (x2, y2)) deﬁne an edge of the ﬁrst pyramid, with the body of the pyramid lying to
the left of the directed vector from (x1, y1) to (x2, y2), and h (1 ≤ h ≤ 105) is the height of the pyramid.
The second line of input describes the second pyramid in the same format. The intersection of the bases
of the two pyramids has 0 area.
Output
Output the minimum distance Carl travels between the tips of the two pyramids. Your answer should
have an absolute or relative error of at most 10−6.
47th ICPC World Championship Problem D: Carl’s Vacation © ICPC Foundation
7
47th AnnualICPC WorldChampionshiphosted byAASTMTWorld Finals | ICPC 2023 Luxor -1001020304001020304050Sample Input 1
0 0 10 0 4
9 18 34 26 42
Sample Output 1
60.866649532
47th ICPC World Championship Problem D: Carl’s Vacation © ICPC Foundation
8
47th AnnualICPC WorldChampionshiphosted byAASTMTWorld Finals | ICPC 2023 Luxor 
Problem E
A Recurring Problem
Time limit: 20 seconds
You have a very big problem! You love recurrence relations, perhaps a bit too much. In particular,
you are a fan of positive linear recurrence relations (PLRR), which can be deﬁned as follows. First, you
choose the order k of the relation. Then you choose coefﬁcients c1, c2, . . . , ck, and the ﬁrst k elements of
a sequence a1, a2, . . . , ak. The relation is called “positive” if all of these numbers are positive integers.
The rest of the sequence can then be generated indeﬁnitely using the formula
ai+k = c1 · ai + c2 · ai+1 + · · · + ck · ai+k−1
for
i ≥ 1.
The Fibonacci sequence is the most famous recurrence of this form, but there are many others.
In fact, yesterday, in a ﬁt of mad mathematical inspiration, you wrote down all possible ways of choosing
a positive linear recurrence relation, and each associated inﬁnite sequence, on some index cards, one per
card. (You have a lot of index cards; you buy in bulk.) It has all been a bit of a blur. But when you
woke up today, you realized that you do not have a good way to order or count the PLRRs. You tried
just sorting the sequences lexicographically, but there are too many that start with “1” — you will never
make it to the later ones.
Fortunately, inspiration struck again! You realized that you can instead order the PLRRs lexicographi-
cally by the generated part of the sequence only (that is, the part of the sequence starting after the initial
k values). Ties are broken by lexicographic order of the coefﬁcients. For example k = 1, c1 = 2, a1 = 2
comes before k = 2, (c1, c2) = (2, 1), (a1, a2) = (1, 2), even though the continuation of the sequence is
the same for both. This allows you to properly index your cards, starting from 1, with every card being
assigned a number.
Given the number on a card, describe the sequence on it!
Input
The input consists of a single line with an integer n (1 ≤ n ≤ 109), the index of the desired PLRR.
Output
Output four lines detailing the desired recurrence relation. The ﬁrst line contains its order k. The second
line contains the k coefﬁcients c1, . . . , ck. The third line contains the k starting values a1, . . . , ak. The
fourth line contains the ﬁrst 10 of the generated values.
Sample Input 1
3
Sample Output 1
2
1 1
1 1
2 3 5 8 13 21 34 55 89 144
47th ICPC World Championship Problem E: A Recurring Problem © ICPC Foundation
9
47th AnnualICPC WorldChampionshiphosted byAASTMTWorld Finals | ICPC 2023 Luxor Sample Input 2
1235
Sample Output 2
4
1 1 3 1
3 2 1 1
9 15 44 99 255 611 1519 3706 9129 22377
47th ICPC World Championship Problem E: A Recurring Problem © ICPC Foundation
10
47th AnnualICPC WorldChampionshiphosted byAASTMTWorld Finals | ICPC 2023 Luxor 
Problem F
Tilting Tiles
Time limit: 3 seconds
You found a weird puzzle in a box with old toys in your attic. The puzzle forms a rectangular grid board
made of h × w square cells. Some cells in that grid have a colored tile placed on them, as shown in
Figure F.1.
Figure F.1: Color tiles correspond to the starting arrangement in Sample Input 1.
You are not yet sure what the exact goal of this puzzle is, but you started examining possible ways
of rearranging the tiles. Their arrangement can be manipulated by tilting the grid in one of the four
cardinal directions: to your left, to your right, towards you, or away from you. Tilting causes all the tiles
to slide in the respective direction until they are blocked either by the boundary or by another tile. Given
a starting and ending arrangement, determine whether there exists some sequence of tilts that transforms
the former into the latter. Figure F.2 illustrates tilting of the puzzle shown in Sample Input 1.
tilt
towards
you
=⇒
tilt
right
=⇒
tilt
away
from you
=⇒
Figure F.2: Solution to Sample Input 1.
tilt
left
=⇒
Input
The ﬁrst line of input contains two integers h and w (1 ≤ h, w ≤ 500) representing the height and width
of the grid. Then follow h lines giving the starting arrangement from the top row to the bottom row.
Each of these lines contains a string of length w describing cells on the row from left to right. If a cell is
empty, the corresponding character is a dot (.). If there is a tile, the color of that tile is given, denoted
by a lowercase letter (a-z). Different letters represent different colors, and tiles of the same color cannot
be distinguished.
After the starting arrangement, there is one empty line and then follows a description of the ending
arrangement, consisting of h lines in the same format as for the starting arrangement.
47th ICPC World Championship Problem F: Tilting Tiles © ICPC Foundation
11
47th AnnualICPC WorldChampionshiphosted byAASTMTWorld Finals | ICPC 2023 Luxor yygbrrrbyygbrrrbyygbrrrbyygbrrrbyyrbgrrbOutput
Output yes if a sequence of tilts exists that transforms the starting arrangement to the ending arrange-
ment, and no otherwise.
Sample Output 1
yes
Sample Output 2
no
Sample Output 3
no
Sample Input 1
4 4
.r..
rgyb
.b..
.yr.
yrbr
..yr
...g
...b
Sample Input 2
1 7
....x..
..x....
Sample Input 3
4 3
yr.
..b
ry.
b..
...
..b
.ry
byb
47th ICPC World Championship Problem F: Tilting Tiles © ICPC Foundation
12
47th AnnualICPC WorldChampionshiphosted byAASTMTWorld Finals | ICPC 2023 Luxor 
Problem G
Turning Red
Time limit: 3 seconds
Mei’s parents have spent the last year remodeling their house, but their lighting system is quite complex!
Each room in the house has an LED light, which can be set to red, green, or blue, as seen in Figure G.1.
Figure G.1: The initial state of the lights in Sample Input 1. Buttons and wires not shown.
Throughout the house are various buttons which are each connected to one or more lights. When a
button is pressed, any red lights connected to that button become green, any green lights connected to
that button become blue, and any blue lights connected to that button become red. Each button can be
pressed multiple times. Because the house was built prior to the invention of crossbar wiring, each light
is controlled by at most two buttons.
Mei’s favorite color is red, so she wants to turn all of the lights red. Her parents, fearing the buttons will
wear out, have asked her to minimize the total number of button presses.
Input
The ﬁrst line of input contains two positive integers l and b, where l (1 ≤ l ≤ 2 · 105) is the number of
lights and b (0 ≤ b ≤ 2 · l) is the number of buttons. The second line of input is a string of l characters,
all either R, G, or B, where the ith character is the initial color of the ith light. The next b lines describe
the buttons. Each of these lines begins with an integer k (1 ≤ k ≤ l), the number of lights controlled by
this button. Then k distinct integers follow, the lights controlled by this button. The lights are indexed
from 1 to l, inclusive. Each light appears at most twice across all buttons.
Output
Output the minimum number of button presses Mei needs to turn all the lights red. If it is impossible for
Mei to turn all of the lights red, output impossible.
Sample Output 1
8
Sample Input 1
8 6
GBRBRRRG
2 1 4
1 2
4 4 5 6 7
3 5 6 7
1 8
1 8
47th ICPC World Championship Problem G: Turning Red © ICPC Foundation
13
47th AnnualICPC WorldChampionshiphosted byAASTMTWorld Finals | ICPC 2023 Luxor GBRBRRRGSample Input 2
4 3
RGBR
2 1 2
2 2 3
2 3 4
Sample Input 3
4 4
GBRG
2 1 2
2 2 3
2 3 4
1 4
Sample Input 4
3 3
RGB
1 1
1 2
1 3
Sample Output 2
impossible
Sample Output 3
6
Sample Output 4
3
47th ICPC World Championship Problem G: Turning Red © ICPC Foundation
14
47th AnnualICPC WorldChampionshiphosted byAASTMTWorld Finals | ICPC 2023 Luxor 
Problem H
Jet Lag
Time limit: 2 seconds
The ICPC World Finals are here and they are packed full of activities you want to attend — speeches,
presentations, fun events, not to mention the contest itself. There is only one problem: when are you
going to sleep?
When you fall asleep, you always set a timer because otherwise you would be able to sleep forever.
Using the timer, you can choose to sleep for any positive integer amount of minutes. After sleeping for
k minutes, you will be rested for another k minutes (and so you will not be able to fall asleep again);
and then you will be able to function for a third k minutes (so you can stay awake, but you can also go
to sleep if you want to).
You know the times of all the activities at the Finals; you should plan your sleep schedule to not miss
any part of any event. Just before the Finals start (at minute 0), you will arrive in your hotel room after
a long journey and you will need to sleep immediately.
Input
The ﬁrst line of input contains a positive integer n (1 ≤ n ≤ 200 000), the number of activities planned
for the Finals.
The ith of the remaining n lines contains two positive integers bi and ei (bi < ei, ei ≤ bi+1, 0 ≤ b1,
en ≤ 1010), the beginning and end time of the activity, counted in minutes from the beginning of the
Finals.
Output
If it is possible to ﬁnd a sleep schedule that allows you to participate in all planned activities in their
entirety, then output such a schedule in the format described below. Otherwise, output impossible.
A sleep schedule is speciﬁed by a line containing the number p (1 ≤ p ≤ 106) of sleep periods, followed
by p lines. The ith of these lines contains two integers si and ti — the beginning and end time of the ith
sleep period, counted in minutes from the beginning of the Finals. Note that you should not output any
sleep period after the last activity.
The sleep periods must satisfy 0 = s1 < t1 < s2 < t2 < . . . < tp ≤ bn as well as the condition
described in the statement that does not allow you to fall asleep for some time after a sleep period. You
may fall asleep immediately after an activity (so it may be that si = ej) and you may wake up just before
an activity (so it may be that ti = bj).
If there are multiple valid sleep schedules, any one will be accepted. It can be shown that if there is a
valid sleep schedule, then there is also one with at most 106 sleep periods.
47th ICPC World Championship Problem H: Jet Lag © ICPC Foundation
15
47th AnnualICPC WorldChampionshiphosted byAASTMTWorld Finals | ICPC 2023 Luxor Sample Input 1
Sample Output 1
3
30 45
60 90
120 180
Sample Input 2
1
0 60
2
0 30
90 120
Sample Output 2
impossible
Sample Input 3
Sample Output 3
7
31 32
35 41
48 55
69 91
1000 2022
2022 2023
2994 4096
5
0 5
10 28
56 68
92 900
2025 2900
47th ICPC World Championship Problem H: Jet Lag © ICPC Foundation
16
47th AnnualICPC WorldChampionshiphosted byAASTMTWorld Finals | ICPC 2023 Luxor 
Problem I
Waterworld
Time limit: 3 seconds
Thousands of planets outside the Solar System have been discovered in recent years. An important factor
for potential life support is the availability of liquid water. Detecting water on faraway planets is not easy.
For rotating planets, a brand-new technology using relativistic quantum-polarized spectroscopy can help.
It works as follows (this is a simpliﬁed description as only three people on this planet understand how it
really works).
Assume the telescope shows the planet such that its rotating
axis is vertical and its equator is horizontal. Only the vertical
line at the center of the image (the line that covers the rotating
axis) is analyzed, because it provides the highest resolution of
the planet’s surface.
The analysis proceeds in steps of d degrees. In one step, data is
aggregated while the planet rotates by d degrees, so each step
gives information about a slice of d degrees of the planet’s
surface. The image is split into n segments of equal height,
which are analyzed separately. So the slice of d degrees is
partitioned into n areas A1, . . . , An. For each area Ai, image
analysis produces a number that gives the percentage of Ai
covered by water. The areas Ai for one step are highlighted in
the diagram on the right.
You may assume the planet’s surface is a sphere. This means each area A2, . . . , An−1 is a spherical
quadrilateral: it has four vertices, two sides parallel to the equator (that is, in planes parallel to the
equator’s plane) and two sides on great circles through the planet’s poles, where the great circles are d
degrees apart. At either pole, two of the four vertices collapse into the pole, so A1 and An are spherical
triangles with only one side parallel to the equator. Due to the curvature of the surface, sides that are
parallel to the equator are longer if they are closer to the equator, while sides on great circles are longer
if they are closer to the poles.
The above process is repeated for the next d degrees of rotation, and so on, a total number of m times,
until the whole surface of the planet has been covered (that is, md = 360 degrees). Your task is to
compute the percentage of the planet’s surface covered by water from the given data.
Input
The ﬁrst line of input contains the two integers n and m (2 ≤ n, m ≤ 1000). Each of the following n
lines contains m integers ai,j (0 ≤ ai,j ≤ 100 for 1 ≤ i ≤ n and 1 ≤ j ≤ m). Each column of this
matrix describes the measurements for a single step, that is, a rotation by d degrees. The number ai,j is
the percentage of area Ai that is covered by water in the jth step.
Output
Output the percentage of the planet’s surface covered by water. Your answer should have an absolute
error of at most 10−6.
47th ICPC World Championship Problem I: Waterworld © ICPC Foundation
17
47th AnnualICPC WorldChampionshiphosted byAASTMTWorld Finals | ICPC 2023 Luxor Sample Input 1
3 7
63 61 55 54 77 87 89
73 60 38 5 16 56 91
75 43 11 3 16 20 95
Sample Input 2
4 3
10 10 10
10 10 10
10 10 10
10 10 10
Sample Output 1
51.809523810
Sample Output 2
10.000000000
47th ICPC World Championship Problem I: Waterworld © ICPC Foundation
18
47th AnnualICPC WorldChampionshiphosted byAASTMTWorld Finals | ICPC 2023 Luxor 
Problem J
Bridging the Gap
Time limit: 4 seconds
A group of walkers arrives at a river in the night. They
want to cross a bridge, which can hold a limited number
of walkers at a time. The walkers have just one torch,
which needs to be used when crossing the bridge. Each
walker takes a certain time to cross; a group crossing
together must walk at the slowest walker’s pace. What
is the shortest time it takes for all walkers to cross the
bridge?
For example, Sample Input 1 assumes the bridge can
hold 2 walkers at a time and there are 4 walkers with
crossing times 1 minute, 2 minutes, 5 minutes and 10
minutes, respectively. The shortest time of 17 minutes
can be achieved by the following sequence of crossings.
First, the two fastest walkers cross in 2 minutes. Second, the fastest walker crosses back in 1 minute.
Third, the two slowest walkers cross in 10 minutes. Fourth, the second-fastest walker crosses back in 2
minutes. Fifth, the two fastest walkers cross in 2 minutes.
A bridge with low capacity
Input
The ﬁrst line of input contains two integers n and c, where n (2 ≤ n ≤ 104) is the number of walkers,
and c (2 ≤ c ≤ 104) is the number of walkers the bridge can hold at a time.
Then follows a line containing n integers t1, . . . , tn (1 ≤ ti ≤ 109 for all i). The ith walker takes time ti
to cross.
Output
Output the minimum total time it takes for the entire group to cross the bridge.
Sample Input 1
4 2
1 2 10 5
Sample Input 2
4 6
1 2 10 5
Sample Output 1
17
Sample Output 2
10
47th ICPC World Championship Problem J: Bridging the Gap © ICPC Foundation
19
47th AnnualICPC WorldChampionshiphosted byAASTMTWorld Finals | ICPC 2023 Luxor This page is intentionally left blank.
Problem K
Alea Iacta Est
Time limit: 10 seconds
You play a game with multiple fair six-sided dice. Each die’s face displays a single symbol. The
objective of the game is to roll the dice and create a valid word from the symbols on top of each die. If
you cannot form a word, you may reroll the dice for another attempt.
Figure K.1: Five dice making a valid word corresponding to Sample Input 1.
Suppose there are ﬁve dice: one of them contains letters A, B, C, D, E, and P (abbreviated as ABCDEP),
and the other dice contain letters AEHOXU, AISOLR, ABCDEF, and ABCSCC. The ﬁrst roll yields the
following letters on the tops of respective dice: P, X, R, E, and S. As it is impossible to arrange these
letters into a valid word, you decide to keep the P, S, and E, and reroll the other dice, in an attempt to
make words like PARSE, PAUSE, PHASE, POISE, PROSE, PULSE, or PURSE. The two dice yield E
and A, resulting in the following ﬁve letters: P, E, A, E, and S. You still cannot think of a valid word, so
you decide to keep four letters and reroll only the last die, which has three sides with letter C. By doing
so, there is a 50% chance that it will be possible to make a ﬁnal valid word: PEACE, as shown in Figure
K.1.
When you roll a die, it lands on any one of its faces with equal probability. What is the expected number
of rolls needed to make a valid word, assuming you use an optimal strategy?
Input
The ﬁrst line of input contains two numbers d and w, where d (1 ≤ d ≤ 6) is the number of dice and
w (1 ≤ w ≤ 2 · 105) is the number of valid words in the dictionary. The following d lines each have 6
symbols, one for each face of the die. The ﬁnal w lines contain w distinct valid words in the dictionary.
Every word has exactly d symbols.
All symbols in the input are either uppercase letters (A–Z) or digits (0–9).
Output
If it is possible to make a valid word, output the expected number of rolls needed to make a valid word
when using an optimal strategy. Otherwise, output impossible. Your answer should have an absolute
or relative error of at most 10−6.
47th ICPC World Championship Problem K: Alea Iacta Est © ICPC Foundation
21
47th AnnualICPC WorldChampionshiphosted byAASTMTWorld Finals | ICPC 2023 Luxor OHEABPSIACSCDFESample Input 1
5 8
ABCDEP
AEHOXU
AISOLR
ABCDEF
ABCSCC
PARSE
PAUSE
PHASE
POISE
PROSE
PULSE
PURSE
PEACE
Sample Input 2
2 1
AAAAAA
BBBBBB
AB
Sample Input 3
3 1
123456
123456
123456
666
Sample Input 4
2 1
ABCDEF
GHI234
AB
Sample Output 1
9.677887141
Sample Output 2
1.0
Sample Output 3
10.555444555
Sample Output 4
impossible
47th ICPC World Championship Problem K: Alea Iacta Est © ICPC Foundation
22
47th AnnualICPC WorldChampionshiphosted byAASTMTWorld Finals | ICPC 2023 Luxor 