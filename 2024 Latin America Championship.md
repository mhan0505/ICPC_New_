Contest Session
March 17, 2024
This problem set contains 12 problems; pages are numbered from 1 to 21.
v1.0
General information
Unless otherwise stated, the following conditions hold for all problems.
Program name
1. Your solution must be called codename.c, codename.cpp, codename.java, codename.kt, code-
name.py3, where codename is the capital letter which identiﬁes the problem.
Input
1. The input must be read from standard input.
2. The input consists of a single test case, which is described using a number of lines that depends
on the problem. No extra data appear in the input.
3. When a line of data contains several values, they are separated by single spaces. No other spaces
appear in the input. There are no empty lines.
4. The English alphabet is used. There are no letters with tildes, accents, diaereses or other diacrit-
ical marks (˜n, ˜A, ´e, `I, ˆo, ¨U, ¸c, etcetera).
5. Every line, including the last one, has the usual end-of-line mark.
Output
1. The output must be written to standard output.
2. The result of the test case must appear in the output using a number of lines that depends on
the problem. No extra data should appear in the output.
3. When a line of results contains several values, they must be separated by single spaces. No other
spaces should appear in the output. There should be no empty lines.
4. The English alphabet must be used. There should be no letters with tildes, accents, diaereses or
other diacritical marks (˜n, ˜A, ´e, `I, ˆo, ¨U, ¸c, etcetera).
5. Every line, including the last one, must have the usual end-of-line mark.
Problem A
 – Almost Aligned
Author : Daniel Bossle, Brasil
A meteor shower is about to happen! As the enthusiastic astronomy photographer that you
are, you want to take a single picture of all the meteors that will be part of the phenomenon.
Not only that, you want to take the best possible picture. You know that the smaller the area
of the photo, the better the picture. But how small can you make the picture to capture them
all?
You can take a picture of any rectangular region of your camera’s view, but you cannot rotate
the camera. That is, your photo can be any axis-aligned rectangle. The challenge? The
meteors are constantly moving. Think of time (t) as the number of seconds that have passed
since the start of the meteor shower. Your goal is to ﬁnd a non-negative value of t at which
you can capture every single meteor with the smallest possible rectangle. A photo captures all
the meteors within the rectangle, including those on the border.
Input
The ﬁrst line contains an integer N (1 ≤ N ≤ 106) indicating the number of meteors.
Each of the next N lines describes a meteor with four integers X, Y , VX and VY (−109 ≤
X, Y, VX , VY ≤ 109), representing the location and velocity of the meteor, as seen by your
camera. This means that at any time t ≥ 0 the coordinates of the meteor are (X + t · VX , Y +
t · VY ). If t < 0 the location of the meteor is undeﬁned.
Output
Output a single line with the minimum area of an axis-aligned rectangle containing all the
meteors at a time t ≥ 0. The output must have an absolute or relative error of at most 10−9.
Sample input 1
4
0 0 10 10
0 0 10 10
10 10 -10 -10
10 0 -20 0
Sample output 1
22.2222222222222
Sample input 2
Sample output 2
3
0 -1 0 2
1 1 1 1
-1 1 -1 1
0
Sample input 3
Sample output 3
3
0 -1 0 -2
1 1 1 1
-1 1 -1 1
4
The 2024 ICPC Latin America Championship – Problem A – Almost Aligned
1
Sample input 4
Sample output 4
1
0 0 0 0
0
The 2024 ICPC Latin America Championship – Problem A – Almost Aligned
2
Problem B
 – Beating the Record
