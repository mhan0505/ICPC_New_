The 2020 ICPC Asia Shenyang Regional Programming Contest
Northeastern University, July 18, 2021 (Sunday)
Problem A. The Grand Tournament
standard input
standard output
Input ﬁle:
Output ﬁle:
Today, The First Grand Tournament of Automated Driving has oﬃcially commenced!
The experiment ﬁeld of this tournament is a rectangular region on a 2-dimensional plane, with axes parallel
to the coordinate axes. The bottom-left corner of the ﬁeld is at coordinate (xl, yl) while the top-right
corner is at coordinate (xr, yr). There are two segments A and B lying strictly inside the rectangle. The
two segments may share common points. There is also a car inside the rectangle, which can be regarded
as a point.
A subtask of this tournament requires that the distances between the car and the two segments must be
equal all the time during the movement. The distance between a point P and a segment Q is deﬁned as
the minimum Euclidean distance from P to any point on Q.
Figure 1: Explanation of the sample data.
Please write a program to ﬁnd the area of valid positions of the car.
Input
The input contains multiple cases. The ﬁrst line of the input contains a single integer T (1 ≤ T ≤ 105),
indicating the number of test cases.
For each case, the ﬁrst line of the input contains four integers xl, yl, xr, yr (−1 000 ≤ xl < xr ≤ 1 000,
−1 000 ≤ yl < yr ≤ 1 000), denoting the coordinates of the bottom-left and the top-right corners of the
rectangle. Each of the next two lines contains four integers x1, y1, x2, y2, denoting a segment that connects
(x1, y1) and (x2, y2), where x1, x2 ∈ (xl, xr) and y1, y2 ∈ (yl, yr).
For each case, it is guaranteed that the two endpoints of each segment do not coincide.
Output
For each test case, print a single line containing a single real number, the area of valid positions of the
car. Your answer will be considered correct if the absolute or relative error does not exceed 10−9.
Formally, if your answer is a and the jury’s answer is b, then your answer will be considered correct if and
only if
|a−b|
max{1,|b|} ≤ 10−9.
Page 1 of 18
The 2020 ICPC Asia Shenyang Regional Programming Contest
Northeastern University, July 18, 2021 (Sunday)
standard input
standard output
0.000000000000000
1.000000000000000
Example
2
0 0 3 3
1 1 1 2
2 1 2 2
0 0 3 3
1 1 1 2
1 2 2 2
Page 2 of 18
The 2020 ICPC Asia Shenyang Regional Programming Contest
Northeastern University, July 18, 2021 (Sunday)
Problem B. Whispers of the Old Gods
Input ﬁle:
Output ﬁle:
standard input
standard output
Legend has it that the Old Gods’ voices are dread whispers that no mere mortal can hope to resist. And
now, the time of their awakening draws near. Will you head their whispers at your ear?
We may represent a whisper by a sequence of digits. And surprisingly, the whispers of the Old Gods can
be characterized by a regular expression (). The syntax of a regular expression is shown below
(in Backus-Naur form):
 ::=  
|  "|" 
|  "+"
| 
 ::= 
