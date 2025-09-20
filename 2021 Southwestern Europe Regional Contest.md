icpc global sponsorprogramming toolsicpc diamondmulti-regional sponsorICPC Europe RegionalsThe 2021 ICPC Southwestern Europe Regional ContestOﬃcial Problem SetK
N
B L A
G E
P A
2
Problem A: Organizing SWERC
SWERC 2021-2022
A Organizing SWERC
Time limit:
Memory limit: 2048MB
2.0s
Gianni, SWERC’s chief judge, received a huge amount of high quality problems from the judges
and now he has to choose a problem set for SWERC.
He received n problems and he assigned a beauty score and a difficulty to each of them. The i-th
problem has beauty score equal to bi and difficulty equal to di. The beauty and the difficulty are
integers between 1 and 10.
If there are no problems with a certain difficulty (the possible difficulties are 1, 2, . . . , 10) then Gianni
will ask for more problems to the judges.
Otherwise, for each difficulty between 1 and 10, he will put in the problem set one of the most
beautiful problems with such difficulty (so the problem set will contain exactly 10 problems with
distinct difficulties). You shall compute the total beauty of the problem set, that is the sum of the
beauty scores of the problems chosen by Gianni.
Input
Each test contains multiple test cases. The first line contains an integer t (1 ≤ t ≤ 100) — the
number of test cases. The descriptions of the t test cases follow.
The first line of each test case contains the integer n (1 ≤ n ≤ 100) — how many problems Gianni
received from the judges.
The next n lines contain two integers each. The i-th of such lines contains bi and di (1 ≤ bi, di ≤ 10)
— the beauty score and the difficulty of the i-th problem.
Output
For each test case, print the total beauty of the problem set chosen by Gianni. If Gianni cannot
create a problem set (because there are no problems with a certain difficulty) print the string
MOREPROBLEMS (all letters are uppercase, there are no spaces).
3
Problem A: Organizing SWERC
SWERC 2021-2022
Sample input 1
Sample output 1
MOREPROBLEMS
93
Samples
2
3
8 4
9 3
6 7
12
3 10
10 1
10 2
10 3
10 4
3 10
10 5
10 6
10 7
10 8
10 9
1 10
Explanation of sample 1.
In the first test case, Gianni has received only 3 problems, with difficulties 3, 4, 7 which are not
sufficient to create a problem set (for example because there is not a problem with difficulty 1).
In the second test case, Gianni will create a problem set by taking the problems 2, 3, 4, 5, 7, 8,
9, 10, 11 (which have beauty equal to 10 and all difficulties from 1 to 9) and one of the problems 1
and 6 (which have both beauty 3 and difficulty 10). The total beauty of the resulting problem set
is 10 · 9 + 3 = 93.
4
Problem B: Drone Photo
SWERC 2021-2022
B Drone Photo
Time limit:
Memory limit: 2048MB
2.0s
Today, like every year at SWERC, the n2 contestants have gathered outside the venue to take a
drone photo. Jennifer, the social media manager for the event, has arranged them into an n × n
square. Being very good at her job, she knows that the contestant standing on the intersection of the
i-th row with the j-th column is ai,j years old. Coincidentally, she notices that no two contestants
have the same age, and that everyone is between 1 and n2 years old.
Jennifer is planning to have some contestants hold a banner with the ICPC logo parallel to the
ground, so that it is clearly visible in the aerial picture. Here are the steps that she is going to
follow in order to take the perfect SWERC drone photo.
• First of all, Jennifer is going to select four contestants standing on the vertices of an axis-aligned
rectangle.
• Then, she will have the two younger contestants hold one of the poles, while the two older
contestants will hold the other pole.
• Finally, she will unfold the banner, using the poles to support its two ends. Obviously, this can
only be done if the two poles are parallel and do not cross, as shown in the pictures below.
Being very indecisive, Jennifer would like to try out all possible arrangements for the banner, but she
is worried that this may cause the contestants to be late for the competition. How many different
ways are there to choose the four contestants holding the poles in order to take a perfect photo?
Two choices are considered different if at least one contestant is included in one but not the other.
Input
The first line contains a single integer n (2 ≤ n ≤ 1500).
The next n lines describe the ages of the contestants. Specifically, the i-th line contains the integers
ai,1, ai,2, . . . , ai,n (1 ≤ ai,j ≤ n2).
It is guaranteed that ai,j ̸= ak,l if i ̸= k or j ̸= l.
Output
Print the number of ways for Jennifer to choose the four contestants holding the poles.
5
Problem B: Drone Photo
SWERC 2021-2022
Samples
2
1 3
4 2
Sample input 1
Sample output 1
0
Explanation of sample 1.
There are 4 contestants, arranged as follows.
There is only one way to choose four contestants, with one pole held by contestants aged 1 and 2
and the other one by contestants aged 3 and 4. But then, as we can see in the picture, the poles
cross.
Since there is no valid way to choose four contestants, the answer is 0.
Sample input 2
Sample output 2
1
2
3 2
4 1
Explanation of sample 2.
The 4 contestants are arranged as follows.
Once again, there is only one way to choose four contestants, but this time the poles don’t cross.
Therefore, the answer is 1.
6
13421243324132411243Problem B: Drone Photo
SWERC 2021-2022
Sample input 3
Sample output 3
6
3
9 2 4
1 5 3
7 8 6
Explanation of sample 3.
The 9 contestants are arranged as follows.
There are 6 ways of choosing four contestants so that the poles don’t cross, as shown in the following
pictures.
7
924153786924153786248692415378646979241537861394924153786157892415378613769241537863568K
N
B L A
G E
P A
8
Problem C: Il Derby della Madonnina
SWERC 2021-2022
C Il Derby della Madonnina
Time limit:
Memory limit: 2048MB
2.0s
The derby between Milan and Inter is happening soon, and you have been chosen as the assistant
referee for the match, also known as linesman. Your task is to move along the touch-line, namely
the side of the field, always looking very carefully at the match to check for offside positions and
other offences.
Football is an extremely serious matter in Italy, and thus it is fundamental that you keep very close
track of the ball for as much time as possible. This means that you want to maximise the number of
kicks which you monitor closely. You are able to monitor closely a kick if, when it happens, you are
in the position along the touch-line with minimum distance from the place where the kick happens.
Fortunately, expert analysts have been able to accurately predict all the kicks which will occur
during the game. That is, you have been given two lists of integers, t1, . . . , tn and a1, . . . , an,
indicating that ti seconds after the beginning of the match the ball will be kicked and you can
monitor closely such kick if you are at the position ai along the touch-line.
At the beginning of the game you start at position 0 and the maximum speed at which you can
walk along the touch-line is v units per second (i.e., you can change your position by at most v each
second). What is the maximum number of kicks that you can monitor closely?
Input
The first line contains two integers n and v (1 ≤ n ≤ 2 · 105, 1 ≤ v ≤ 106) — the number of kicks
that will take place and your maximum speed.
The second line contains n integers t1, . . . , tn (1 ≤ ti ≤ 109) — the times of the kicks in the match.
The sequence of times is guaranteed to be strictly increasing, i.e., t1 < t2 < · · · < tn.
The third line contains n integers a1, . . . , an (−109 ≤ ai ≤ 109) — the positions along the touch-line
where you have to be to monitor closely each kick.
Output
Print the maximum number of kicks that you can monitor closely.
Samples
3 2
5 10 15
7 17 29
Sample input 1
Sample output 1
2
Explanation of sample 1.
It is possible to move to the right at maximum speed for the first 3.5 seconds and stay at position
7 until the first kick happens, and then immediately move right also at maximum speed to watch
9
Problem C: Il Derby della Madonnina
SWERC 2021-2022
the second kick at position 17. There is no way to monitor closely the third kick after the second
kick, so at most 2 kicks can be seen.
Sample input 2
Sample output 2
5 1
5 7 8 11 13
3 3 -2 -2 4
1 2
3
7
Sample input 3
3
0
Sample output 3
10
Problem D: Ice Cream Shop
SWERC 2021-2022
D Ice Cream Shop
Time limit:
Memory limit: 2048MB
2.0s
On a beach there are n huts in a perfect line, hut 1 being at the left and hut i + 1 being 100 meters
to the right of hut i, for all 1 ≤ i ≤ n − 1. In hut i there are pi people.
There are m ice cream sellers, also aligned in a perfect line with all the huts. The i-th ice cream
seller has their shop xi meters to the right of the first hut. All ice cream shops are at distinct
locations, but they may be at the same location as a hut.
You want to open a new ice cream shop and you wonder what the best location for your shop is.
You can place your ice cream shop anywhere on the beach (not necessarily at an integer distance
from the first hut) as long as it is aligned with the huts and the other ice cream shops, even if there
is already another ice cream shop or a hut at that location. You know that people would come to
your shop only if it is strictly closer to their hut than any other ice cream shop.
If every person living in the huts wants to buy exactly one ice cream, what is the maximum number
of ice creams that you can sell if you place the shop optimally?
Input
The first line contains two integers n and m (2 ≤ n ≤ 200 000, 1 ≤ m ≤ 200 000) — the number of
huts and the number of ice cream sellers.
The second line contains n integers p1, p2, . . . , pn (1 ≤ pi ≤ 109) — the number of people in each
hut.
The third line contains m integers x1, x2, . . . , xm (0 ≤ xi ≤ 109, xi ̸= xj for i ̸= j) — the location
of each ice cream shop.
Output
Print the maximum number of ice creams that can be sold by choosing optimally the location of
the new shop.
Samples
3 1
2 5 6
169
Sample input 1
Sample output 1
7
Explanation of sample 1.
You can place the shop (coloured orange in the picture below) 150 meters to the right of the first
hut (for example) so that it is the closest shop to the first two huts, which have 2 and 5 people, for
a total of 7 sold ice creams.
11
Problem D: Ice Cream Shop
SWERC 2021-2022
Sample input 2
Sample output 2
15
4 2
1 2 7 8
35 157
Explanation of sample 2.
You can place the shop 170 meters to the right of the first hut (for example) so that it is the closest
shop to the last two huts, which have 7 and 8 people, for a total of 15 sold ice creams.
Sample input 3
Sample output 3
4 1
272203905 348354708 848256926 939404176
20
2136015810
Sample input 4
Sample output 4
2
3 2
1 1 1
300 99
12
(cid:209)2(cid:160)(cid:209)5(cid:160)(cid:209)6(cid:160)ªª(cid:209)1(cid:160)(cid:209)2(cid:160)(cid:209)7(cid:160)(cid:209)8(cid:160)ªªªProblem E: Evolution of Weasels
SWERC 2021-2022
E Evolution of Weasels
Time limit:
Memory limit: 2048MB
2.0s
A wild basilisk just appeared at your doorstep. You are not entirely sure what a basilisk is and you
wonder whether it evolved from your favorite animal, the weasel.
How can you find out whether basilisks evolved from weasels? Certainly, a good first step is to
sequence both of their DNAs. Then you can try to check whether there is a sequence of possible
mutations from the DNA of the weasel to the DNA of the basilisk.
Your friend Ron is a talented alchemist and has studied DNA sequences in many of his experiments.
He has found out that DNA strings consist of the letters A, B and C and that single mutations can
only remove or add substrings (a substring is a contiguous sequence of characters). The substrings
that can be removed or added by a mutation are AA, BB, CC, ABAB or BCBC. During a sequence of
mutations a DNA string may even become empty.
Ron has agreed to sequence the DNA of the weasel and the basilisk for you, but finding out whether
there is a sequence of possible mutations that leads from one to the other is too difficult for him,
so you have to do it on your own.
Input
Each test contains multiple test cases. The first line contains an integer t (1 ≤ t ≤ 100) — the
number of test cases. The descriptions of the t test cases follow.
The first line of each test case contains a string u (1 ≤ |u| ≤ 200) — the DNA of the weasel.
The second line of each test case contains a string v (1 ≤ |v| ≤ 200) — the DNA of the basilisk.
The values |u|, |v| denote the lengths of the strings u and v. It is guaranteed that both strings u
and v consist of the letters A, B and C.
Output
For each test case, print YES if there is a sequence of mutations to get from u to v and NO otherwise.
13
Problem E: Evolution of Weasels
SWERC 2021-2022
Sample input 1
Sample output 1
NO
NO
NO
YES
YES
YES
YES
NO
Samples
8
A
B
B
C
C
A
AA
BB
BB
CC
CC
AA
ABAB
BCBC
ABC
CBA
14
Problem F: Bottle Arrangements
SWERC 2021-2022
F Bottle Arrangements
Time limit:
Memory limit: 2048MB
2.0s
Gabriella has been instructed to organize a renowned wine tasting event which will be attended by
m critics. On display, there will be n different varieties of wine, each of which can either be a red
wine or a white wine.
The wines will come in n bottles arranged in a line on the table, and, for convenience, each critic
will sip from a contiguous interval of bottles: that is, he/she will taste exactly the bottles at position
a, a + 1, . . . , b for some 1 ≤ a ≤ b ≤ n. The interval depends on the critic, who will select it on the
spot according to their preferences. In fact, the i-th critic (1 ≤ i ≤ m) has requested that he/she
wants to taste exactly ri red wines and wi white wines.
Gabriella has yet to choose how many bottles of red wine and white wine there will be, and in what
order they will appear. Help her find an arrangement (that is, a sequence of n bottles of either red
or white wine) that satisfies the requests of all the critics, or state that no such arrangement exists.
Input
Each test contains multiple test cases. The first line contains an integer t (1 ≤ t ≤ 100) — the
number of test cases. The descriptions of the t test cases follow.
The first line of each test case contains two integers n and m (1 ≤ n ≤ 100, 1 ≤ m ≤ 100) — the
number of bottles of wine and the number of critics.
Each of the next m lines contains two integers ri and wi (0 ≤ ri, wi ≤ 100, ri + wi ≥ 1) — the
number of red and white wines that the i-th critic wants to taste.
Output
For each test case, if at least one solution exists, print a string of length n made up of the characters
R and W, where the j-th character (1 ≤ j ≤ n) denotes the type of the wine in the j-th bottle of the
arrangement (R for red and W for white). If there are multiple solutions, print any.
If no solution exists, print the string IMPOSSIBLE.
15
Problem F: Bottle Arrangements
SWERC 2021-2022
Sample input 1
Sample output 1
RWRRW
IMPOSSIBLE
WWW
Samples
3
5 3
1 0
3 2
2 2
4 3
2 1
1 1
0 3
3 2
0 2
0 3
Explanation of sample 1.
In the first test case, there are n = 5 bottles of wine to be arranged and m = 3 critics. The
arrangement RWRRW satisfies the requests of all three critics. Indeed:
• the first critic can choose the interval [3, 3], which contains exactly one bottle of red wine (note
that [1, 1] and [4, 4] are other valid choices);
• the second critic can choose the interval [1, 5], which contains 3 bottles of red wine and 2
bottles of white wine;
• the third critic can choose the interval [2, 5], which contains 2 bottles of red wine and 2 bottles
of white wine.
16
Problem G: Round Table
SWERC 2021-2022
G Round Table
Time limit:
Memory limit: 2048MB
2.0s
There are n people, numbered from 1 to n, sitting at a round table. Person i + 1 is sitting to the
right of person i (with person 1 sitting to the right of person n).
You have come up with a better seating arrangement, which is given as a permutation p1, p2, . . . , pn.
More specifically, you want to change the seats of the people so that at the end person pi+1 is sitting
to the right of person pi (with person p1 sitting to the right of person pn). Notice that for each
seating arrangement there are n permutations that describe it (which can be obtained by rotations).
In order to achieve that, you can swap two people sitting at adjacent places; but there is a catch:
for all 1 ≤ x ≤ n − 1 you cannot swap person x and person x + 1 (notice that you can swap person
n and person 1). What is the minimum number of swaps necessary? It can be proven that any
arrangement can be achieved.
Input
Each test contains multiple test cases. The first line contains an integer t (1 ≤ t ≤ 10 000) — the
number of test cases. The descriptions of the t test cases follow.
The first line of each test case contains a single integer n (3 ≤ n ≤ 200 000) — the number of people
sitting at the table.
The second line contains n distinct integers p1, p2, . . . , pn (1 ≤ pi ≤ n, pi ̸= pj for i ̸= j) — the
desired final order of the people around the table.
The sum of the values of n over all test cases does not exceed 200 000.
Output
For each test case, print the minimum number of swaps necessary to achieve the desired order.
Samples
Sample input 1
Sample output 1
3
4
2 3 1 4
5
5 4 3 2 1
7
4 1 6 5 3 7 2
1
10
22
Explanation of sample 1.
In the first test case, we can swap person 4 and person 1 (who are adjacent) in the initial
configuration and get the order [4, 2, 3, 1] which is equivalent to the desired one. Hence in this case
17
Problem G: Round Table
SWERC 2021-2022
a single swap is sufficient.
18
Problem H: Pandemic Restrictions
SWERC 2021-2022
H Pandemic Restrictions
Time limit:
Memory limit: 2048MB
4.0s
After a long time living abroad, you have decided to move back to Italy and have to find a place to
live, but things are not so easy due to the ongoing global pandemic.
Your three friends Fabio, Flavio and Francesco live at the points with coordinates (x1, y1), (x2, y2)
and (x3, y3), respectively. Due to the mobility restrictions in response to the pandemic, meetings
are limited to 3 persons, so you will only be able to meet 2 of your friends at a time. Moreover, in
order to contain the spread of the infection, the authorities have imposed the following additional
measure: for each meeting, the sum of the lengths travelled by each of the attendees from their
residence place to the place of the meeting must not exceed r.
What is the minimum value of r (which can be any nonnegative real number) for which there exists
a place of residence that allows you to hold the three possible meetings involving you and two of
your friends? Note that the chosen place of residence need not have integer coordinates.
Input
The first line contains the two integers x1, y1 (−104 ≤ x1, y1 ≤ 104) — the coordinates of the house
of your friend Fabio.
The second line contains the two integers x2, y2 (−104 ≤ x2, y2 ≤ 104) — the coordinates of the
house of your friend Flavio.
The third line contains the two integers x3, y3 (−104 ≤ x3, y3 ≤ 104) — the coordinates of the house
of your friend Francesco.
It is guaranteed that your three friends live in different places (i.e., the three points (x1, y1), (x2, y2),
(x3, y3) are guaranteed to be distinct).
Output
Print the minimum value of r which allows you to find a residence place satisfying the above
conditions. Your answer is considered correct if its absolute or relative error does not exceed 10−4.
Formally, let your answer be a, and the jury’s answer be b. Your answer is accepted if and only if
max (1,|b|) ≤ 10−4.
|a−b|
Samples
0 0
5 0
3 3
Sample input 1
Sample output 1
5.0686143166
19
Problem H: Pandemic Restrictions
SWERC 2021-2022
Explanation of sample 1.
Fabio, Flavio and Francesco live at the points with coordinates (0, 0), (5, 0) and (3, 3) respectively.
The optimal place of residence, represented by a green house in the picture below, is at the point
with coordinates (2.3842..., 0.4151...).
For instance, it is possible for you to meet Flavio and Francesco at the point depicted below, so that
the sum of the lengths travelled by the three attendees is at most (and in fact equal to) r = 5.0686....
Sample input 2
Sample output 2
2.0000000000
-1 0
0 0
1 0
Explanation of sample 2.
Any point on the segment {(x, 0) : −1 ≤ x ≤ 1} is an optimal place of residence.
20
(cid:209)(cid:209)(cid:209)(cid:209)(cid:209)(cid:209)(cid:209)(cid:209)◎Problem I: Antennas
SWERC 2021-2022
I Antennas
Time limit:
Memory limit: 2048MB
4.0s
There are n equidistant antennas on a line, numbered from 1 to n. Each antenna has a power
rating, the power of the i-th antenna is pi.
The i-th and the j-th antenna can communicate directly if and only if their distance is at most the
minimum of their powers, i.e., |i − j| ≤ min(pi, pj). Sending a message directly between two such
antennas takes 1 second.
What is the minimum amount of time necessary to send a message from antenna a to antenna b,
possibly using other antennas as relays?
Input
Each test contains multiple test cases. The first line contains an integer t (1 ≤ t ≤ 100 000) — the
number of test cases. The descriptions of the t test cases follow.
The first line of each test case contains three integers n, a, b (1 ≤ a, b ≤ n ≤ 200 000) — the number
of antennas, and the origin and target antenna.
The second line contains n integers p1, p2, . . . , pn (1 ≤ pi ≤ n) — the powers of the antennas.
The sum of the values of n over all test cases does not exceed 200 000.
Output
For each test case, print the number of seconds needed to trasmit a message from a to b. It can be
shown that under the problem constraints, it is always possible to send such a message.
Samples
Sample input 1
Sample output 1
3
10 2 9
4 1 1 1 5 1 1 1 1 5
1 1 1
1
3 1 3
3 3 1
4
0
2
Explanation of sample 1.
In the first test case, we must send a message from antenna 2 to antenna 9. A sequence of
communications requiring 4 seconds, which is the minimum possible amount of time, is the following:
• In 1 second we send the message from antenna 2 to antenna 1. This is possible since |2 − 1| ≤
min(1, 4) = min(p2, p1).
21
Problem I: Antennas
SWERC 2021-2022
• In 1 second we send the message from antenna 1 to antenna 5. This is possible since |1 − 5| ≤
min(4, 5) = min(p1, p5).
• In 1 second we send the message from antenna 5 to antenna 10. This is possible since |5 − 10| ≤
min(5, 5) = min(p5, p10).
• In 1 second we send the message from antenna 10 to antenna 9. This is possible since |10 − 9| ≤
min(5, 1) = min(p10, p9).
22
Problem J: Boundary
SWERC 2021-2022
J Boundary
Time limit:
Memory limit: 2048MB
2.0s
Bethany would like to tile her bathroom. The bathroom has width w centimeters and length l
centimeters. If Bethany simply used the basic tiles of size 1 × 1 centimeters, she would use w · l of
them.
However, she has something different in mind.
• On the interior of the floor she wants to use the 1 × 1 tiles. She needs exactly (w − 2) · (l − 2)
of these.
• On the floor boundary she wants to use tiles of size 1 × a for some positive integer a. The tiles
can also be rotated by 90 degrees.
For which values of a can Bethany tile the bathroom floor as described? Note that a can also be 1.
Input
Each test contains multiple test cases. The first line contains an integer t (1 ≤ t ≤ 100) — the
number of test cases. The descriptions of the t test cases follow.
Each test case consist of a single line, which contains two integers w, l (3 ≤ w, l ≤ 109) — the
dimensions of the bathroom.
Output
For each test case, print an integer k (0 ≤ k) — the number of valid values of a for the given test case
— followed by k integers a1, a2, . . . , ak (1 ≤ ai) — the valid values of a. The values a1, a2, . . . , ak
have to be sorted from smallest to largest.
It is guaranteed that under the problem constraints, the output contains at most 200 000 integers.
Samples
Sample input 1
Sample output 1
3
3 5
12 12
314159265 358979323
3 1 2 3
3 1 2 11
2 1 2
Explanation of sample 1.
In the first test case, the bathroom is 3 centimeters wide and 5 centimeters long. There are three
values of a such that Bethany can tile the floor as described in the statement, namely a = 1, a = 2
and a = 3. The three tilings are represented in the following pictures.
23
Problem J: Boundary
SWERC 2021-2022
24
a=1a=2a=3Problem K: Gastronomic Event
SWERC 2021-2022
K Gastronomic Event
Time limit:
Memory limit: 2048MB
2.0s
SWERC organizers want to hold a gastronomic event.
The location of the event is a building with n rooms connected by n − 1 corridors (each corridor
connects two rooms) so that it is possible to go from any room to any other room.
In each room you have to set up the tasting of a typical Italian dish. You can choose from n typical
Italian dishes rated from 1 to n depending on how good they are (n is the best possible rating).
The n dishes have distinct ratings.
You want to assign the n dishes to the n rooms so that the number of pleasing tours is maximal.
A pleasing tour is a nonempty sequence of rooms so that:
• Each room in the sequence is connected to the next one in the sequence by a corridor.
• The ratings of the dishes in the rooms (in the order given by the sequence) are increasing.
If you assign the n dishes optimally, what is the maximum number of pleasing tours?
Input
The first line contains an integer n (2 ≤ n ≤ 1 000 000) — the number of rooms.
The second line contains n − 1 integers p2, p3, · · · , pn (1 ≤ pi < i). Each pi indicates that there is a
corridor between room i and room pi. It is guaranteed that the building has the property that it is
possible to go from any room to any other room.
Output
Print the maximum number of pleasing tours.
Samples
5
1 2 2 2
Sample input 1
Sample output 1
13
Explanation of sample 1.
It is optimal to place the dish with rating 1 in room 1, the dish with rating 2 in room 3, the dish
with rating 3 in room 2, the dish with rating 4 in room 5 and the dish with rating 5 in room 4.
All the 13 possible pleasing tours are: (1), (2), (3), (4), (5), (1, 2), (3, 2), (2, 4), (2, 5), (1, 2, 4),
(1, 2, 5), (3, 2, 4), (3, 2, 5).
There are also other ways to assign the dishes to the rooms so that there are 13 pleasing tours.
25
Problem K: Gastronomic Event
SWERC 2021-2022
Sample input 2
Sample output 2
10
1 2 3 4 3 2 7 8 7
47
26
Problem L: Circular Maze
SWERC 2021-2022
L Circular Maze
Time limit:
Memory limit: 2048MB
2.0s
You are given a circular maze such as the ones shown in the figures.
Determine if it can be solved, i.e., if there is a path which goes from the center to the outside of the
maze which does not touch any wall. The maze is described by n walls. Each wall can be either
circular or straight.
• Circular walls are described by a radius r, the distance from the center, and two angles θ1, θ2
describing the beginning and the end of the wall in the clockwise direction. Notice that swapping
the two angles changes the wall.
• Straight walls are described by an angle θ, the direction of the wall, and two radii r1 < r2
describing the beginning and the end of the wall.
Angles are measured in degrees; the angle 0 corresponds to the upward pointing direction; and
angles increase clockwise (hence the east direction corresponds to the angle 90).
Input
Each test contains multiple test cases. The first line contains an integer t (1 ≤ t ≤ 20) — the
number of test cases. The descriptions of the t test cases follow.
The first line of each test case contains an integer n (1 ≤ n ≤ 5000) — the number of walls.
Each of the following n lines each contains a character (C for circular, and S for straight) and three
integers:
• either r, θ1, θ2 (1 ≤ r ≤ 20 and 0 ≤ θ1, θ2 < 360 with θ1 ̸= θ2) if the wall is circular,
• or r1, r2 and θ (1 ≤ r1 < r2 ≤ 20 and 0 ≤ θ < 360) if the wall is straight.
It is guaranteed that circular walls do not overlap (but two circular walls may intersect at one or
two points), and that straight walls do not overlap (but two straight walls may intersect at one
point). However, circular and straight walls can intersect arbitrarily.
27
Problem L: Circular Maze
SWERC 2021-2022
Output
For each test case, print YES if the maze can be solved and NO otherwise.
Sample input 1
Sample output 1
YES
NO
Samples
2
5
C 1 180 90
C 5 250 230
C 10 150 140
C 20 185 180
S 1 20 180
6
C 1 180 90
C 5 250 230
C 10 150 140
C 20 185 180
S 1 20 180
S 5 10 0
Explanation of sample 1.
The two sample test cases correspond to the two mazes in the picture.
28