Author : Agust´ın Santiago Guti´errez, Argentina
Speedy Greedy is a professional speedrunner: they play a videogame repeatedly, with the aim
of ﬁnishing it as quickly as possible.
The game that Speedy Greedy is currently tackling consists of N levels, numbered sequentially
from 1 to N . Although these levels must be completed in order, each of them is independent
of the others in terms of gameplay. That is, no event from one level can have a relevant eﬀect
on the next levels (unlike other games where items, spells, points, lives, etc. are carried over
from one level to the next).
The current world record for the fastest completion time of the game is T seconds. Speedy
Greedy is determined to beat this world record, with no concern for the margin. Whether the
game is ﬁnished 1 second or 1000 seconds faster than the current record is irrelevant: what
matters to Speedy Greedy is improving the world record.
Speedrunners often choose and adjust their actions dynamically during a run, depending on
various factors such as the situation of their character in the game. It is also common to restart
the game, as for example once T seconds have passed there is no more hope to beat the world
record. Any run of the game can be restarted at any point. When a restart command is issued
by the speedrunner, the game instantly restarts from the beginning. Thus, to beat the world
record, Speedy Greedy must complete the N levels sequentially, in a single run that takes less
than T seconds.
How can Speedy Greedy achieve that? Well, most sections of the game are completely safe and
easy to play for a speedrunner of such skill. Those sections take ﬁxed amounts of time and
have no risk of failing. However, there is a very hard section in each of the N levels, where
the result of playing that section is not completely under Speedy Greedy’s control, and also
depends on the chosen strategy.
In each level, there are two possible strategies, and when reaching the hard section, Speedy
Greedy can choose exactly one of them to attempt. Each strategy has its own probability of
success, and the actual time that the level takes to complete depends on the chosen strategy
and whether the attempt is successful or not.
For the purposes of this problem, we assume that Speedy Greedy can instantly detect whether
the chosen strategy for a level succeeded or failed, right at the moment that the hard section
of the level is reached. That is, reaching the hard section of a level, choosing a strategy,
and knowing whether the attempted strategy succeeded or failed are all simultaneous events,
occurring at exactly the same time.
Grinding the game by playing again and again and again becomes tiring and physically ex-
hausting at such a high level of speedrunning competition. Speedy Greedy then decided to
play the game so as to minimize the expected total play time until beating the world record.
Your task is to compute this minimum.
Note that the total play time not only includes the time of the ﬁnal successful run that takes
less than T seconds (beating the world record), but also includes the time spent during all
previous failed runs.
Input
The ﬁrst line contains three integers N (1 ≤ N ≤ 4), T (1 ≤ T ≤ 5000) and S (1 ≤ S ≤ 1000),
indicating respectively the number of levels, the time of the current world record, and the time
from the start of level 1 until the instant that the hard section in level 1 is reached.
The 2024 ICPC Latin America Championship – Problem B – Beating the Record
3
The i-th of the next N lines describes the two strategies for level i by means of six integers P1,
G1, B1, P2, G2 and B2 (1 ≤ Pj ≤ 99 and 0 ≤ Gj ≤ Bj ≤ 1000, for j = 1, 2).
Pj indicates the probability (as a percentage) that strategy j succeeds when used.
Gj represents the “good time” for strategy j, that is, the time from the moment the strategy
succeeds, until the moment that the hard section of the next level is reached. For the last
level, Gj represents the time from the moment the strategy succeeds, until the completion of
the game.
Finally, Bj denotes the “bad time” for strategy j. It is analogous to Gj, but indicates the time
corresponding to the case when the strategy fails.
All input times are given in seconds. It is guaranteed that the input is such that beating the
world record is possible.
Output
Output a single line with the minimum expected total play time until Speedy Greedy beats
the world record. The output must have an absolute or relative error of at most 10−9.
Sample input 1
1 100 50
50 48 49 1 1 50
Sample input 2
1 100 50
50 48 49 52 1 50
Sample output 1
98.5
Sample output 2
97.15384615384615
The 2024 ICPC Latin America Championship – Problem B – Beating the Record
4
Problem C
 – Clever Cell Choices