| "["  "]"
| "("  ")"
where  is any single digit (0, 1, ..., 9) and  is any nonempty sequence of
digits. In case of any ambiguity, the positive closure ( "+") has the highest precedence, which is
followed by the concatenation ( ), and the alternation ( "|" ) has the
lowest precedence. For example, the regular expression 1|23+ should be parsed as (1|(2(3+))).
Every regular expression R recognizes a set of digit strings, denoted L(R), which is deﬁned as follows:
• L(R1R2) = {s ◦ t|s ∈ L(R1), t ∈ L(R2)}, where R1, R2 are regular expressions and ◦ means string
concatenation;
• L(R1|R2) = L(R1) ∪ L(R2), where R1, R2 are regular expressions;
• L(R+) = (cid:83)∞
i=1{si|s ∈ L(R)}, where si = s ◦ si−1 (i > 1) and s1 = s;
• the regular expression d (where d is any single digit) recognizes the single digit d;
• the regular expression [s] (where s is any nonempty sequence of digits) recognizes any single digit
appearing in s;
• parenthesizing a regular expression doesn’t change the set it recognizes, i.e., L((R)) = L(R).
Given a regular expression describing the whispers of the Old Gods and a whisper you heard last night,
you wonder how close is the whisper you heard to the Old Gods’. Speciﬁcally, you want to know the
minimum number of changes to make it recognized by the regular expression. There are three kinds of
changes to the whisper:
• inserting a single digit at any position;
• removing any single digit;
• replacing any single digit with any other digit.
For example, let the regular expression be (5|6+)[12]3+, and the sequence of digits you’ve heard be
4334. One possible way to make minimum number of changes to make the digit sequence recognized by
the regular expression is 4334 -> 54334 -> 52334 -> 5233.
Page 3 of 18
The 2020 ICPC Asia Shenyang Regional Programming Contest
Northeastern University, July 18, 2021 (Sunday)
Input
The input contains two lines.
The ﬁrst line of the input is the regular expression R characterizing the whispers of the Old Gods, which
contains at most 5 000 characters. The regular expression is syntactically correct and contains no character
other than digits, |, [, ], (, ), and +.
The second line is a nonempty digital sequence with at most 104 digits, denoting the whisper you’ve
heard.
Output
Print a single integer, denoting the minimum number of changes you could make to the whisper, such
that it can be recognized by the regular expression.
Examples
standard input
standard output
(5|6+)[12]3+
4334
[12](3+|4+)+
2345
(234|25)+
2442342523535
3
1
3
Page 4 of 18
The 2020 ICPC Asia Shenyang Regional Programming Contest
Northeastern University, July 18, 2021 (Sunday)
Problem C. Mean Streets of Gadgetzan
Input ﬁle:
Output ﬁle:
standard input
standard output
Despite being a city of opportunity, Gadgetzan is a place where gangs rule the streets.
Recently, a group of robbers broke the exterior wall of the First Bank of Gadgetzan and stole several crates
of jade antiques. The bank’s owner has just posted an announcement in Gadgetzan Gazette, oﬀering a
great quantity of arcane dust and many unused decks for the capture of perpetrators.
You, as a famous detective in Gadgetzan, have collected several testimonies from witnesses. Here is how
these testimonies may look like.
“Kazakus was not at home on the day of the robbery.”
“If the courier was at home, so was the Kazakus.”
“If Kazakus and the courier were at home that day, then the Kazakus must not be the robber.”
Generically, each testimony is in one of the following four forms:
Unconditional Aﬃrmation This kind of testimony asserts that some proposition is true.
Unconditioanl Denial This kind of testimony asserts that some proposition is false.
Conditional Aﬃrmation This kind of testimony asserts that some proposition is true if several propo-
sitions (called the antecedents) are true.
Conditional Denial This kind of testimony asserts that some proposition is false if several propositions
are true.
Note that every proposition is either true or false.
Having collected these testimonies, you are going to solve the mystery. You want to ﬁnd out if these
testimonies conﬂict with each other. And if not, you want to ﬁgure out the truth of this incidence; that
is, you want to identify the truth of each proposition, such that all testimonies are valid.
Input
The ﬁrst line of input contains a single integer n, m (1 ≤ n, m ≤ 106), denoting the number of testimonies,
and the number of propositions that may involve in the testimonies. The propositions are numbered 1
through m.
Then follow n lines, specifying these testimonies. Each line represents a testimony and is in the following
format.
Unconditional Aﬃrmation The line contains a single integer, the number of the proposition to con-
ﬁrm.
Unconditioanl Denial The line contains a single integer preceded with an exclamation mark (!).
Conditional Aﬃrmation The line starts with a list of integers denoting the numbers of antecedents,
followed by the -> symbol, and ends with an integer denoting the proposition to conﬁrm.
Conditional Denial The line starts with a list of integers denoting the numbers of antecedents, followed
by the -> symbol, and ends with an integer preceded with an exclamation mark denoting the
consequent proposition to deny.
Page 5 of 18
The 2020 ICPC Asia Shenyang Regional Programming Contest
Northeastern University, July 18, 2021 (Sunday)
Note that there is exactly one space between the numbers and before and after the -> symbol, but there
is no space after the exclamation mark.
It is guaranteed that the antecedents of a conditional testimony are distinct and do not contain the
consequent. Also, the total number of antecedents in all conditional testimonies does not exceed 106.
Output
If these testimonies conﬂict with each other, print conflict in a single line. Otherwise, print m characters
without spacing, each being either T (representing true) or F (representing false), denoting the truth
assignment to these propositions respecting the testimonies. If there are multiple possible assignments,
any assignment is acceptable.
standard input
standard output
FFT
conflict
Examples
3 3
!1
2 -> 1
1 2 -> !3
6 4
1 -> 2
1 3 -> !2
1 -> 3
4 -> 2
1
2 3 4 -> !1
Page 6 of 18
The 2020 ICPC Asia Shenyang Regional Programming Contest
Northeastern University, July 18, 2021 (Sunday)
Problem D. Journey to Un’Goro
Input ﬁle:
Output ﬁle:
standard input
standard output
Recently, you’ve taken a trip to Un’Goro.
A small road in Un’Goro has attracted your eyes. The road consists of n steps, each colored either red or
blue.
When you go from the ith step to the jth, you count the number of red steps you’ve stepped. You will
be satisﬁed if the number is odd.
“What is the maximum number of pairs (i, j) (1 ≤ i ≤ j ≤ n), such that I’ll be satisﬁed if I walk from
the ith step to the jth?” you wonder. Also, how to construct all colorings such that the number of pairs
is maximized?
Input
The only line contains an integer n (1 ≤ n ≤ 105), indicating the number of steps of the road.
Output
Output an integer in the ﬁrst line, denoting the maximum number of pairs that make you satisﬁed.
Each of the following several lines contains a string with length n that represents a coloring scheme, in
lexicographically ascending order. The ith character is the color of the ith step, where r is for red and b
for blue.
If there are more than 100 diﬀerent colorings, just ﬁnd the lexicographically smallest 100 colorings.
Note that in lexicographical order, b is ordered before r.
Examples
standard input
standard output
1
2
3
1
r
2
br
rb
rr
4
brb
rbr
rrr
Page 7 of 18
The 2020 ICPC Asia Shenyang Regional Programming Contest
Northeastern University, July 18, 2021 (Sunday)
Problem E. Knights of the Frozen Throne
Input ﬁle:
Output ﬁle:
standard input
standard output
Knights of the Frozen Throne is a famous online game developed and published by ICPC Entertainment,
Inc.
A single server called Zeus Super Computer (ZSC) handles all requests from all players of the game.
Originally, all players’ data is stored in ZSC’s memory so that the server can respond to a request without
querying the database. However, this design hardly scales as the game becomes more and more popular.
As a great engineer in ICPC Entertainment, Tom wants to help the company save costs by using an
awesome database with a very large capacity. After some investigation, Tom discovers the behavior
patterns of all players, and he can accurately predict when a player will send a request. Now it’s time to
deploy his optimization design: time-based caching.
To introduce the time-based caching policy, instead of holding all players’ data in memory all the time,
a player’s data is retained in memory only for a while, and ZSC will drop this player’s data if he doesn’t
send any request for some time. Speciﬁcally, when the request from one player comes,
• if the player’s data is not in memory, ZSC loads his data into memory and records the last request
time of the player;
• if the player’s data is already in memory, ZSC responds to this request immediately, then updates
the last request time of the player.
Also, ZSC would drop a player’s data from memory if X seconds (X is a positive integer parameter to
be determined) have elapsed since his last request. In particular, if a request is sent exactly X seconds
after the player’s last request time, ZSC does have to load the player’s data into memory. Initially, ZSC’s
memory is empty.
Tom wants you to help him determine the best positive integer X such that the total cost is minimized.
As for the cost of CPU and memory, it costs a dollars for ZSC to hold one player’s data in memory for
one second. ZSC’s CPU is pretty powerful, and it costs i · bi if i players’ data is loaded in one second.
Input
The input starts with a line of a single integer m (1 ≤ m ≤ 105), indicating the number of game players.
Then follow m lines, specifying the predicted requests of the players. Each of them begins with a single
integer k (1 ≤ k ≤ 5 × 105), denoting the number of requests player i will send. The remaining k integers
p1, p2, · · · , pk (1 ≤ p1 ≤ p2 ≤ · · · ≤ pk ≤ 109) are the times(in second) predicted by Tom that the player
will send request to ZSC. It is guaranteed that the total number of requests sent by all players does not
exceed 5 × 105.
The next line contains an integer a (1 ≤ a ≤ 104), the cost for ZSC to hold one player’s data in memory
for one second.
The last line contains m integers b1, b2, · · · , bm (1 ≤ bi ≤ 109), the cost of loading one player’s data if i
players’ data is loaded in one second.
Output
Print two integers in the ﬁrst line, denoting the minimum total cost and the number of diﬀerent positive
integers X that can achieve this minimum cost. Then list all these values of X in increasing order in the
second line.
It can be proved that there are ﬁnitely many diﬀerent positive integers X, such that the total cost is
minimized.
Page 8 of 18
The 2020 ICPC Asia Shenyang Regional Programming Contest
Northeastern University, July 18, 2021 (Sunday)
Examples
standard input
standard output
53 2
3 4
55 1
1
4
3 1 4 5
2 2 4
4 2 4 7 8
6 1 3 5 7 8 10
1
2 4 6 5
3
3 1 1 4
5 1 4 4 5 7
3 3 4 5
2
6 4 3
Note
The total cost of diﬀerent values of X is shown in Figure 2.
Figure 2: The ﬁrst sample data.
Page 9 of 18
The 2020 ICPC Asia Shenyang Regional Programming Contest
Northeastern University, July 18, 2021 (Sunday)
Problem F. Kobolds and Catacombs
standard input
standard output
Input ﬁle:
Output ﬁle:
Kobolds are rat-like, candle-loving cave folk, digging deep beneath the surface for millennia. Today, they
gather together in a queue to explore yet another tunnel in their catacombs!
But just before the glorious movement initiates, they have to arrange themselves in non-descending
heights. The shortest is always the leader digging small holes, and the followers swelling it.
The kobolds are hyperactive; they like to move here and there. To make the arrangement easier, they
decide to group themselves into consecutive groups ﬁrst, then reorder in each group.
What’s the maximum number of consecutive groups they can be partitioned into, such that after reordering
the kobolds in each group in non-descending order, the entire queue is non-descending?
For example, given a queue of kobolds of heights [1, 3, 2, 7, 4], we can group them into three con-
secutive groups ([1] [3, 2] [7, 4]), such that after reordering each group, the entire queue can be
non-descending.
Input
The ﬁrst line of the input contains a single integer n (1 ≤ n ≤ 106), denoting the number of kobolds.
The second line contains n integers a1, a2, . . . , an (1 ≤ ai ≤ 109), representing the heights of the kobolds
in the queue.
Output
Print a single integer, denoting the maximum number of groups.
Example
5
1 3 2 7 4
standard input
standard output
3
Page 10 of 18
The 2020 ICPC Asia Shenyang Regional Programming Contest
Northeastern University, July 18, 2021 (Sunday)
Problem G. The Witchwood
Input ﬁle:
Output ﬁle:
standard input
standard output
Shenyang’s night fair culture is developed very well. Every time Bob comes to Shenyang, he will deﬁnitely
go to a night fair called The Witchwood. There are n snack stalls in The Witchwood, the ith of which
gives him ai pleasure.
Bob’s stomach allows him to eat k snack stalls at most. So Bob wants to know the maximum pleasure
he can get after visiting the night market.
Input
The ﬁrst line of input contains two integers n (1 ≤ n ≤ 1000) and k (1 ≤ k ≤ n), indicating the number
of snack stalls and the capacity of Bob’s stomach.
The second line of input contains n integers a1, a2, . . . , an (1 ≤ ai ≤ 109), the ith of which indicates the
pleasure of the ith snack stall.
Output
Print one integer denoting the maximum pleasure Bob can get.
Example
5 2
9 8 10 2 4
standard input
standard output
19
Page 11 of 18
The 2020 ICPC Asia Shenyang Regional Programming Contest
Northeastern University, July 18, 2021 (Sunday)
Problem H. The Boomsday Project
Input ﬁle:
Output ﬁle:
standard input
standard output
Aloha is a poor guy who likes riding a bike. But he is too poor to aﬀord a bicycle.
Recently, the Boom’s bike-sharing service entered his school. It only costs r yuan for every single rent of
a bicycle. From then on, Aloha could rent a bike and enjoy the speed and passion of riding.
The Boom’s company has launched a promotion program named the Boomsday Project. In this program,
users can buy discount cards with several free rents and a valid period. For example, after purchasing
a discount card with k free rents and d days of valid time, one doesn’t need to pay extra fees for the
following k rents in the next d days. Note that, no matter when the card is bought on day t, it will always
expire at the end of day t + d − 1. Also, any new discount card overrides the previous one even if it is still
valid, i.e., the remaining free rents of the previous discount card are voided immediately when the new
discount card is purchased.
There are n diﬀerent types of discount cards in the Boomsday Project. A card of ith type with ki free
rents and a valid period of di days costs ci yuan. One can buy any type of discount card unlimited times.
Given the rental records, Aloha wants to know the minimum money he has to pay, provided that he takes
the best strategy.
Input
The ﬁrst line of input contains three integers n, m, r (1 ≤ n ≤ 500, 1 ≤ m ≤ 105, 1 ≤ r ≤ 109), denoting
the number of discount card types, the number of rental records, and the price of a single rent.
Then follow n lines, specifying the n types of discount cards. The ith line contains three integers di, ki, ci
(1 ≤ di, ki, ci ≤ 109), denoting the valid period, the number of free rents, and the price of a discount card
of type i.
The last m lines describe Aloha’s rental records. The ith of them contains two integers pi, qi
(0 ≤ pi ≤ 109, 0 ≤ qi ≤ 3 × 105, (cid:80)m
i=1 qi ≤ 3 × 105), representing that Aloha would rent bikes qi
times on Day pi. It is guaranteed that p1, p2, · · · , pm are distinct.
Output
Print one integer in a line, denoting the minimum money Aloha has to pay if he adopts the best strategy.
Examples
2 1 10
1 3 12
1 2 9
1 10
2 4 10
1 3 12
1 2 9
1 3
2 3
3 3
4 1
standard input
standard output
42
45
Page 12 of 18
The 2020 ICPC Asia Shenyang Regional Programming Contest
Northeastern University, July 18, 2021 (Sunday)
Problem I. Rise of Shadows
Input ﬁle:
Output ﬁle:
standard input
standard output
Azeroth is a world full of fantasy. In Azeroth, there are H hours in a day and M minutes in an hour.
You found a clock made from Azeroth. The clock has two hands — the hour hand and the minute hand.
The two hands point to the same direction at the start of a day. Either hand rotates at a constant speed.
The hour hand goes around a full circle in H hours and the minute hand goes around a full circle in M
minutes. Surprisingly, it is night in Azeroth if and only if the angle between the two hands is less than or
equal to α.
Now you’re wondering, given α = 2πA
of the day) are there, such that the angle between the two hands is less than or equal to α.
HM , how many integral moments (i.e., integer minutes since the start
Input
The only line of the input contains three integers H, M (2 ≤ H, M ≤ 109) and A (0 ≤ A ≤ HM
2 ),
representing the number of hours in a day and the number of minutes in an hour, and the limit of the
angle in radians, respectively.
Output
Print an integer representing the answer.
Examples
5 5 4
3 5 1
standard input
standard output
9
3
Page 13 of 18
The 2020 ICPC Asia Shenyang Regional Programming Contest
Northeastern University, July 18, 2021 (Sunday)
Problem J. Descent of Dragons
Input ﬁle:
Output ﬁle:
standard input
standard output
Hey, look, what’s that? It’s dragons in dragons’ descent!
There are n dragons in a row, indexed 1 through n. Every dragon has a level, and initially, every dragon
is of level 0.
You are a hero of the league of explorers. And your task is to counter the attack of the league of evil.
You are training the dragons in peacetime. When the villains launched a battle, you have to select the
best dragon to defend.
Speciﬁcally, you have to process q events in order. Each event has one of the following types.
Training Given l, r, x, for all dragons of level x with indices between l to r inclusive, increase their levels
to x + 1;
Defense Given l, r, ﬁnd the maximum level of dragons with indices between l to r inclusive.
Input
The ﬁrst line contains two integers n, q (1 ≤ n, q ≤ 5 × 105), representing the length of the sequence and
the number of queries.
The next q lines contain the queries in order, one per line. Each line may either contain four integers
1, l, r, x (1 ≤ l ≤ r ≤ n, 0 ≤ x ≤ 5×105), denoting a training event; or three integers 2, l, r (1 ≤ l ≤ r ≤ n),
denoting a defense event. It is guaranteed that there is at least one defense event in the input.
Output
For each defense event, print the result in a line.
standard input
standard output
0
3
Example
5 5
1 3 5 0
1 1 4 1
1 1 5 2
2 2 2
2 4 5
Page 14 of 18
The 2020 ICPC Asia Shenyang Regional Programming Contest
Northeastern University, July 18, 2021 (Sunday)
Problem K. Scholomance Academy
Input ﬁle:
Output ﬁle:
standard input
standard output
As a student of the Scholomance Academy, you are studying a course called Machine Learning. You are
currently working on your course project: training a binary classiﬁer.
A binary classiﬁer is an algorithm that predicts the classes of instances, which may be positive (+) or
negative (-). A typical binary classiﬁer consists of a scoring function S that gives a score for every instance
and a threshold θ that determines the category. Speciﬁcally, if the score of an instance S(x) ≥ θ, then
the instance x is classiﬁed as positive; otherwise, it is classiﬁed as negative. Clearly, choosing diﬀerent
thresholds may yield diﬀerent classiﬁers.
Of course, a binary classiﬁer may have misclassiﬁcation:
negative (false negative) or classify a negative instance as positive (false positive).
it could either classify a positive instance as
Actual class
Positive
Negative
Predicted class
Positive
Negative
True positive (TP ) False negative (FN )
False positive (FP ) True negative (TN )
Table 1: Predicted classes and actual classes.
Given a dataset and a classiﬁer, we may deﬁne the true positive rate (TPR) and the false positive rate
(FPR) as follows:
TPR =
#TP
#TP + #FN
, FPR =
#FP
#TN + #FP
where #TP is the number of true positives in the dataset; #FP , #TN , #FN are deﬁned likewise.
Now you have trained a scoring function, and you want to evaluate the performance of your classiﬁer.
The classiﬁer may exhibit diﬀerent TPR and FPR if we change the threshold θ. Let TPR(θ), FPR(θ) be
the TPR, FPR when the threshold is θ, deﬁne the area under curve (AUC) as
AUC =
(cid:90) 1
0
max
θ∈R
{TPR(θ)|FPR(θ) ≤ r}dr
where the integrand, called receiver operating characteristic (ROC), means the maximum possible of TPR
given that FPR ≤ r.
Given the actual classes and predicted scores of the instances in a dataset, can you compute the AUC of
your classiﬁer?
For example, consider the third test data. If we set threshold θ = 30, there are 3 true positives, 2 false
positives, 2 true negatives, and 1 false negative; hence, TPR(30) = 0.75 and FPR(30) = 0.5. Also, as θ
varies, we may plot the ROC curve and compute the AUC accordingly, as shown in Figure 3.
Input
The ﬁrst line contains a single integer n (2 ≤ n ≤ 106), the number of instances in the dataset. Then
follow n lines, each line containing a character c ∈ {+, -} and an integer s (1 ≤ s ≤ 109), denoting the
actual class and the predicted score of an instance.
It is guaranteed that there is at least one instance of either class.
Output
Print the AUC of your classiﬁer within an absolute error of no more than 10−9.
Page 15 of 18
The 2020 ICPC Asia Shenyang Regional Programming Contest
Northeastern University, July 18, 2021 (Sunday)
Figure 3: ROC and AUC of the third sample data.
Examples
3
+ 2
- 3
- 1
6
+ 7
- 2
- 5
+ 4
- 2
+ 6
8
+ 34
+ 33
+ 26
- 34
- 38
+ 39
- 7
- 27
standard input
standard output
0.5
0.888888888888889
0.5625
Page 16 of 18
0.00.20.40.60.81.0FPR0.00.20.40.60.81.0TPRThe 2020 ICPC Asia Shenyang Regional Programming Contest
Northeastern University, July 18, 2021 (Sunday)
Problem L. Forged in the Barrens
Input ﬁle:
Output ﬁle:
standard input
standard output
Beacon towers are built throughout the Barrens. There was once a time when there were n beacon towers
built from west to east for defending against the invaders. The altitude of the i-th beacon tower, based
on historical records, is ai.
The defenders divide strategically all beacon towers into k parts where each part contains several, but at
least one, consecutive beacon towers. The scale of an individual part is given by the diﬀerence between
the highest and the lowest altitudes of beacon towers, and the most sensible partition maximizes the sum
of scales of all parts.
As a historian, you are dying to know the maximum sums of scales for every k = 1, 2, . . . , n.
Input
The ﬁrst line contains an integer n (1 ≤ n ≤ 2 × 105), denoting the number of beacon towers throughout
the Barrens.
The second line contains n integers a1, a2, . . . , an (1 ≤ ai ≤ 109) is the altitudes of the beacon towers in
order.
Output
Output n lines, the ith of which contains an integer indicating the maximum sum for k = i.
Examples
5
1 2 3 4 5
5
1 2 1 2 1
standard input
standard output
4
3
2
1
0
1
2
2
1
0
Page 17 of 18
The 2020 ICPC Asia Shenyang Regional Programming Contest
Northeastern University, July 18, 2021 (Sunday)
Problem M. United in Stormwind
standard input
standard output
Input ﬁle:
Output ﬁle:
The adventurers gather together in the majestic capital city, Stormwind, for a referendum about the
future of their alliance. The referendum contains m questions, and each question has two options, A and
B.
After collecting the results of the referendum, the alliance received n survey results. When sorting out
the results, Alice comes up with a special idea. She thinks that a nonempty subset of questions is
discriminative if there are at least k pairs of results diﬀerent in at least one of the questions in the set.
She wants to know the number of diﬀerent discriminative subsets of questions. Can you help Alice solve
this problem?
Input
The ﬁrst line contains three integers n, m, k (1 ≤ n ≤ 2 × 105, 1 ≤ m ≤ 20, 1 ≤ k ≤ n(n−1)
in the problem statement.
2
), as speciﬁed
Each of the following n lines contains a string of length m, which contains only A and B, indicating the
answer to each question in the referendum results.
Output
Output a single integer that represents the number of diﬀerent discriminative subsets of questions.
Examples
2 2 1
AA
BB
2 2 1
AA
AB
standard input
standard output
3
2
Page 18 of 18
