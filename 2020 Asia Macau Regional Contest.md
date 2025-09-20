The 45th International Collegiate Programming Contest
Asia Macau Regional Contest
May 29
Problems
A Accelerator
B Boring Problem
C Club Assignment
D Artifacts
E Mountain
.F Fixing Networks
G Game on Sequence
H Fly Me To The Moon
.I Nim Cheater
.J Jewel Grab
.K Candy Ads
.L Random Permutation
Do not open before the contest has started.
Prepared by Zhejiang University
The 2020 ICPC Asia Macau Regional Contest
University of Macau, Saturday May 29, 2021
Problem A. Accelerator
standard input
standard output
1 second
512 megabytes
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
DreamGrid is driving a spaceship from Mars to Earth.
There are n accelerators on the trajectory to accelerate the spaceship. The i-th accelerator has an
accelerating factor of ai. The spaceship will pass the accelerators one by one. Initially, the velocity of
the spaceship is 0. When the spaceship passes through an accelerator, it gains energy from the accelerator
and the velocity changes. Formally, if the accelerating factor is A and the velocity before accelerating is
v, the velocity after accelerating becomes v(cid:48) = (v + 1) × A.
However, the n accelerators are uniformly randomly shuﬄed. DreamGrid doesn’t know the order of the
accelerators passed through now. Can you tell him the expected velocity after passing through all the n
accelerators?
It can be proved that the expected velocity is rational. Suppose that the answer can be denoted by
u
d where gcd(u, d) = 1, you need to output an integer r such that rd ≡ u (mod 998 244 353) and
0 ≤ r < 998 244 353. It can be proved that such r exists and is unique.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T (1 ≤ T ≤ 100 000), indicating
the number of test cases. For each test case:
The ﬁrst line contains an integer n (1 ≤ n ≤ 100 000), indicating the number of accelerators.
The next line contains n integers a1, a2, · · · , an (1 ≤ ai ≤ 109), indicating the accelerating factors.
It’s guaranteed that the sum of n of all test cases will not exceed 100 000.
Output
For each test case output one line containing the integer r.
standard input
standard output
665496247
10
780
Example
3
3
1 2 3
1
10
4
5 5 5 5
Note
For the ﬁrst example, there are 6 ways to order the accelerators:
• [1,2,3]: v = ((((0 + 1) × 1 + 1) × 2) + 1) × 3 = 15
• [1,3,2]: v = ((((0 + 1) × 1 + 1) × 3) + 1) × 2 = 14
• [2,1,3]: v = ((((0 + 1) × 2 + 1) × 1) + 1) × 3 = 12
• [2,3,1]: v = ((((0 + 1) × 2 + 1) × 3) + 1) × 1 = 10
• [3,1,2]: v = ((((0 + 1) × 3 + 1) × 1) + 1) × 2 = 10
Page 1 of 20
The 2020 ICPC Asia Macau Regional Contest
University of Macau, Saturday May 29, 2021
• [3,2,1]: v = ((((0 + 1) × 3 + 1) × 2) + 1) × 1 = 9
So the expected velocity is 15+14+12+10+10+9
3!
= 70
6 .
Page 2 of 20
The 2020 ICPC Asia Macau Regional Contest
University of Macau, Saturday May 29, 2021
Problem B. Boring Problem
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
512 megabytes
Given a string S, n strings T1, T2, . . . , Tn of length m and a positive rational number sequence p of length
k whose sum is 1. Each string consists of only the ﬁrst k lowercase letters. Let’s perform the following
procedure:
1. If there exists j (1 ≤ j ≤ n) such that Tj is a substring of S, stop the procedure.
2. Append the i-th lowercase letter with probability pi to the end of S, then return to step 1.
Let’s deﬁne f (S; T, p) as the expected length of S when the procedure stops.
It’s boring to calculate f (S; T, p) for only one string S. To make the problem much harder, a string R is
given. Let’s denote the preﬁx of R of length i as R[1 . . . i]. Your task is to calculate f (R[1 . . . i]; T, p) for
i = 1, 2, · · · , |R|.
It can be proved that f (S; T, p) is a positive rational number and it can be represented as P
Q with
gcd(P, Q) = 1. It is guaranteed that Q (cid:54)≡ 0 (mod (109 + 7)) for all strings S under the given T and p in
the input. You should print the value of P Q−1 mod (109 + 7).
Input
The ﬁrst line contains three positive integers n, m and k (1 ≤ n ≤ 100, n × m ≤ 10 000, 1 ≤ k ≤ 26).
The second line contains k positive integers p(cid:48)
and the probability pi equals to p(cid:48)
100 .
The i-th line of the following n lines contains a string Ti of length m.
k. It is guaranteed that p(cid:48)
2 + · · · + p(cid:48)
2 · · · , p(cid:48)
1 + p(cid:48)
1, p(cid:48)
i
k = 100
The last line contains a string R (1 ≤ |R| ≤ 10 000).
It is guaranteed each string consists of only the ﬁrst k lowercase letters and Q (cid:54)≡ 0 (mod (109 + 7)) when
representing f (S; T, p) as P
Q with gcd(P, Q) = 1 for all strings S under the given T and p in the input.
Output
Ouput |R| lines. The i-th line contains an integer representing the value of f (R[1 . . . i]; T, p).
Page 3 of 20
The 2020 ICPC Asia Macau Regional Contest
University of Macau, Saturday May 29, 2021
standard input
standard output
Examples
2 2 2
50 50
aa
bb
ababaa
3 3 3
25 25 50
abc
bac
cab
ababbabbcaaa
4 4 4
10 20 30 40
abcb
cabc
abbb
cccc
ababacabaabcca
3
4
5
6
7
6
13
333333343
333333344
333333345
17
333333347
333333348
20
333333358
666666692
23
24
146386692
32395942
146386694
32395944
146386696
851050282
242422295
512573933
146386700
146386701
32395951
66073407
572924730
242422302
Page 4 of 20
The 2020 ICPC Asia Macau Regional Contest
University of Macau, Saturday May 29, 2021
Problem C. Club Assignment
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
2 seconds
512 megabytes
There are n freshmen who failed to join any club, they decided to set up two new clubs by themselves. It
is encouraged to make more new friends in the club, so they want an extreme “random” partition result.
Formally, the personality of the i-th freshman can be represented as a positive integer wi, the similarity
between two freshmen A and B can be measured as wA ⊕wB, where “⊕” denotes the bitwise xor operation.
Your task is to assign each freshman to either the new club 1 or the new club 2, such that the smallest
value of similarity between two freshmen in the same club is maximized.
Input
The input contains multiple cases. The ﬁrst line of the input contains a single integer T (1 ≤ T ≤ 10 000),
the number of cases.
For each case, the ﬁrst line of the input contains an integer n (3 ≤ n ≤ 100 000), denoting the number of
freshmen.
The second line contains n integers w1, w2, . . . , wn (1 ≤ i ≤ n, 1 ≤ wi ≤ 109), denoting the personality of
each freshman.
It is guaranteed that the sum of n over all cases does not exceed 200 000.
Output
For each case, print two lines. Print a single integer in the ﬁrst line, denoting the smallest value of similarity
between two freshmen in the same club in your solution. Then print n digits in the second line, denoting
the solution you ﬁnd. If the i-th freshman is assigned to the ﬁrst club, the i-th digit should be ‘1’, and if
the i-th freshman is assigned to the second club, the i-th digit should be ‘2’.
If there is more than one solution, any one of them will be accepted.
Example
2
3
1 2 3
3
5 5 5
standard input
standard output
3
112
0
122
Page 5 of 20
The 2020 ICPC Asia Macau Regional Contest
University of Macau, Saturday May 29, 2021
Problem D. Artifacts
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
512 megabytes
Genshin Impact is an open-world game by Mihoyo. As the main character, you were a pair of traveling
twins, passing through countless worlds during your journey. Descending upon a continent named Teyvat,
you hoped that you would be able to enjoy your time here. But as you awoke among the falling stars, you
saw the world in turmoil, a cataclysm raging across the land...
You sought to leave this place and move on to the next world, but then an Unknown God stood before
you, barring the way. This deity was spotless, ﬂoating over a world of chaos. Looking down on you. The
god took your only kin away, and you were sealed and cast into a deep slumber ﬁlled with nightmares...
When you reawakened, the world was changed. The ﬂames of war raged no longer, and nothing was left
that looked familiar. How long had you been asleep? You had no answers.
Thus you began a lonely journey, seeking the deity that you had once laid eyes upon...
In this world, you can arm yourself with artifacts to enhance your strength. There are ﬁve kinds of artifacts
in total: Flower of Life, Plume of Death, Sands of Eon, Goblet of Eonothem, Circlet of Logos. You can
arm at most one artifact of each kind while you can choose to not wear some kinds of artifacts.
For each piece of artifacts, it has 5 stat values. It is guaranteed that these stat values are of diﬀerent
types. There are 12 kinds of stat value, including: HP, ATK, HP Rate, ATK Rate, DEF Rate, Physical
DMG Rate, Elemental DMG Rate, Elemental Mastery, Energy Recharge Rate, Crit Rate, Crit DMG
Rate, Healing Bonus Rate.
Here, we only care about ATK, ATK Rate, Crit DMG Rate, Crit Rate (the critical rate). You have 1500
ATK initially, 5% Crit Rate, 50% Crit DMG Rate as the basis. With a total ATK Rate of x%, ATK of y
while arming artifacts, the new ATK will become 1500 × (1 + x) + y. Then We can deﬁne the expected
damage E as
E = ATK × (1 − (Crit Rate)) + ATK × (1 + (Crit DMG Rate)) × (Crit Rate)
Specially, if Crit Rate exceeds 100%, it will be counted as 100%.
Now you are given 5 artifacts, one piece per kind. You need to compute expected damage E when you
are armed with all these 5 artifacts.
Input
In the following 5 × 5 lines, each 5 lines describe an artifact. In each of 5 lines, each line contains a string
describing one of the ﬁve stat values.
For each stat value string, it will be given under the format of “typename+x” or “typename+x%”. x is a
non-negative real number of no more than 2 decimals. We guarantee that the typename will be one of the
12 types described before. When the typename equals to some Rate, there will be a “%” in the end and x
satisﬁes 0 ≤ x ≤ 100. Otherwise, x will be a real number in the range of [0, 1 000].
Output
Output a real number indicating the answer. Your answer is acceptable if its absolute or relative error
does not exceed 10−6.
Formally speaking, suppose that your output is x and the jury’s answer is y. Your output is accepted if
and only if
|x−y|
max(1,|y|) ≤ 10−6.
Page 6 of 20
The 2020 ICPC Asia Macau Regional Contest
University of Macau, Saturday May 29, 2021
standard output
2739.2000000000
Example
standard input
ATK+10.00
ATK Rate+10%
Crit Rate+10.00%
HP+10.00
DEF Rate+10.00%
Energy Recharge Rate+10.00%
ATK+10.00
Crit Rate+10.00%
Crit DMG Rate+10.00%
DEF Rate+10%
ATK+10.00
ATK Rate+10.00%
Elemental DMG Rate+10%
Crit DMG Rate+10.00%
Crit Rate+10.00%
Crit DMG Rate+10.00%
ATK Rate+10%
Healing Bonus Rate+10.00%
HP+10
DEF Rate+10.00%
ATK+10
ATK Rate+10%
HP Rate+10.00%
HP+10
DEF Rate+10.00%
Page 7 of 20
The 2020 ICPC Asia Macau Regional Contest
University of Macau, Saturday May 29, 2021
Problem E. Mountain
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
512 megabytes
DreamGrid is climbing a mountain. The mountain is described by a polyline on a 2D plane:
(0, 0) − (1, h1) − (2, h2) − · · · − (n, hn) − (n + 1, 0)
The region surrounded by the polyline and the x-axis denotes the mountain.
DreamGrid takes n pictures at the points (i, hi) for each integer i where 1 ≤ i ≤ n. A picture
covers a rectangle on the plane. Formally, a picture taken at (i, hi) covers all the points (x, y) where
i − W ≤ x ≤ i + W and hi − H ≤ y ≤ hi + H.
However, his hard disk has limited space. When he saves the pictures into his hard disk, he can keep only
K pictures. He wants to maximize the total area of the mountain which is covered by at least one picture.
You are asked to ﬁnd the maximum area for K = 1, 2, · · · , n.
The graph above is a sample where n = 3, W = 1, H = 2. The polyline describing the mountain is
A-B-C-D-E. DreamGrid keeps 2 pictures taken at C and D. The red area (polygon F-M-C-D-E-N-F) is
the part of the mountain covered by the kept pictures.
Input
The ﬁrst line of the input contains three integers n, W and H (1 ≤ n ≤ 200, 1 ≤ W ≤ 5, 1 ≤ H ≤ 10 000),
indicating the number of points on the polyline and the size of the pictures.
The second line contains n integers h1, h2, · · · , hn (1 ≤ hi ≤ 10 000), indicating the y coordinates of the
n points on the polyline.
Output
Output n lines, the i-th line contains a ﬂoat number indicating the maximum area when K = i.
Your answer is acceptable if its absolute or relative error does not exceed 10−6.
Page 8 of 20
The 2020 ICPC Asia Macau Regional Contest
University of Macau, Saturday May 29, 2021
Formally speaking, suppose that your output is x and the jury’s answer is y. Your output is accepted if
and only if
|x−y|
max(1,|y|) ≤ 10−6.
Example
3 1 2
2 1 3
standard input
standard output
3.5000000000
4.5000000000
5.1666666667
Page 9 of 20
The 2020 ICPC Asia Macau Regional Contest
University of Macau, Saturday May 29, 2021
Problem F. Fixing Networks
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
512 megabytes
After the last network breakdown, you’ve been assigned to redesign the signal transmission network of
ICPC (Internet Clogging Prevention Corporation)!
There are n signal stations in total, they are all newly built and can establish bidirectional signal
connections with at most d other stations. ICPC demands you to reach the full potential of the network
with these fancy stations. That is, all stations should have exactly d connections, no connection with
oneself, and no multiple connections between the same pair of stations.
These stations will later be assigned to c departments of ICPC. Each department wants at least one
station, and all stations will be assigned to these departments. To prevent another network breakdown,
all stations assigned to the same department should be able to communicate with each other, while stations
assigned to diﬀerent departments should not be able to do so. Two stations can communicate with each
other when there is a sequence of stations that begins and ends at these two stations, and every adjacent
station in the sequence has a direct signal connection.
Assigning stations to departments is not your job; However, since you are probably the only responsible
person left in ICPC, you want to make sure it is at least possible. Give a network proposal that satisﬁes
all the restrictions above, or determine it is impossible.
Input
The only line of the input contains three integers n, d and c (1 ≤ c ≤ n ≤ 100 000, 0 ≤ d < n,
n × d ≤ 200 000), denoting the number of signal stations, the number of connections each station can
establish, and the number of departments.
Output
If it is impossible to connect the stations in such a way, print a single line containing “No”. Otherwise,
print “Yes” in the ﬁrst line, then print n lines, with the i-th line containing d numbers, denoting the d
stations that have connections with the i-th station. The d numbers should be sorted in ascending
order.
The label of all stations should be integers in the range [1, n]. If there is more than one solution, any one
of them will be accepted.
Page 10 of 20
Examples
12 3 2
3 2 2
The 2020 ICPC Asia Macau Regional Contest
University of Macau, Saturday May 29, 2021
standard input
standard output
Yes
2 5 8
1 3 6
2 4 7
3 5 8
1 4 6
2 5 7
3 6 8
1 4 7
10 11 12
9 11 12
9 10 12
9 10 11
No
Page 11 of 20
The 2020 ICPC Asia Macau Regional Contest
University of Macau, Saturday May 29, 2021
Problem G. Game on Sequence
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
6 seconds
512 megabytes
Grammy is playing a game with her roommate Alice on a sequence A with n non-negative integers
A1, A2, . . . , An. The rules of the game are described as follows.
1. They play the game by moving the single token on the sequence, initially the token is at position k.
2. Grammy takes the ﬁrst move, and they take moves alternatively.
3. In any move with the token at position i, the current player must move the token to the next position
j such that j > i and Aj diﬀers from Ai on at most one bit in binary representation.
4. The player who can’t make any legal move loses the game.
They play this game many times and the sequence can be modiﬁed many times. Grammy wants to ask
you for some initial states who will win the game if both play optimally.
Input
The ﬁrst line of input contains 2 integers n and m (1 ≤ n, m ≤ 200 000), denoting the length of the
sequence and the number of operations.
The second line contains n integers A1, A2, . . . , An (0 ≤ Ai ≤ 255), denoting the sequence A.
The next m lines each contains 2 integers op (1 ≤ op ≤ 2) and k, denoting each operation:
• op = 1 means a modiﬁcation on the sequence. Grammy will append an integer k (0 ≤ k ≤ 255) at
the end of the sequence so the sequence becomes A1, A2, . . . , AN +1 where N is the current length
of the sequence before modiﬁcation.
• op = 2 means a new game starts with the token at position k (1 ≤ k ≤ N ), where N is the current
length of the sequence. You need to predict the winner of this game.
Output
For each operation with op = 2, output one line containing “Grammy” if Grammy will win, or “Alice” if
Alice will win when they play optimally.
Example
5 5
1 2 3 4 5
1 6
2 5
1 7
2 5
2 1
standard input
standard output
Alice
Grammy
Alice
Page 12 of 20
The 2020 ICPC Asia Macau Regional Contest
University of Macau, Saturday May 29, 2021
Problem H. Fly Me To The Moon
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
4 seconds
512 megabytes
In order to unravel the mystery of their life experience, Nasa and Tsukasa plan to ﬂy to the Moon with the
help of spacecrafts from the Earth. When calculating and simulating the ﬂight orbit of the spacecrafts,
they assume that the Earth is located at (0, 0) and the Moon is located at (1000, 1000) in the universe.
Although the whole journey is so long and diﬃcult, thanks to advanced aerospace technology, there are
space stations at all positions with integer coordinates except the Earth and the Moon in the universe.
So they can take a break on their long journey and interchange other spacecrafts in these stations.
There are n types of brand new spacecrafts in each space station, and the i-th type of spacecrafts can
take di units of fuels and always ﬂy towards the Moon for reducing cost. More precisely, they can sail
from (x, y) to (x + dx, y + dy), where dx and dy are non-negative integers and 0 < dx2 + dy2 ≤ d2
i , with
the i-th type of spacecrafts.
During the journey, they can choose whether to land on some space stations and have a rest. Note that if
they choose to take a break in a space station, they will change to a new spacecraft in that space station
when they set oﬀ.
However, recently m space stations are closed for maintenance, and they cannot stay on these closed
stations. Also the spacecrafts in these closed stations are not available, too. Out of concerns about this
matter, Nasa is worried whether they could reach the moon successfully.
Therefore, they turn to seek your assistance. You need to help them calculate the number of diﬀerent
ways to ﬂy to the Moon. Since the answer may be too large, you only need to output the answer modulo
998 244 353. Note that two ways are considered diﬀerent if there exists a stage such that they choose two
diﬀerent types of spacecraft or ﬂy towards two diﬀerent space stations.
Input
The ﬁrst line of the input contains two integers n (1 ≤ n ≤ 1000) and m (0 ≤ m ≤ 1000), indicating the
number of spacecrafts in each space station and the number of closed space stations in the universe.
Then the second line contains n integers d1, d2, · · · , dn (1 ≤ di ≤ 1000), indicating the units of fuels that
each type of spacecrafts can take.
Each of the following m lines contain two integers x and y (0 ≤ x, y ≤ 1000), indicating the space station
at (x, y) is closed. It is guaranteed that the given m locations are not the same as the locations of the
Earth and the Moon and they are pairwise distinct.
Output
Output the number of diﬀerent ways to ﬂy to the Moon modulo 998 244 353.
Examples
1 0
1
1 1
1
500 500
1 0
2
standard input
standard output
472799582
447362327
277036758
Page 13 of 20
The 2020 ICPC Asia Macau Regional Contest
University of Macau, Saturday May 29, 2021
Note
(cid:1).
For the ﬁrst sample case, the answer is (-)2000
1000
For the second sample case, the answer is (-)2000
1000
Note that (-)n
k
.
(cid:1) is a binomial coeﬃcient, which gives the number of k-element subsets of an n-element set.
(cid:1) − (-)1000
500
(cid:1)2
Page 14 of 20
The 2020 ICPC Asia Macau Regional Contest
University of Macau, Saturday May 29, 2021
Problem I. Nim Cheater
standard input
standard output
4 seconds
8 megabytes
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
The memory limit of this problem (8 megabytes) is unusual!
Alice and Bob are playing the Nim game. In this game, there are several piles of stones, where each pile
may contain multiple stones. Two players take turns to remove stones. The player who can’t take any
legal move ﬁrst loses. In each move, the player can select a pile of stones, then remove a positive number
of stones from it.
They will play n games in the next n days, one game per day. Initially, there are no piles of stones. On
the i-th day, exactly one event will happen, and then they will play a new game. Alice always takes moves
ﬁrst, and both of the players will play optimally. Bob wants to win the game by cheating. Before each
game, Bob can pay to delete several piles of stones such that Alice can never win. And after each game,
Bob will restore all the deleted piles back.
On each day, one of the following two events will happen:
• “ADD a[i] b[i]” (1 ≤ a[i] < 16 384, 1 ≤ b[i] ≤ 100 000): Alice puts a new pile of a[i] stones as the
rightmost pile, which will cost Bob b[i] dollars to delete it.
• “DEL” : Alice removes the rightmost pile. It is guaranteed that such pile always exists.
You are the best friend of Bob, please help Bob determine which piles of stones to delete for each game
such that the total cheating cost is minimized. Note that Bob can always win by deleting all the piles.
Input
The input contains only a single case.
The ﬁrst line of the input contains a single integer n (1 ≤ n ≤ 40 000), denoting the number of days.
Each of the next n lines describes an event, the i-th of which denotes the event happened on the i-th day.
It is guaranteed that the number of “ADD” events will never exceed 20 000.
Output
Print n lines, where the k-th (1 ≤ k ≤ n) line contains a single integer, the minimum number of dollars
that Bob needs to pay on the k-th day.
Example
7
ADD 3 10
ADD 2 4
ADD 1 5
ADD 2 1
DEL
DEL
ADD 3 5
standard input
standard output
10
14
0
1
0
14
4
Page 15 of 20
The 2020 ICPC Asia Macau Regional Contest
University of Macau, Saturday May 29, 2021
Problem J. Jewel Grab
standard input
standard output
3 seconds
512 megabytes
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
The museum in Byteland has n jewels on display. These jewels are arranged in a row, labeled by 1, 2, . . . , n
from left to right. Every precious stone is of one of n distinct colors. The color of the jewel in the i-th
leftmost place is ci while the value of it is vi.
Grammy, the master thief, aims to steal some jewels from this museum. The museum is secured by some
quite expensive alarms that unfortunately can not be hacked.
Grammy invented a device: a robotic hand that can grab some jewels without triggering any of the alarms.
The hand will start at the s-th leftmost place, moving right one by one, taking all the jewels lying below
the hand in the whole grab procedure (including the s-th jewel), and ﬁnish at any place Grammy likes.
Grammy could easily take all the jewels using the device, but she knows that the more she takes, the
harder it will be to get rid of them. She decided that the safest way is to take a set of jewels such that
no two taken jewels share the same color. But soon she realized that in such a way she would miss many
jewels, so she would like to control the device to skip no more than k jewels in total, in such a way the
skipped jewels will not be taken.
Grammy lost most of her money betting on programming contests. So she may do the grab many times.
There will be m events of two types, detailed below:
• “1 x c v” (1 ≤ x ≤ n, 1 ≤ c ≤ n, 1 ≤ v ≤ 109): The museum replaces the jewel at the x-th leftmost
place with a jewel whose color and value are c and v respectively.
• “2 s k” (1 ≤ s ≤ n, 0 ≤ k ≤ 10): Grammy plans to do a new grab. She will control the hand to
start at the s-th leftmost place, and will skip no more than k jewels. Please write a program to
compute the maximum total value of jewels she can take in this grab. Note that the museum will
always put backup jewels to all the stolen places before the next event.
Input
The input contains only a single case.
The ﬁrst line of the input contains two integers n and m (1 ≤ n, m ≤ 200 000), denoting the number of
jewels and the number of events.
In the next n lines, the i-th line (1 ≤ i ≤ n) contains two integers ci and vi (1 ≤ ci ≤ n, 1 ≤ vi ≤ 109),
describing the i-th jewel.
Each of the next m lines describes an event in formats described in the statement above.
Output
For each event of the second type, print a single line containing an integer, the maximum total value of
jewels that can be achieved.
Page 16 of 20
The 2020 ICPC Asia Macau Regional Contest
University of Macau, Saturday May 29, 2021
standard input
standard output
8
8
12
3
9
Example
5 6
1 3
2 4
3 1
2 2
3 5
2 1 0
2 1 1
2 1 2
1 4 3 3
2 3 1
2 2 2
Page 17 of 20
The 2020 ICPC Asia Macau Regional Contest
University of Macau, Saturday May 29, 2021
Problem K. Candy Ads
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
2 seconds
512 megabytes
The Ingenious Candy Processing Company (ICPC) recently hits the market with a new kind of candy. The
ICPC is planning to display n advertisement posters on the screen at the center of the market, labeled by
1, 2, · · · , n. The screen consists of multiple pixels, and each ad poster will occupy w × h pixels. Speciﬁcally,
the k-th ad poster will occupy all the pixels (i, j) such that xk ≤ i ≤ xk + w − 1 and yk ≤ j ≤ yk + h − 1
from the morning of the lk-th day to the night of the rk-th day.
Picture from Wikimedia Commons
You are a middleman in the market. Your job is to determine which ad posters to be accepted such that
no two ad posters will occupy the same pixel at the same time. You are given extra m requests from the
ICPC, the k-th of which is that if both the ak-th ad poster and the bk-th ad poster are rejected, the ICPC
will cancel the whole trade.
Please determine which ad posters to display such that the trade won’t be canceled, or determine it is
impossible.
Input
The input contains only a single case.
The ﬁrst line of the input contains three integers n, w and h (1 ≤ n ≤ 50 000, 1 ≤ w, h ≤ 2 000), denoting
the number of ad posters and the size of each ad poster.
In the next n lines, the i-th line (1 ≤ i ≤ n) contains four integers li, ri, xi and yi (1 ≤ li ≤ ri ≤ 2 000,
1 ≤ xi, yi ≤ 2 000), describing the i-th ad poster.
In the next line, there contains a single integer m (0 ≤ m ≤ 100 000), denoting the number of requests.
In the next m lines, the i-th line (1 ≤ i ≤ m) contains two integers ai and bi (1 ≤ ai, bi ≤ n, ai (cid:54)= bi),
describing the i-th request.
Output
If it is impossible to make such a trade, print a single line containing “No”. Otherwise, print “Yes” in the
ﬁrst line, then print n digits in the second line, denoting the solution you ﬁnd. If the i-th ad poster is
accepted, the i-th digit should be ‘1’, and if it is rejected, the i-th digit should be ‘0’.
If there is more than one solution, any one of them will be accepted.
Page 18 of 20
The 2020 ICPC Asia Macau Regional Contest
University of Macau, Saturday May 29, 2021
standard input
standard output
Yes
10
No
Examples
2 2 2
1 2 1 1
2 3 2 2
1
1 2
3 2 2
1 2 1 1
1 3 1 2
2 3 2 2
3
1 2
2 3
1 3
Page 19 of 20
The 2020 ICPC Asia Macau Regional Contest
University of Macau, Saturday May 29, 2021
Problem L. Random Permutation
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
512 megabytes
An integer sequence with length n, denoted by a1, a2, · · · , an, is generated randomly, and the probability
of being 1, 2, · · · , n are all 1
n for each ai (i = 1, 2, · · · , n).
Your task is to calculate the expected number of permutations p1, p2, · · · , pn from 1 to n such that pi ≤ ai
holds for each i = 1, 2, · · · , n.
Input
The only line contains an integer n (1 ≤ n ≤ 50).
Output
Output the expected number of permutations satisfying the condition. Your answer is acceptable if its
absolute or relative error does not exceed 10−9.
Formally speaking, suppose that your output is x and the jury’s answer is y. Your output is accepted if
and only if
|x−y|
max(1,|y|) ≤ 10−9.
Examples
2
1.000000000000
3
1.333333333333
50
standard input
standard output
standard input
standard output
standard input
standard output
104147662762941310907813025277584020848013430.758061352192
Page 20 of 20