Author : Miguel Angel Ortiz Merida, Bolivia
Two players play the following game on an N × M grid:
• Initially each cell of the grid is either empty or occupied.
• Players take turns placing a stone on an empty cell, occupying the cell. Each new stone
must be adjacent to the last placed stone, with the exception of the starting stone that
can be placed on any empty cell. A stone is adjacent to another stone if they are located
in two cells that share a side.
• The game ends whenever a player cannot place a stone according to the above rules. In
that case, the player who cannot place a stone loses the game, and the other player wins.
A winning starting cell is a cell such that the ﬁrst player wins the game if they place their
starting stone there, assuming both players play optimally. Given a description of the initial
grid, you must tell how many winning starting cells it has.
Input
The ﬁrst line contains two integers N and M (1 ≤ N, M ≤ 50) indicating the dimensions of
the grid.
Each of the next N lines contains a string of length M . In the i-th string, the j-th character
describes the initial state of cell (i, j). The character is either “.” (dot) denoting an empty
cell, or “#” (hash) representing an occupied cell.
Output
Output a single line with an integer indicating the number of winning starting cells.
Sample input 1
Sample output 1
3 3
#.#
...
#.#
4
Sample input 2
Sample output 2
3 3
..#
...
...
0
Sample input 3
Sample output 3
1 4
...#
2
The 2024 ICPC Latin America Championship – Problem C – Clever Cell Choices
5
Problem D
 – DiviDuelo
Author : Pablo Blanc, Argentina
The Intense Challenges Players Club (ICPC) is hosting a DiviDuelo tournament.
DiviDuelo is a new two-player, turn-based game. In DiviDuelo, a number N is selected and the
list of its divisors is written. For example, if N = 10 is selected, the list of numbers 1, 2, 5, 10
is written. Players alternate turns picking one still unpicked divisor from the list each turn,
until all divisors have been picked.
The winner is determined by the greatest common divisor (GCD) of the numbers picked by
the starting player. If the GCD is not equal to 1, the starting player wins. Otherwise, if the
GCD is equal to 1, the other player wins.
The ICPC needs your help to prepare some statistics about the games played in the tournament.
Given the value of N , determine if the starting player can win the game assuming both players
play optimally.
Input
The input consists of a single line that contains an integer N (1 ≤ N ≤ 1012) indicating the
number selected for the game.
Output
Output a single line with the uppercase letter “Y” if the starting player can win the game and
the uppercase letter “N” otherwise, assuming both players play optimally.
Sample input 1
Sample output 1
10
Y
Sample input 2
Sample output 2
9
N
Sample input 3
Sample output 3
1
N
The 2024 ICPC Latin America Championship – Problem D – DiviDuelo
6
Problem E
 – Expanding STACKS!
Author : Giovanna Kobus Conrado, Brasil
Tired of always waiting in lines, you invented a revolutionary restaurant concept: “STACKS!
Where the last customer is served ﬁrst”.
The restaurant operates as follows:
• There is a single line inside the restaurant.
• When a customer enters, they immediately join the back of the line.
• Whenever a stack of glazed pancakes (the only dish at STACKS!) is ready, it’s served
to the person at the back of the line, who then immediately devours the pancakes and
leaves the restaurant.
This business model has been incredibly successful, so much so that STACKS! is beginning to
expand.
In fact, you just opened the very ﬁrst STACKS!+, oﬀering two types of pancakes: glazed and
savory. The new restaurant works as follows:
• There are two lines, one for each type of pancake. Each customer joins the back of the
line corresponding to the type of pancake they want.
• Whenever a stack of glazed pancakes is ready, it is served to the customer at the back of
the glazed pancake line, who immediately devours it and leaves the restaurant.
• Whenever a stack of savory pancakes is ready, it is served to the customer at the back of
the savory pancake line, who instantly gobbles it and leaves the restaurant.
As the boss, you want to ensure your employees follow the concept and maintain your vision.
Given the order in which customers come in and out of the restaurant, you need to determine
whether there is an assignment of customers to lines such that the STACKS!+ concept is
followed.
You can assume that whenever a customer enters the restaurant, they immediately join the
back of a line, and that they leave as soon as they are served. Also, each customer visits the
restaurant exactly once.
Input
The ﬁrst line contains an integer N (1 ≤ N ≤ 1000) indicating the number of customers who
visited STACKS!+. Each customer is identiﬁed by a distinct integer from 1 to N .
The second line contains 2N signed integers X1, X2, . . . , X2N (1 ≤ |Xi| ≤ N for i = 1, 2, . . . , 2N )
indicating, in chronological order, the entrance and departure of the customers. The value
Xi = +c denotes the entrance of customer c into the restaurant, while Xi = −c represents
their departure. It is guaranteed that each customer enters and leaves the restaurant exactly
once, and that they do not leave before entering.
Output
Output a single line with a string of length N if there is an assignment of customers to lines
such that the STACKS!+ concept can be honored. In this case the i-th character of the string
must be the uppercase letter “G” if customer i is assigned to the glazed pancake line, and the
The 2024 ICPC Latin America Championship – Problem E – Expanding STACKS!
7
uppercase letter “S” if they are assigned to the savory line. If there are multiple solutions,
output any of them.
If the STACKS!+ concept cannot be honored with the given input, output the character “\*”
(asterisk) instead.
Sample input 1
2
+2 +1 -1 -2
Sample input 2
2
+1 +2 -1 -2
Sample input 3
2
+1 +2 -1 -2
Sample input 4
3
+1 +2 +3 -1 -2 -3
Sample output 1
GG
Sample output 2
GS
Sample output 3
SG
Sample output 4
\*
The 2024 ICPC Latin America Championship – Problem E – Expanding STACKS!
8
Problem F
 – Fair Distribution
