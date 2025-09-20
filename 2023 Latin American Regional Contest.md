International Collegiate Programming Contest
2023
Latin American Regional Contests
October 21, 2023
Contest Session
This problem set contains 13 problems; pages are numbered from 1 to 21.
This problem set is used in simultaneous contests with the following participating countries:
Antigua y Barbuda, Argentina, Bolivia, Brasil, Chile, Colombia, Costa Rica, Cuba, El Salvador, Guatemala,
M´exico, Per´u, Puerto Rico, Rep´ublica Dominicana, Trinidad y Tobago, Uruguay and Venezuela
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
6. To output real numbers, round them to the closest rational with the required number of digits
after the decimal point. Test case is such that there are no ties when rounding as speciﬁed.
ICPC Latin American Regional – 2023
1
Problem A – Analyzing Contracts
Doctor Kruskal is starting a tiberium trading business. They have N possible suppliers of
tiberium, and many clients interested in receiving tiberium to run their own industries.
Calendar days are numbered chronologically using positive integers, and each supplier is
identiﬁed by a distinct integer from 1 to N . Supplier i can supply tiberium on any day from
day Si onwards, but not on the days strictly before Si. They charge a price of Pi dollars per
day for such a service. Since Kruskal is very smart, the list of suppliers contains only the best
suppliers in the city. Besides, it is the case that Si < Si+1 and Pi > Pi+1 for i = 1, 2, . . . , N − 1.
Kruskal’s system keeps a database of available clients. Initially, this database is empty and
contains no clients. Clients will be arriving one by one, and each of them is immediately added
to the database upon arrival. The j-th client is interested in receiving tiberium on any day
up to day Ej inclusive. For each day that they receive tiberium, their industry will generate
Rj dollars of gross revenue. Thus, if Kruskal matches supplier i to client j, the ﬁnal proﬁt of
this whole operation after deducting the tiberium cost will be (Rj − Pi) × (Ej − Si + 1), where
Si ≤ Ej, as otherwise no tiberium could be provided.
At any moment, Kruskal’s system can quickly compute, for any particular supplier i, the
optimal client among those in the database, so that the proﬁt of the operation when matching
the supplier and the client is maximized, and it can report such maximum proﬁt. It might
be the case that a positive proﬁt for a supplier cannot be achieved with any of the available
clients; in that case, the system reports a proﬁt of zero.
Notice that when Kruskal’s system is requested to compute the maximum proﬁt for a given
supplier, that supplier is matched with at most one of the available clients, and in that case,
such a match has no eﬀect at all on future operations. This means that both the supplier and
the client can be considered again for future matchings.
Your task is to implement Kruskal’s system.
Input
The ﬁrst line contains an integer N (1 ≤ N ≤ 2 × 105) indicating the number of suppliers.
The i-th of the next N lines describes supplier i with two integers Si and Pi (1 ≤ Si, Pi ≤
109), denoting respectively the start day and the price per day for the supplier. It is guaranteed
that Si < Si+1 and Pi > Pi+1 for i = 1, 2, . . . , N − 1.
The next line contains an integer Q (1 ≤ Q ≤ 2×105) representing the number of operations
that must be processed. Operations are described in the next Q lines, in the order they are
executed in the system, one operation per line. There are two types of operations.
If the operation adds a client to the database, the line contains the lowercase letter “c”,
followed by two integers E and R (1 ≤ E, R ≤ 109), indicating respectively the end day and
the gross revenue per day for the client.
If the operation requests to compute the maximum proﬁt for a supplier, the line contains
the lowercase letter “s”, followed by an integer I (1 ≤ I ≤ N ) that identiﬁes the supplier. It
is guaranteed that the input contains at least one operation of this type.
Output
Output a line for each operation of type “s”. The line must contain an integer indicating
the maximum possible proﬁt when matching an available client with the given supplier. Write
the results of the operations in the order they appear in the input.
ICPC Latin American Regional – 2023
2
Sample input 1
Sample output 1
0
18
35
28
16
84
16
28
108
4
2 8
4 5
7 3
9 2
11
s 1
c 10 10
s 1
s 2
s 3
s 4
c 7 26
s 2
s 4
s 3
s 1
ICPC Latin American Regional – 2023
3
Problem B – Blackboard Game
Carlinhos and Equalizer are playing a game. The game begins with 3N elements, which are
integer numbers, written on a blackboard. Then, for N rounds, the following two steps are
repeated.
1. Carlinhos, the ﬁrst player, selects an unchosen element and marks it with a red circle.
2. Equalizer, the second player, picks two unchosen elements, marks one of them with a
blue square, and erases the other from the blackboard.
At the end of these rounds, the blackboard contains N red-marked elements and N blue-
marked elements, with no moves left. The game concludes with a clear winner: if the sum of
the red-marked elements diﬀers from the sum of the blue-marked elements, Carlinhos emerges
victorious; otherwise, Equalizer takes the win.
The ﬁgure below depicts the only possible outcome for the ﬁrst sample. In this case Equal-
izer wins for sure, no matter how they play both sums will be equal to 25.
Carlinhos, feeling the game is imbalanced, seeks to determine whether he can secure a
victory when both players play optimally. Can you help him with this task?
Input
The ﬁrst line contains an integer N (1 ≤ N ≤ 1000).
The second line contains 3N integers B1, B2, . . . , B3N (−105 ≤ Bi ≤ 105 for i = 1, 2, . . . , 3N ),
representing the numbers initially written on the blackboard.
Output
Output a single line with the uppercase letter “Y” if Carlinhos can win the game and the
uppercase letter “N” otherwise, assuming both players play optimally.
Sample input 1
Sample output 1
5
5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
N
Sample input 2
2
1 2 4 8 16 32
Sample output 2
Y
Explanation of sample 2:
Carlinhos wins no matter how he plays, since all subsets have distinct sums.
ICPC Latin American Regional – 2023
4
Sample input 3
Sample output 3
1
2 3 3
Y
Explanation of sample 3:
Carlinhos can win by picking the number 2. Notice that he would have lost if he picked a
3.
ICPC Latin American Regional – 2023
5
Problem C – Candy Rush
It’s rush hour! You’ve called it a day at work, and you need to buy candies for all your family
members before the mall closes.
Exclusivity and uniformity are characteristics highly valued by your family, and in order
to impress them, you’ve come up with a plan. All the candies given to each family member
should be from a single brand, and no other family member should receive candies from that
same brand. Additionally, you don’t want to admit you love some more than others, so you
want everyone to receive the same number of candies.
The mall has a store that sells candies from K diﬀerent brands. Coincidentally, your family
consists of exactly K members. This may seem too easy, but of course there’s a catch.
The store displays its candies aligned on a single shelf. You don’t have time to select candies
individually; instead, you want to buy a group of contiguous candies to complete your task
eﬃciently. This means that when you purchase any pair of candies, you must also buy all the
candies located between them on the shelf.
What is the maximum number of candies that you can buy?
Input
The ﬁrst line contains two integers N and K (1 ≤ N, K ≤ 4 × 105), indicating respectively
the number of candies on the shelf and the number of family members. Candy brands are
identiﬁed by distinct integers from 1 to K.
The second line contains N integers C1, C2, . . . , CN (1 ≤ Ci ≤ K for i = 1, 2, . . . , N ),
denoting the brand of each candy on the shelf, in left-to-right order.
Output
Output a single line with an integer indicating the maximum number of candies that you
can buy to your family. Recall that no family member can receive two diﬀerent candy brands,
and no candy brand can be purchased for two diﬀerent family members. Additionally, each
family member must receive the same number of candies, and the candies must be purchased
as a contiguous block from the shelf.
Sample input 1
6 2
2 2 1 1 2 2
Sample output 1
4
Explanation of sample 1:
Either buying from the ﬁrst to the fourth candies or from the third to the sixth allows you
to purchase two candies of each brand.
Sample input 2
7 3
2 1 2 1 2 2 3
Sample output 2
0
Explanation of sample 2:
No contiguous block of candies has the same number of candies for brands 1, 2, and 3.
ICPC Latin American Regional – 2023
6
Sample input 3
Sample output 3
3 4
3 4 2
0
Explanation of sample 3:
While the store is known for selling candies from K diﬀerent brands, some brands might
be out of stock.
ICPC Latin American Regional – 2023
7
Problem D – Deciphering WordWhiz
WordWhiz is a popular word puzzle game that challenges players to guess a secret word within
a limited number of attempts. The game uses a dictionary containing N words. Each word in
this dictionary consists of ﬁve distinct lowercase letters.
The game begins with the player being presented with an empty grid, consisting of a number
of rows. Each row allows a single guess. The player’s task is to ﬁll rows with words contained
in the dictionary until the secret word is found, or the player has used all available rows.
After the player submits a guess, the game provides feedback by coloring the cells where
the guess was written. The feedback consists of three colors:
• Gray (“X”): The letter in the cell is not part of the secret word.
• Yellow (“!”): The letter in the cell is part of the secret word but is in the wrong position.
• Green (“\*”): The letter in the cell is part of the secret word and is in the correct position.
To illustrate, let’s consider the scenario where the secret word is “hotel”, and the player
submits “blast” as their guess. In this case, the ﬁrst, third, and fourth cells would turn gray
because “b”, “a”, and “s” are not present in the secret word “hotel”. The second and ﬁfth
cells, however, would turn yellow. This indicates that “l” and “t” are part of the secret word
but appear in wrong positions: “l” should be in the ﬁfth position instead of the second, while
“t” should be in the third position instead of the ﬁfth. This feedback would be represented by
“X!XX!”.
Now, if the player submits “heart” as their guess, the third and fourth cells would still
turn gray, because “a” and “r” are not in “hotel”. The second and ﬁfth cells would again
turn yellow, because once more “t” is in the ﬁfth position (instead of the third), and this time
“e” is in the second position when it should be in the fourth. However, for this guess the ﬁrst
cell would turn green, indicating that “h” is the ﬁrst letter in both the guess “heart” and the
secret word “hotel”. This feedback would be represented by “\*!XX!”.
Finally, if the player submits “hotel” as their guess, all cells would turn green since this is
the secret word. This feedback would be represented by “\*\*\*\*\*”.
The feedbacks above can be seen in the following picture.
Some time ago, your company added a WordWhiz player on its website and now wants to
enhance the game by adding functionality to display previous game sessions. However, only
the feedback for each guess was stored, not the submitted words. This means that it might not
be possible to accurately recover the guesses submitted in each session, and before investing
any further eﬀort, the company wants to analyze the recorded game sessions.
Given a dictionary of ﬁve-letter words, the secret word (included in the dictionary) and the
feedback for a game session, your task is to determine how many words in the dictionary could
have been submitted as each guess.
ICPC Latin American Regional – 2023
8
Input
The ﬁrst line contains an integer N (1 ≤ N ≤ 1000) indicating the number of words in the
dictionary.
Each of the next N lines contains a string representing a word in the dictionary. All strings
are diﬀerent and each of them consists of ﬁve diﬀerent lowercase letters. The ﬁrst string is the
secret word for the game session.
The next line contains an integer G (1 ≤ G ≤ 10) indicating the number of guesses during
the game session.
Each of the next G lines contains a ﬁve-character string representing the feedback for a
guess. The feedback string contains only the characters “X”, “!” and “\*”, indicating respec-
tively gray, yellow and green colors.
It is guaranteed that the input describes a valid game session.
Output
Output G lines, such that the i-th contains an integer indicating how many words in the
dictionary could have been submitted on the i-th guess.
Sample input 1
Sample output 1
1
1
1
6
hotel
weary
heart
blast
pilot
vague
3
X!XX!
\*!XX!
\*\*\*\*\*
Explanation of sample 1:
The only possibility is that the player submitted guesses as described in the statement.
Sample input 2
Sample output 2
3
scale
table
maple
5
X!X\*\*
X!X\*\*
X!X\*\*
X!X\*\*
X!X\*\*
2
2
2
2
2
Explanation of sample 2:
The feedback when either “table” or “maple” is submitted as a guess is “X!X\*\*” (because
the secret word is “scale”). This means that for this game session, the player could have
submitted either of these words for each attempt.
ICPC Latin American Regional – 2023
9
Sample input 3
Sample output 3
2
1
2
1
4
scale
table
maple
smile
4
X!X\*\*
\*XX\*\*
X!X\*\*
\*\*\*\*\*
Sample input 4
Sample output 4
1
5
latin
mrica
think
solve
debug
1
\*\*\*\*\*
ICPC Latin American Regional – 2023
10
Problem E – Elevated Proﬁts
Marina, a digital inﬂuencer who loves traveling the world, is embarking on a promotional tour
for a women’s clothing brand called W2M (From Woman to Woman Marina). Marina’s journey
takes her through N cities in Latin America, each with its unique charm, and identiﬁed with
a distinct integer from 1 to N , called its popularity index.
To facilitate Marina’s travels, W2M has provided her with N − 1 transfers, connecting
pairs of cities in a way that guarantees accessibility to all N cities. Marina can traverse these
connections as many times as she pleases.
Marina’s mission is to showcase the brand’s dresses in each of the N cities, with a twist.
Each time she visits a city for the ﬁrst time, she must select a dress she hasn’t worn before
and capture the city’s essence in a social media post. Every new picture she shares attracts
followers, creating anticipation for the next one. The anticipation value for her ﬁrst picture is
1, and it increments by 1 for each subsequent picture.
Marina can revisit any city as often as desired, but a new picture must only be posted on
her initial visit to a city. Her goal is to maximize the proﬁt of her tour, which is computed as
the sum of the anticipation value of each picture multiplied by the popularity index of the city
where the picture is taken. More precisely, let pi be the popularity index of the city where the
i-th picture is taken. With this information, the proﬁt can be calculated as
N
(cid:88)
i=1
i × pi = 1 × p1 + 2 × p2 + · · · + N × pN .
Now, Marina seeks your assistance. Given that the tour has to start in city p1 = R, your
task is to help Marina determine the maximum proﬁt she can achieve by strategically planning
the order of her city visits.
Input
The ﬁrst line contains two integers N (1 ≤ N ≤ 3 × 105) and R (1 ≤ R ≤ N ), indicating
respectively the number of cities and the initial city of the tour.
Each of the next N − 1 lines contains two integers U and V (1 ≤ U, V ≤ N and U (cid:54)= V ),
indicating that there is a transfer between cities U and V . It is guaranteed that it is possible
to reach every city by using the transfers.
Output
Output a single line with an integer indicating the maximum proﬁt Marina can achieve on
her promotional tour.
Sample input 1
7 3
3 5
3 7
5 1
5 4
7 2
7 6
Sample output 1
121
Sample input 2
Sample output 2
1 1
1
ICPC Latin American Regional – 2023
11
Problem F – Forward and Backward
A distant planetary system has a single sun and N − 1 planets. Each planet is identiﬁed by a
distinct integer from 2 to N . In planet b, numbers are represented using base b.
A palindromic number is a number that remains the same when its digits are written both
forward and backward. In this context, leading zeroes are not considered when determining if
a number is palindromic.
The same number can be palindromic in one planet’s base but not in another. For instance,
in base 10, the number 33 is palindromic. It is also palindromic in base 2 and base 32 but not
in bases such as 3 or 33, since 3310 = 1000012 = 10203 = 1132 = 1033.
The inhabitants of this planetary system have a peculiar fondness for palindromic numbers
and want to know which planets make the number N a palindromic number when represented
in their base. Your task is to help them with this cosmic challenge.
Input
The input consists of a single line that contains an integer N (2 ≤ N ≤ 1012) indicating
the number to be checked for palindromic representation. N is given in base 10.
Output
Output a single line with an increasing list of integers in the interval [2, N ], indicating
the planets in which N is a palindromic number when expressed in the base of the planet’s
identiﬁer. Output these integers in base 10. If N is not palindromic in any of the planets,
output the character “\*” (asterisk) instead.
Sample input 1
Sample output 1
33
2 10 32
Sample input 2
Sample output 2
3
2
Sample input 3
Sample output 3
2
\*
ICPC Latin American Regional – 2023
12
Problem G – GPS on a Flat Earth
On the day when aliens ﬁnally attacked humanity, nobody could have anticipated their weapon
of choice. No nuclear weapons, meteors, lasers, or giant monsters. Instead, our planet was
subjugated with the power of physics!
Speciﬁcally, the aliens transformed Earth into a two-dimensional, ﬂat surface, forever neu-
tering our space-faring capabilities. Although frustrated, humanity survived, and we resumed
our lives as best as we could. This new two-dimensional existence requires many adjustments,
including the use of GPS (Global Positioning System).
GPS normally works by using radio waves to measure the Euclidean distances from the
user to several reference points (satellites), and using these distances to calculate the user’s
coordinates. However, the now ﬂat Earth has two quirks we need to adapt to:
• Without satellites in orbit, we need to use radio towers instead. Each radio tower now
has coverage over the entire planet due to the ﬂat surface.
• Radio waves, which propagate diﬀerently in a two-dimensional world, require a shift from
Euclidean to Manhattan distance for accurate calculations. Given any two points (X1, Y1)
and (X2, Y2), the Manhattan distance between them is deﬁned as |X1 − X2| + |Y1 − Y2|.
Your task is to write software for these adapted GPS calculations. Given a list of locations
of N reference radio towers and their respective Manhattan distances to the GPS user, your
algorithm must provide a list of possible locations of the user. These potential user locations
are limited to those that are exactly at the measured Manhattan distance from each reference
radio tower. The GPS is still in the initial test phase, so the user’s true location is limited to
integer coordinates.
Input
The ﬁrst line contains an integer N (1 ≤ N ≤ 105) indicating the number of reference radio
towers.
Each of the next N lines describes a tower with three integers X, Y (−104 ≤ X, Y ≤ 104),
and D (0 ≤ D ≤ 4 × 104), representing that a tower with coordinates (X, Y ) is at Manhattan
distance D from the GPS user. No two towers have the same location. It is guaranteed that
the input data is reliable, pinpointing a non-empty ﬁnite set of possible locations for a user
with integer coordinates.
Output
Output several lines. Each line must contain a diﬀerent pair of integers Xu and Yu indicating
that (Xu, Yu) is a user location compatible with the input data. The lines must be sorted by
non-decreasing Xu value, breaking ties by increasing Yu value.
Sample input 1
Sample output 1
2
1 1 5
7 0 4
4 -1
5 2
Sample input 2
Sample output 2
2
1 1 5
5 5 3
2 5
3 4
4 3
5 2
ICPC Latin American Regional – 2023
13
Problem H – Health in Hazard
In the frozen wilderness, a polar bear makes its home on a vast glacier, represented as a 2D
plane. The coordinates of the bear’s den are (0, 0). To be healthy, each time the bear wakes up
in its den, it walks to any point at distance exactly D from the den (measured using Euclidean
distance).
With the bear facing the challenges of a changing climate, a team of dedicated scientists
and mathematicians has set out to assist. They have received a detailed report ﬁlled with
predictions of the impending impact of global warming on the glacier in the coming days. The
report contains the predictions in chronological order, and each of them is represented by an
inﬁnite line that corresponds to a melting event. After each prediction comes true, the line
that represents it can no longer be crossed by the bear.
Initially, the glacier is considered to be inﬁnitely large in all directions, and the bear can
roam freely. However, as the team of scientists and mathematicians, you understand the bear’s
dilemma: according to the predictions, the glacier might eventually shrink in such a way that
the bear can no longer be healthy. Your task is to calculate the earliest moment in which this
will happen, that is, when no point at distance exactly D from the den can be reached by the
bear.
The ﬁgure below depicts the ﬁrst sample. The circumference contains the points at distance
exactly D from the den. When just the ﬁrst three predictions are considered (solid lines), the
bear can still reach points in the circumference. Once the fourth prediction (dashed line) is
also considered, no point in the circumference can be reached from the den.
Input
The ﬁrst line contains an integer N (1 ≤ N ≤ 2 × 105) and a rational number D with at
most ﬁve digits after the decimal point (1 ≤ D ≤ 106). The value N indicates the number of
predictions, while D represents the distance from the den.
Each of the next N lines describes a prediction with four integers X1, Y1, X2 and Y2
(−106 ≤ X1, Y1, X2, Y2 ≤ 106 and (X1, Y1) (cid:54)= (X2, Y2)), which deﬁne an inﬁnite line in the
plane passing through (X1, Y1) and (X2, Y2). Each prediction indicates that the corresponding
line can no longer be crossed by the bear. Predictions are given in chronological order and they
are identiﬁed by distinct integers from 1 to N , according to that order. It is guaranteed that
no prediction deﬁnes a line passing through the den.
ICPC Latin American Regional – 2023
14
Output
Output a single line with an integer identifying the earliest prediction that indicates that
no point at distance exactly D from the den can be reached by the bear. If this situation never
occurs, output the character “\*” (asterisk) instead. It is guaranteed that variations in the value
of D within a range of ±10−5 from the value given in the input do not alter the output.
Sample input 1
Sample output 1
5 4.321
-2 -1 3 -2
1 6 3 -2
1 6 -2 -1
-3 4 3 3
-2 1 5 4
4
Sample input 2
Sample output 2
5 2
1 0 1 1
-1 0 -1 -1
3 1 1 3
1 3 3 1
0 4 4 0
\*
ICPC Latin American Regional – 2023
15
Problem I – Inversions
Every year, mathematicians and computer scientists from around the globe gather for the
prestigious Inversion Counting Puzzle Contest (ICPC). For the next ICPC, the organizers had
prepared the following challenge: given a string S consisting of lowercase letters, count the
number of inversions in it. An inversion is a pair of indices i < j such that Si (the letter at
position i) comes after Sj in the alphabet.
However, just last month, a group of outstanding researchers devised a sophisticated algo-
rithm that can count the inversions in a string extremely fast. While this was great news for
the advancement of science, it has been a nightmare for the ICPC staﬀ, since their planned
challenge is now obsolete.
This issue escalated to the head problem setter, who then presented a clever idea. Instead
of simply receiving a string S, they should ask participants to repeat this string N times
before counting the inversions. If the judges then set N to be large enough, at some point
the algorithm proposed by the researchers will start to be too slow. Happy with this idea, the
ICPC staﬀ went ahead with organizing the next contest.
Unfortunately, now the judges don’t know the answers to the input ﬁles anymore, and
therefore can’t judge submissions! The ICPC has just kicked oﬀ, and participants are about
to start submitting their solutions. Please help the judges by computing the answers, so that
the ICPC can run smoothly.
Input
The ﬁrst line contains a string S (1 ≤ |S| ≤ 105), which is made of lowercase letters.
The second line contains an integer N (1 ≤ N ≤ 1012) indicating how many times the
string S is to be repeated.
Output
Output a single line with an integer indicating the number of inversions in the string SN (S
repeated N times). Because this number can be very large, output the remainder of dividing
it by 109 + 7.
Sample input 1
Sample output 1
ba
1
1
Sample input 2
Sample output 2
ab
3
3
Sample input 3
Sample output 3
zkba
1
6
Sample input 4
Sample output 4
cab
7
77
ICPC Latin American Regional – 2023
16
Problem J – Journey of the Robber
Monopolis is a beautiful and wealthy country. Among its impressive features is the layout of
the country, where N cities are interconnected by N − 1 roads of equal length, allowing to
travel between any two cities.
Another unique feature of Monopolis is that each city has a single bank with a diﬀerent
amount of money. Thus, it is possible to assign a distinct number from 1 to N to each city,
representing its wealth ranking relative to the other cities, with city 1 having the least money
and city N having the most.
Rob is planning a “business trip” to Monopolis. Rob’s business is, in fact, robbing. Robbing
banks, to be more precise. Rob is an ambitious robber and follows a particular modus operandi:
he only targets banks with more money than the one he just robbed. Thus, after robbing in a
city i, he moves to the closest city having more money. If there are multiple cities with more
money than i at the same distance, he selects the one with the least money. If there’s no city
richer than i, he remains in the same city and reﬂects on his actions.
Even though Rob is very set on his modus operandi, he is still planning his business trip
to Monopolis, and then he asks for your assistance. Rob wants to know for each city i which
would be the next city to visit in case his ﬁrst heist is at city i.
Input
The ﬁrst line contains an integer N (1 ≤ N ≤ 105) representing the number of cities in
Monopolis. Each city is identiﬁed by a distinct integer from 1 to N , in increasing order of
wealth.
Each of the next N − 1 lines contains two integers U and V (1 ≤ U, V ≤ N and U (cid:54)= V ),
indicating that there is a two-way road between cities U and V . It is guaranteed that there is
a path between each pair of cities using the given roads.
Output
Output a single line with N integers, such that the i-th of them indicates the next city Rob
would visit in case his ﬁrst heist is at city i.
Sample input 1
6
1 6
2 5
4 5
3 5
5 6
Sample input 2
5
5 1
1 3
3 2
2 4
Sample output 1
6 5 5 5 6 6
Sample output 2
3 3 4 5 5
Sample input 3
Sample output 3
1
1
ICPC Latin American Regional – 2023
17
Problem K – Keen on Order
Nloglonia is hosting a movie festival that spans N days. There are K distinct movies, and
on each of the N days, one of them will be displayed. Each of the available movies might be
displayed on multiple days or not displayed at all during the festival.
The festival schedule is given as an integer array V of size N , with 1 ≤ Vi ≤ K, indicating
which movie will be shown on each day. Bob wants to watch all K movies, and he ﬁrmly
believes that the order in which he watches them will signiﬁcantly aﬀect his experience. So
now he wonders: is it true that for every order of the movies, he would be able to pick K days
to visit the festival and watch those movies in that given order? More formally, is it true that
every permutation of 1, 2, . . . , K is a subsequence of V ? If this is not the case, Bob also wants
you to ﬁnd some permutation (any one) that is not.
Input
The ﬁrst line contains two integers N and K (1 ≤ N, K ≤ 300), indicating respectively the
number of days the movie festival lasts and the number of movies available for display.
The second line contains N integers V1, V2, . . . , VN (1 ≤ Vi ≤ K for i = 1, 2, . . . , N ),
indicating that the movie Vi will be displayed on day i.
Output
Output a single line with K integers showing a permutation of 1, 2, . . . , K which is not
If every permutation is a subsequence of V , output the character “\*”
a subsequence of V .
(asterisk) instead.
Sample input 1
9 3
1 2 3 1 2 3 1 2 3
Sample output 1
\*
Sample input 2
Sample output 2
11 4
1 2 3 4 2 3 3 2 4 1 4
3 4 1 2
Sample input 3
Sample output 3
11 4
1 2 3 4 2 3 3 2 4 1 4
4 1 2 3
Sample input 4
5 6
6 5 4 3 2
Sample output 4
6 5 4 3 2 1
ICPC Latin American Regional – 2023
18
Problem L – Latam++
The world does not have enough programming languages yet. To help with that, the Internal
Committee for the Perfection of C (ICPC) is planning to build a brand new programming
language: Latam++.
In Latam++, a variable name consists exclusively of one or more lowercase letters of the
English alphabet. A valid expression is a “well-formed” string, expressing how to combine
variables by using the four arithmetic binary operators “+”, “-”, “\*” and “/”, possibly with
parentheses.
Formally, valid expressions are exactly those strings that can be produced by the following
rules.
• A variable name is a valid expression.
• Surrounding any valid expression in parentheses produces another valid expression.
• If A and B are valid expressions, then the concatenation AcB is a valid expression, where
c is any of the four arithmetic binary operators “+”, “-”, “\*” and “/”.
Thus, the following are all valid expressions:
• a+b
• a+b\*(c+b)
• atoms+boots\*(charly+bob)
• (((a)))\*(bbasdsaqwe/a/a/a)
On the contrary, the following are not valid expressions:
• a+
• a+b(c+b)
• atoms+boots\*((charly+bob)
• ((()))\*(bbasdsaqwe/a/a/a)
The language is far from complete, and it will likely take ICPC decades of debates until the
ﬁrst version of Latam++ is released. Meanwhile, we will focus only on a speciﬁc and very special
feature of its compiler, called Automatic Valid Substring Expression Counting (AVSEC).
AVSEC is an extremely useful feature, where the compiler reports the total number of
substrings of a given string that are valid expressions. Your task is to implement AVSEC.
For counting purposes, two substrings are considered diﬀerent if they start or end at diﬀerent
indexes, even if the corresponding strings are identical (that is, they are the same sequence of
characters).
Input
The input consists of a single line that contains a string S (1 ≤ |S| ≤ 2 × 105), which is
made up of lowercase letters, opening or closing parenthesis, and the four characters “+”, “-”,
“\*” and “/”.
ICPC Latin American Regional – 2023
19
Output
Output a single line with an integer indicating the number of substrings of S that are valid
expressions.
Sample input 1
a+b(c+b)
Sample output 1
7
Explanation of sample 1:
The seven substrings are “a”, “a+b”, “b” (third character), “(c+b)”, “c”, “c+b”, and “b”
(seventh character).
Sample input 2
Sample output 2
aa
3
Sample input 3
Sample output 3
a-a
3
ICPC Latin American Regional – 2023
20
Problem M – Meeting Point
Your friend Pedro always gets very excited for group activities. In his excitement, he runs so
fast to the meeting point that he gets tired before arriving. One day, you decided to gather
data on this phenomenon and, surprisingly, noticed that he consistently gets tired exactly at
the midpoint of his route. In other words, he gets tired when he has traveled half the distance
he was going to travel.
Your city has N crossroads identiﬁed by distinct integers from 1 to N , and M two-way roads.
Each road has a length and connects a speciﬁc pair of crossroads, in such a way that there is a
path in the city between every pair of crossroads. The distance between two crossroads is the
length of a minimum path between those crossroads.
Pedro lives at crossroad P , and your group of friends decided to meet at crossroad G later
today. After thinking for a while, you devised the following plan so that Pedro arrives on time.
You will tell him a misleading meeting point so that he gets tired exactly at G. To make this
plan work, crossroad G must belong to every path that Pedro could possibly take while going
from P to the misleading meeting point, and for each such path, Pedro must get tired exactly
at G. Fortunately, you know that Pedro is a good planner and would never take a path longer
than needed.
Now you wonder, which crossroads would work as that misleading meeting point?
Input
The ﬁrst line contains two integers N (2 ≤ N ≤ 105) and M (1 ≤ M ≤ 105), indicating
respectively the number of crossroads and the number of roads in the city. Each crossroad is
identiﬁed by a distinct integer from 1 to N .
The second line contains two integers P and G (1 ≤ P, G ≤ N and P (cid:54)= G), denoting
respectively the crossroad where Pedro lives and the correct meeting point.
Each of the next M lines describes a road with three integers U , V and D (1 ≤ U, V ≤ N ,
U (cid:54)= V and 1 ≤ D ≤ 109), representing that there is a two-way road of length D between
crossroads U and V .
It is guaranteed that there is a path between each pair of crossroads using the given roads,
and there is at most one road between each pair of crossroads.
Output
Output a single line with an increasing list of integers indicating the crossroads that would
work for your plan. If no crossroad would work, output the character “\*” (asterisk) instead.
Sample input 1
Sample output 1
2 4
4 5
1 3
1 3 1
2 1 3
2 4 3
4 3 1
3 2 1
ICPC Latin American Regional – 2023
21
Sample input 2
Sample output 2
4
4 5
1 3
1 3 1
2 1 2
2 4 3
4 3 1
3 2 1
Sample input 3
Sample output 3
3 2
1 2
1 2 100000
2 3 99999
\*
Sample input 4
Sample output 4
4 4
4 3
3 4 1
4 1 1
1 2 1
2 3 1
\*