Author : Victor de Sousa Lamarca, Brasil
An entrepreneur has N blueprints, each describing a type of building. Each blueprint speciﬁes
the building’s height through two integers G and R.
G: Height of the ground ﬂoor. It can be zero, indicating that the building has no ground
ﬂoor.
R: Height of each residential ﬂoor. Each building has at least one residential ﬂoor.
The entrepreneur wants to distribute all of these blueprints among their two children Alice
and Bob. Each child will build exactly one building from each blueprint allocated to them,
choosing the number of residential ﬂoors for each building.
The entrepreneur wants to avoid showing favoritism towards either child, so they are looking
for a fair distribution of the blueprints. They decided that a fair distribution is one in which it
is possible to construct the buildings in such a way that the sum of the heights of the buildings
constructed by each child is the same. Can you tell whether a fair distribution exists?
Consider the following example for N = 3 blueprints:
1. G = 1 and R = 1 (possible heights are 2, 3, 4, . . .);
2. G = 0 and R = 3 (no ground ﬂoor, possible heights are 3, 6, 9, . . .);
3. G = 2 and R = 1 (possible heights are 3, 4, 5, . . .).
In this case a possible fair distribution is assigning the second blueprint to Alice and the rest to
Bob. Even though Alice receives a single blueprint while Bob receives two, they may construct
two residential ﬂoors on the ﬁrst building type (height 3), two residential ﬂoors on the second
(height 6), and one residential ﬂoor on the third (height 3). In this way, the sum of the heights
of the buildings constructed by each child would be 6.
Input
The ﬁrst line contains an integer N (1 ≤ N ≤ 2 · 105) indicating the number of blueprints.
Each of the next N lines contains two integers G (0 ≤ G ≤ 2 · 105) and R (1 ≤ R ≤ 109)
denoting respectively the height of the ground ﬂoor and the height of each residential ﬂoor
speciﬁed by the corresponding blueprint. The sum of the heights of the ground ﬂoors of all
blueprints is at most 2 · 105.
Output
Output a single line with the uppercase letter “Y” if there exists a fair distribution of the
blueprints, and the uppercase letter “N” otherwise.
Sample input 1
Sample output 1
3
1 1
0 3
2 1
Y
The 2024 ICPC Latin America Championship – Problem F – Fair Distribution
9
Sample input 2
Sample output 2
3
3 2
2 1
3 2
Y
Sample input 3
Sample output 3
3
1 10
2 20
4 30
N
Sample input 4
Sample output 4
1
1 1
N
The 2024 ICPC Latin America Championship – Problem F – Fair Distribution
10
Problem G
 – Greek Casino
Author : C´elio Passos, Brasil
Since the early civilizations, humankind has enjoyed games of chance. Even the ingenious
Greeks, known for their groundbreaking concept of the least common multiple (LCM), couldn’t
resist a good gamble.
Inspired by this mathematical marvel, folks in Athens devised a unique betting system: after
purchasing a ticket, a participant would receive a random number of coins. To determine this
number, there are N ≥ 3 ordered slots numbered from 1 to N . A token is initially placed at
slot 1, and the following steps are repeated:
• Let x be the number of the slot where the token is currently located.
• Generate a random integer y between 1 and N , and compute z the LCM of x and y.
• If z > N , the procedure ends.
• Otherwise, the token is moved to slot z, and the participant receives one coin.
As it is well known, the house always wins: the casino employs a particular probability distri-
bution for generating random integers, so as to ensure a proﬁtable outcome.
The casino owner is constantly seeking to optimize the betting system’s proﬁtability. You, an
AI designed to aid in such tasks, are given N and the probability distribution. Determine the
expected total number of coins awarded to a participant.
Input
The ﬁrst line contains an integer N (3 ≤ N ≤ 105) indicating the number of slots.
The second line contains N integers W1, W2, . . . , WN (1 ≤ Wi ≤ 1000 for i = 1, 2, . . . , N ), rep-
resenting that the probability of generating i is Wi/
, that is, the probability of gen-
erating i is the relative weight of Wi with respect to the sum of the whole list W1, W2, . . . , WN .
j Wj
(cid:16)(cid:80)
(cid:17)
Output
Output a single line with the expected total number of coins awarded to a participant. The
output must have an absolute or relative error of at most 10−9.
It can be proven that the
procedure described in the statement ends within a ﬁnite number of iterations with probability
1, and that the expected total number of coins is indeed ﬁnite.
Sample input 1
Sample output 1
3
1 1 1
Sample input 2
3
1 1 2
3.5
Sample output 2
3.6666666667
The 2024 ICPC Latin America Championship – Problem G – Greek Casino
11
Problem H
 – Harmonic Operations
Author : Agust´ın Santiago Guti´errez, Argentina
In this problem we consider three types of operations that can be applied to any 0-based string
t of length |t| ≥ 2.
I(t): Reverses t.
R(t, D): Rotates t to the right D positions, for some positive integer D < |t|. That is, for each
0 ≤ i < |t|, the character at position (i+D) mod |t| in R(t, D) is the character at position
i in t.
L(t, D): Analogous to R(t, D), but rotates t to the left instead of to the right.
For example, I(“pda”) = “adp”, R(“pda”, 2) = “dap”, and L(“pda”, 2) = “apd”. Note that for
any t and any D it holds that |I(t)| = |R(t, D)| = |L(t, D)| = |t|.
When a list of the above operations is applied to a string, it is done sequentially in list order.
That is, the ﬁrst operation of the list is applied to the original string, the second operation is
applied to the result after having applied the ﬁrst operation, the third operation is applied to
the result after having applied the ﬁrst two operations, and so on.
You are given a string S consisting of lowercase letters, and a list of K operations F1, F2, . . . , FK.
Your task is to ﬁnd out how many pairs of indices (i, j) there are such that 1 ≤ i ≤ j ≤ K,
and applying the sublist of operations Fi, Fi+1, . . . , Fj to S yields S as the ﬁnal result.
Consider for instance S = “pda”, K = 2, F1 = R(t, 2) and F2 = L(t, 2). The result of applying
the sublist F1 to S is R(“pda”, 2) = “dap”, which is diﬀerent from S. The result of applying
the sublist F1, F2 to S is L(R(“pda”, 2), 2) = L(“dap”, 2) = “pda” = S. Finally, the result of
applying the sublist F2 to S is L(“pda”, 2) = “apd”, which is diﬀerent from S. Thus, in this
example the answer is 1.
Input
The ﬁrst line contains a string S (2 ≤ |S| ≤ 2 · 105) which is made up of lowercase letters.
The second line contains an integer K (1 ≤ K ≤ 2 · 105) indicating the number of operations
in the list of operations that is being considered.
Operations are described in the next K lines, in the order they appear in the list, one operation
per line. If the operation is I(t), the line contains the uppercase letter “I”. If the operation is
R(t, D), the line contains the uppercase letter “R” and the integer D (1 ≤ D < |S|). Finally,
if the operation is L(t, D), the line contains the uppercase letter “L” and the integer D (1 ≤
D < |S|).
Output
Output a single line with an integer indicating the requested number of pairs.
Sample input 1
Sample output 1
pda
2
R 2
L 2
1
The 2024 ICPC Latin America Championship – Problem H – Harmonic Operations
12
Sample input 2
Sample output 2
aaa
4
R 1
I
I
R 1
10
Sample input 3
Sample output 3
4
caso
6
L 1
I
I
R 1
I
I
The 2024 ICPC Latin America Championship – Problem H – Harmonic Operations
13
Problem I
 – Insects, Mathematics, Accuracy, and Eﬃciency
Author : Giovanna Kobus Conrado, Brasil
Bog has three passions in life: insects, mathematics, accuracy, and eﬃciency. His last passion
led him to wanting to merge the ﬁrst two, so Bog decided to adopt a diﬀerential grasshopper,
an adorable little green guy that he named Dydx.
In order to keep Dydx happy, Bog made him a little lair. He bought a sprinkler that could
water any plant within a circle with radius R, and planted N crops within this circle.
Dydx really liked his new home! But Bog realized that the grasshopper would only stay within
the area deﬁned by the smallest convex polygon that encloses all crops. Now he regrets not
having spread the crops out more. Fortunately, Bog managed to ﬁnd one last crop he hadn’t
planted yet. Bog wants your help to maximize the area Dydx can inhabit by planting his last
crop within the sprinkler’s range.
Input
The ﬁrst line contains two integers N and R (1 ≤ N, R ≤ 104), indicating respectively the
number of planted crops and the radius of the circle deﬁned by the sprinkler. Crops are
represented as points in the two-dimensional plane, where (0, 0) are the coordinates of the
sprinkler.
Each of the next N lines describes a crop with two integers X and Y , indicating that the crop
is planted at coordinates (X, Y ). The Euclidean distance from (X, Y ) to (0, 0) is at most R.
No two crops have the same location.
Output
Output a single line with the maximum area of the region Dydx can inhabit after planting one
more crop within the range of the sprinkler. The output must have an absolute or relative
error of at most 10−9. Notice that the added crop does not need to have integer coordinates.
Sample input 1
Sample output 1
4 1000
-1000 0
0 0
1000 0
0 -1000
2000000
Sample input 2
Sample output 2
2 100
17 7
19 90
4849.704644437563740570981348
Sample input 3
Sample output 3
1 100
13 37
0.0
The 2024 ICPC Latin America Championship – Problem I – Insects, Mathematics, Accuracy, and Eﬃciency14
Problem J
 – Joys of Trading
Author : Agust´ın Santiago Guti´errez, Argentina
Apolyanka and B¨udelsdorf are two small neolithic villages that have recently come into contact.
There are N resources, numbered from 1 to N , and each village is capable of independently
producing any of them, albeit with diﬀerent eﬃciencies. In order to produce one unit of re-
source i, Apolyanka needs Ai person-hours, while B¨udelsdorf needs Bi person-hours. Currently
Apolyanka is producing Ui units of resource i in each given time period, while B¨udelsdorf is
producing Wi units.
Each village is currently working at maximum capacity, that is, there is no way they can
put more person-hours to work than they are employing now. However, through the recently
discovered beneﬁts of trade, it is possible for both villages to produce all the resources they
need while reducing the total person-hours worked, and thus becoming able to spend those
freed person-hours resting and playing some games. All that is needed is that the villages
cooperate, coordinate work and exchange resources among them.
For example, suppose N = 2, resource 1 is wood, resource 2 is food, A1 = 1, U1 = 2, B1 = 4,
W1 = 1, A2 = 2, U2 = 1, B2 = 3, and W2 = 4. Then Apolyanka is doing 4 person-hours of
work: A1 · U1 = 2 for producing U1 = 2 units of wood, and A2 · U2 = 2 for producing U2 = 1
unit of food. Similarly, B¨udelsdorf is doing 16 person-hours of work: B1 · W1 = 4 for producing
W1 = 1 unit of wood, and B2 · W2 = 12 for producing W2 = 4 units of food. Thus, the total
production is U1 + W1 = 3 units of wood and U2 + W2 = 5 units of food, requiring 4 + 16 = 20
person-hours.
However, a better organization is possible: Apolyanka could produce 3 units of wood and
0.5 units of food, while B¨udelsdorf could produce no wood and 4.5 units of food. The total
production of each resource would be the same, but requiring only 3A1 +0.5A2 +0B1 +4.5B2 =
3 + 1 + 13.5 = 17.5 person-hours.
Another example with N = 3 is A1 = 1, B1 = 2, A2 = 2, B2 = 1, A3 = 1, B3 = 1, and
Ui = Wi = 1 for i = 1, 2, 3. In this case, each village is currently working 4 person-hours. With
a slight reorganization however, they can each work 3 person-hours while producing the exact
same total resources! All that is required is for Apolyanka to produce one less unit of resource
2 and one more of resource 1, while B¨udelsdorf does the opposite.
Given all of these values, can you compute what is the minimum total number of person-hours
that the villages have to work, in order to produce exactly the same total resources? Note that
the number of person-hours invested in producing a resource is not required to be integer.
Input
The ﬁrst line contains an integer N (1 ≤ N ≤ 105) indicating the number of resources. Each
resource is identiﬁed by a distinct integer from 1 to N .
The i-th of the next N lines describes resource i with four integers Ai, Ui, Bi and Wi (1 ≤
Ai, Ui, Bi, Wi ≤ 1000 for i = 1, 2, . . . , N ), as explained in the statement.
Output
Output a single line with the minimum total number of person-hours required to produce the
resources. The output must have an absolute or relative error of at most 10−9.
The 2024 ICPC Latin America Championship – Problem J – Joys of Trading
15
Sample input 1
Sample output 1
2
1 2 4 1
2 1 3 4
17.5
Sample input 2
Sample output 2
3
1 1 2 1
2 1 1 1
1 1 1 1
6
The 2024 ICPC Latin America Championship – Problem J – Joys of Trading
16
Problem K
 – KMOP
Author : Alejandro Strejilevich de Loma, Argentina
You probably know the KMP algorithm. You may also know that “KMP” is an acronym that
stands for “Knuth Morris Pratt”, who jointly published the algorithm in 1977. How do
you pronounce “KMP”? Of course, you can just say “Knuth Morris Pratt”, but what about
pronouncing the acronym itself? Since “KMP” is not a pronounceable word, you are forced to
say the letters one by one. In this problem we are interested in pronounceable acronyms.
We need a few deﬁnitions to formalize the requirement. A phrase is a list of words and a
word is a sequence of letters. Each letter is either a vowel or a consonant. Deciding whether a
letter is a vowel or a consonant depends on the language and other elements. For simplicity,
we say that the six letters “A”, “E”, “I”, “O”, “U” and “Y” are vowels, while all the rest are
consonants. Although it is debatable whether a given word is pronounceable, we say that a
word is pronounceable when it does not contain more than two contiguous consonants. For
instance, “LEMPEL” is a pronounceable word, while “DIJKSTRA” is not.
Given a phrase composed of N words, an acronym for the phrase is the concatenation of N
preﬁxes, one preﬁx for each word, in the order they appear in the phrase. Each preﬁx must
have at least one and at most three letters. Your task is to determine the minimum length a
pronounceable acronym can have.
As an example with N = 3 consider the phrase “KNUTH MORRIS PRATT”. There are 27 possible
acronyms for this phrase, such as “KMP”, “KMPR”, “KMPRA”, “KMOP”, “KMOPR” and “KNUMORPRA”,
among others. Some of these acronyms are pronounceable (“KMOP” and “KMOPR”), while some
others not (“KMP”, “KMPR”, “KMPRA” and “KNUMORPRA”). Since the only three-letter acronym
“KMP” is not pronounceable, it follows that “KMOP” is a minimum-length pronounceable acronym
for the phrase.
Input
The ﬁrst line contains a positive integer N indicating the number of words in the phrase.
Each of the next N lines contains a non-empty string made of uppercase letters representing a
word in the phrase. Words are given in the order they appear in the phrase. The sum of the
lengths of all the strings is at most 106.
Output
Output a single line with an integer indicating the minimum length a pronounceable acronym
can have, or the character “\*” (asterisk) if no pronounceable acronym exists for the phrase.
Sample input 1
Sample output 1
3
KNUTH
MORRIS
PRATT
4
Sample input 2
Sample output 2
3
KNUTH
M
PRATT
5
The 2024 ICPC Latin America Championship – Problem K – KMOP
17
Sample input 3
Sample output 3
3
K
M
P
\*
Sample input 4
Sample output 4
2
K
M
2
Sample input 5
Sample output 5
4
YOU
SHOULD
BE
DANCING
5
The 2024 ICPC Latin America Championship – Problem K – KMOP
18
Problem L
 – LED Matrix
Author : Alejandro Strejilevich de Loma, Argentina
A LED matrix is a two-dimensional array of LEDs that is used to display information. This
is achieved by turning on the LEDs that form a desired pattern. The ﬁgure below represents
a LED matrix displaying a smiling-face pattern. LEDs that are turned oﬀ are shown in white,
while LEDs that are turned on appear colored.
Some LED matrices scroll the pattern from right to left across the matrix, turning on just the
appropriate LEDs at each step. Thus, any pattern with the same height than the matrix can
be displayed, even patterns that are wider than the matrix. The pattern scrolling works as
follows: Initially, all the LEDs in the matrix are turned oﬀ. The next step, the last column
of the matrix displays the ﬁrst column of the pattern. At each new step the pattern is moved
one column to the left across the matrix, until the ﬁrst column of the matrix displays the last
column of the pattern. Finally, all the LEDs in the matrix are turned oﬀ again. If a LED
matrix is equipped with pattern scrolling, the scrolling occurs even if the pattern if not wider
than the matrix.
The picture below shows all the step required to display a pattern of an arrow that is pointing
to the left.
Astrid has just received an old LED matrix with pattern scrolling, and she thinks that some
LEDs might be broken. Since broken LEDs cannot be turned on, she is worried that some
patterns will not display properly. Given the description of the state of each LED, and the
pattern to display, you must tell whether the appropriate LEDs can be turned on at every step
of the pattern scrolling.
The 2024 ICPC Latin America Championship – Problem L – LED Matrix
19
Input
The ﬁrst line contains three integers R, C and K (1 ≤ R, C, K ≤ 1000), indicating respectively
the number of rows of both the LED matrix and the pattern, the number of columns of the
matrix, and the number of columns of the pattern.
The next R lines describe the matrix and the pattern from top to bottom. Each of these lines
contains a string M of length C and a string P of length K, describing respectively a row of
the matrix and a row of the pattern. Each character of both M and P is either “\*” (asterisk)
or “-” (hyphen). For M , the character “\*” indicates a good LED while the character “-”
represents a broken LED. For P , the character “\*” indicates a LED the must be turned on
while the character “-” represents a LED that must be turned oﬀ.
Output
Output a single line with the uppercase letter “Y” if the appropriate LEDs can be turned on
at every step of the pattern scrolling, and the uppercase letter “N” otherwise.
Sample input 1
6 6 6
\*\*\*\*\*\* --\*---
\*\*\*\*\*\* -\*\*---
\*\*\*\*\*\* \*\*\*\*\*\*
\*\*\*\*\*\* \*\*\*\*\*\*
\*\*\*\*\*\* -\*\*---
\*\*\*\*\*- --\*---
Sample input 2
2 4 6
\*\*\*\* ------
\*\*\*- \*-----
Sample input 3
2 6 4
\*\*\*\*\*\* \*\*\*\*
\*-\*\*-\* ----
Sample output 1
N
Sample output 2
N
Sample output 3
Y
Sample input 4
Sample output 4
1 1 1
\* \*
Y
Sample input 5
Sample output 5
1 1 1
\* -
Y
The 2024 ICPC Latin America Championship – Problem L – LED Matrix
20
Sample input 6
Sample output 6
1 1 1
- \*
N
Sample input 7
Sample output 7
1 1 1
- -
Y
The 2024 ICPC Latin America Championship – Problem L – LED Matrix
21
