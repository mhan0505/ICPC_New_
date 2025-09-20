Czech ACM Student Chapter
Czech Technical University in Prague
acm
acm
cz
cz
Charles University in Prague
Slovak University of Technology
University of ˇZilina
Matej Bel University in Bansk´a Bystrica
Technical University of Ostrava
Pavol Jozef ˇSaf´arik University in Koˇsice
Masaryk University
University of West Bohemia
CTU Open Contest 2018
The CTU Open 2018 theme revolves around Binary Casino. This is not a coincidence, as casinos
and programming are very alike. For instance some games in the casino are easy and some are
not, some problems at the contest are easy and some are not. When you are lucky at a game
table, you can’t leave it, when you are stuck with a problem, you can’t leave it. Once you master
all games and win lots of money, you return gladly to the casino, once you master all problems
and win lots of prizes, you return gladly to the contest.
Your programs can be written in C, C++, Java or Python programming languages. The choice
is yours but you will be fully responsible for the correctness and eﬃciency of your solutions. All
we need is the correct answer produced by your code in some appropriate time.
All programs will read text from the standard input only. The results must be written to the
standard output. You are not allowed to use any other ﬁles, communicate over network, or
create processes. Input and output formats are described in problem statements and must be
strictly followed. Values given on one line are separated by one space, if not speciﬁed otherwise.
Do not print anything more than required. Each printed text line (including the last one) should
be terminated by a newline character (“\n”), which is not considered to be a part of that line.
Good luck, thank you for coming to our contest, and see you again in 2019!
# Czech ACM Student Chapter
Czech Technical University in Prague
acm
acm
cz
cz
Charles University in Prague
Slovak University of Technology
University of ˇZilina
Matej Bel University in Bansk´a Bystrica
Technical University of Ostrava
Pavol Jozef ˇSaf´arik University in Koˇsice
Masaryk University
University of West Bohemia
CTU Open Contest 2018
Die
die.c, die.cpp, die.c11, Die.java, die.py
The boss of Binary Casino wants to have control over games played in his casino. This is
especially true in the case of dice games, as from time to time people try to cheat their way to
the victory by manipulating dice even after a throw has already occurred. Therefore, there is a
camera installed to monitor the course of every single dice game. Dice recognition, however, is
not an easy task and sometimes a camera may produce a faulty image which makes the task of
recognition impossible.
There are rasterized data available from a camera which took pictures of several dice. The task
is to write a program which determines the value of the top side of the die in the picture or
detects that the picture is corrupted. Note that the picture is transformed in such way that the
sides incident to the captured top side of the die are parallel to the x and y axis. However, it is
unknown which of the four possible rotations of the top side is depicted.
Input Speciﬁcation
The input speciﬁes the top side of a captured die. It consists of three lines, each with three
characters “o” or “:” representing a dent or a smooth surface, respectively.
Output Speciﬁcation
Output a single line with either the number represented by the captured top side of the die or
“unknown” if the image is incorrect.
Sample Input 1
Output for Sample Input 1
o:o
:o:
o:o
5
Sample Input 2
Output for Sample Input 2
::o
:o:
o::
3
Sample Input 3
Output for Sample Input 3
ooo
:::
o:o
unknown
# Czech ACM Student Chapter
Czech Technical University in Prague
acm
acm
cz
cz
Charles University in Prague
Slovak University of Technology
University of ˇZilina
Matej Bel University in Bansk´a Bystrica
Technical University of Ostrava
Pavol Jozef ˇSaf´arik University in Koˇsice
Masaryk University
University of West Bohemia
CTU Open Contest 2018
Escalators
escalators.c, escalators.cpp, escalators.c11, Escalators.java, escalators.py
Binary Casino is a very special skyscraper building consisting of N ﬂoors connected by a tricky
network of high speed escalators.
The ﬂoor connections are designed in a way that if there is an escalator going from ﬂoor A to
ﬂoor B, then there is another escalator going from ﬂoor B to ﬂoor A as well. Also, for any two
ﬂoors A and B, there is exactly one way to go from ﬂoor A to ﬂoor B.
Your manager decided to organize a promotion game to attract more customers. The game has
the following rules:
• The game is played in one or more rounds.
• In each round a customer can choose a ﬂoor S on which that round starts. At this moment
he earns some ﬁxed number of tokens t(S) associated with ﬂoor S. Then he may move to
other ﬂoors using escalators.
• If a customer decides to take an escalator from ﬂoor A to ﬂoor B and has X tokens he
has to pay X − (X AND t(B)) tokens to enter ﬂoor B, where “AND” is a bitwise AND
operator, “−” is a standard minus operator on numbers, and t(B) is a number of tokens
associated with ﬂoor B.
• A customer can decide to stop the round on any ﬂoor (including S) and keep the tokens
from that round. Then he can start a new round from any ﬂoor if it is possible.
• No two rounds may have the same pair of starting and ending ﬂoors, not even in the
opposite direction, i.e. when considering exchanged starting and ending ﬂoors.
Your manager is curious about the maximum number of tokens a customer can earn in the game.
Input Speciﬁcation
The ﬁrst line of input contains an integer N (1 ≤ N ≤ 3 · 105) describing the number of ﬂoors in
the casino skyscraper. The second line contains N integers Vi (0 ≤ Vi < 220). The i-th integer
Vi describes the number of tokens that a customer earns on the i-th ﬂoor. After that, N − 1 lines
follow. Each line contains two integers A and B (0 ≤ A, B < N ) which describe an escalator
connection between ﬂoors A and B.
Output Speciﬁcation
Output a single number – the maximum number of tokens a customer can earn.
Sample Input 1
Output for Sample Input 1
4
1 2 2 1
0 1
1 2
2 3
8
Sample Input 2
Output for Sample Input 2
48
5
7 3 5 6 7
0 1
1 2
2 3
2 4
Czech ACM Student Chapter
Czech Technical University in Prague
acm
acm
cz
cz
Charles University in Prague
Slovak University of Technology
University of ˇZilina
Matej Bel University in Bansk´a Bystrica
Technical University of Ostrava
Pavol Jozef ˇSaf´arik University in Koˇsice
Masaryk University
University of West Bohemia
CTU Open Contest 2018
Moving Furniture
furniture.c, furniture.cpp, furniture.c11, Furniture.java, furniture.py
Binary Casino had been open nonstop for a long period of time. It desperately needed renovation
as the substantial damage to its carpet and furniture did not look good. While renovation took
place, four-legged game tables from all game rooms were deposited in a storage room.
Your task is not diﬃcult. You were asked by your boss to move the game tables to the exactly
same place where they were positioned before. Each game table desk is a square and the table
legs are located exactly under the corners of the desk. A good thing is that there are small
hollows made by the table legs in the carpet at places where the game tables were standing
before renovation and you know how many tables were in the room. Another good thing is
that your boss does not remember where exactly were the tables placed. The bad thing is that
your boss knows the total area of all game tables in the room and insists on the number being
preserved.
You have to use every hollow in the carpet to place the game tables, placing one table leg into
each hole. The tables cannot overlap.
Input Speciﬁcation
The ﬁrst line of input contains an integer N (1 ≤ N ≤ 3 · 103), the number of game tables.
After that 4N lines follow, each containing two integers X and Y (−109 ≤ X, Y < 109) which
represent coordinates of a hollow in the carpet. The hollows are listed in an arbitrary order and
no two hollows may have the same coordinates.
Output Speciﬁcation
Output a single number – the sum of areas of all game tables in the room. The output will be
considered correct if it diﬀers by at most 10−3 from the correct answer.
Sample Input 1
Output for Sample Input 1
11
4
1 0
1 -1
0 0
0 1
-2 -1
-2 1
-1 -2
-2 -3
-3 -2
-1 1
-1 -1
-3 -1
-3 1
0 -1
-2 3
0 3
Sample Input 2
Output for Sample Input 2
1
0 0
3 4
-1 7
-4 3
25.0000
Czech ACM Student Chapter
Czech Technical University in Prague
acm
acm
cz
cz
Charles University in Prague
Slovak University of Technology
University of ˇZilina
Matej Bel University in Bansk´a Bystrica
Technical University of Ostrava
Pavol Jozef ˇSaf´arik University in Koˇsice
Masaryk University
University of West Bohemia
CTU Open Contest 2018
Split Game
game.c, game.cpp, game.c11, Game.java, game.py
For a long time, rich clientele of Binary Casino has been requesting a new way to gamble their
money. To fulﬁll their wishes, the director of Binary Casino decided to introduce a new game
called Split Your Tokens.
This game is played only when a customer is about to exit the casino. Instead of exchanging
tokens won during his visit, he may take up casino’s challenge and bet all of his earned tokens
on winning this game. Should the customer lose, all of his tokens are lost in favor of the casino.
When the game starts, the customer splits his tokens into N piles with not necessarily same
amount of tokens in each pile. The customer and the casino then exchange turns – in this game
we denote the customer as the ﬁrst player and the casino as the second player. Each player in
his turn decides which pile he wants to split and chooses a positive integer K which is smaller
than the size of the selected pile. Then the player splits the selected pile into as many piles of
size K as possible. If any tokens remain, they form another pile on their own. A player loses
the game when he can not do any more splitting. The customer (ﬁrst player) always plays ﬁrst.
The director of Binary Casino is however not sure, whether this game will be proﬁtable for the
casino in the long term. Your task is thus to determine, for a given conﬁguration of piles, which
player wins when both players play optimally.
Input Speciﬁcation
The ﬁrst line contains one integer N (1 ≤ N ≤ 2000), the number of piles. The second line
contains a sequence of N integers Pi (1 ≤ Pi ≤ 2000), Pi represents the number of tokens in the
i-th pile.
Output Speciﬁcation
Output a single line with either “First” or “Second”, depending on which player wins the game
if both play optimally.
Sample Input 1
Output for Sample Input 1
3
1 2 3
First
Sample Input 2
Output for Sample Input 2
3
1 2 2
Second
# Czech ACM Student Chapter
Czech Technical University in Prague
acm
acm
cz
cz
Charles University in Prague
Slovak University of Technology
University of ˇZilina
Matej Bel University in Bansk´a Bystrica
Technical University of Ostrava
Pavol Jozef ˇSaf´arik University in Koˇsice
Masaryk University
University of West Bohemia
CTU Open Contest 2018
Horsemeet
horsemeet.c, horsemeet.cpp, horsemeet.c11, Horsemeet.java, horsemeet.py
Traditional games such as chess or checkers, with slight modiﬁcations are also played in Binary
Casino. However, not many people play them, as these games are often referred as boring. The
visitors are more attracted to more dynamic games which cause adrenaline rushes. To attract
players to traditional games, your boss wants to introduce a chess-based game called Horsemeet.
The rules of the game are:
The game is played by two players on a 8 × 8 chessboard. One player plays a white knight and
the other player plays a black knight. The players alternate in moves, the white knight moves
ﬁrst. In each move a knight is moved from its current position to a random valid position. Valid
position within the chessboard is a position, which is two tiles away in one coordinate and one
tile away in other coordinate from the original position. All moves to a valid position are equally
probable. The ﬁrst knight to move to a tile already occupied by the other knight wins.
In order to check whether this game could be at least partially interesting to visitors you have
to determine the probability of victory for knights at given start positions. If the probabilities
of victory for both knights diﬀer by less than 10−6 the outcome of such conﬁguration is a draw.
Input Speciﬁcation
The ﬁrst line of input contains two integers A and B (1 ≤ A, B ≤ 8), the start position of the
white knight. The second line of each input consists of two integers C and D (1 ≤ C, D ≤ 8),
the start position of the black knight. You can assume both positions are distinct.
Output Speciﬁcation
Output the knight with a higher probability of victory: “white” or “black”. In case of equal
probabilities output “draw”.
Sample Input 1
Output for Sample Input 1
1 1
4 7
white
Sample Input 2
Output for Sample Input 2
1 1
8 8
black
# Czech ACM Student Chapter
Czech Technical University in Prague
acm
acm
cz
cz
Charles University in Prague
Slovak University of Technology
University of ˇZilina
Matej Bel University in Bansk´a Bystrica
Technical University of Ostrava
Pavol Jozef ˇSaf´arik University in Koˇsice
Masaryk University
University of West Bohemia
CTU Open Contest 2018
Lighting
lighting.c, lighting.cpp, lighting.c11, Lighting.java, lighting.py
The lighting system in Binary Casino is controlled by a very complex and secure mechanism,
which is connected to a central control console. At the console, the state of each light is stored
as one bit of information (0=the corresponding light is oﬀ, 1=light is on), so the complete state
of all lights in the building may be represented by a binary number a.
To avoid manipulation by unauthorized persons, the lighting system has a special method to
control the lights. Should one want to change the conﬁguration of the lights, it is necessary to
enter a binary number b which gets added to the original conﬁguration a using standard integer
summation.
You need a particular number of lights to be switched ON and you are curious what are your
chances of success. How many suitable binary numbers are there?
Input Speciﬁcation
The ﬁrst line of input contains two integers N and K (1 ≤ N ≤ 1000, 0 ≤ K ≤ N ), N
representing the number of bits of a and of b, and K the target number of lights to be switched
ON. The second line contains a binary integer a of length N .
Output Speciﬁcation
Print the number of diﬀerent nonnegative N -bit integers b such that the sum a + b has exactly
K bits set to 1. As the result might be large, output it modulo 109 + 7.
Sample Input 1
Output for Sample Input 1
4 2
1100
5
Sample Input 2
Output for Sample Input 2
10 5
1000100111
260
Sample Input 3
Output for Sample Input 3
13 1
0000000000000
13
# Czech ACM Student Chapter
Czech Technical University in Prague
acm
acm
cz
cz
Charles University in Prague
Slovak University of Technology
University of ˇZilina
Matej Bel University in Bansk´a Bystrica
Technical University of Ostrava
Pavol Jozef ˇSaf´arik University in Koˇsice
Masaryk University
University of West Bohemia
CTU Open Contest 2018
Locker Room
lockers.c, lockers.cpp, lockers.c11, Lockers.java, lockers.py
There are several strange rooms in Binary Casino and one of them is a locker room. You have
to enter the locker room several times a day, two times being a minimum (before and after your
shift). There is no key or access code needed to enter the locker room. There is a brand new
security lock system instead.
The lock system presents you with a generated puzzle which you have to solve every time you
want to enter the locker room. This system prevents possible intruders to enter the locker room,
as the puzzle takes them a long time to solve. Only employees, after working in the casino for
some time, manage to master the puzzle.
It is your second week in the casino and you have already been late three times because you
didn’t manage to solve the puzzle quickly enough. You therefore decided to write a program
which solves the puzzle. The puzzle is as follows:
You are given a cyclic string of N lowercase english letters. You have to choose and mark
substrings (continuous segments of characters) of a given length K until each character in the
string is marked. Marking a substring does not change the original string and each character
can be marked multiple times. The task is to print the lexicographically maximal substring
among chosen substrings. In addition, the printed substring has to be lexicographically minimal
possible.
For example, let “acdb” be the given string of length N = 4 and let K = 3. Then you can
choose substrings “acd” and “bac” to mark the whole string. The puzzle solution is “bac”.
Input Speciﬁcation
The ﬁrst line of input contains two integers N and K (1 ≤ N ≤ 5 · 105, 1 ≤ K ≤ N ), describing
the length of the given string and the length of marked substrings. The second line contains N
lowercase english letters – the given cyclic string.
Output Speciﬁcation
Output the lexicographically maximal substring among chosen substrings under the condition
the result is lexicographically minimal possible.
Sample Input 1
Output for Sample Input 1
4 3
acdb
bac
Sample Input 2
Output for Sample Input 2
6 2
aababa
ab
Sample Input 3
Output for Sample Input 3
10 4
abaaabaaba
aaba
Czech ACM Student Chapter
Czech Technical University in Prague
acm
acm
cz
cz
Charles University in Prague
Slovak University of Technology
University of ˇZilina
Matej Bel University in Bansk´a Bystrica
Technical University of Ostrava
Pavol Jozef ˇSaf´arik University in Koˇsice
Masaryk University
University of West Bohemia
CTU Open Contest 2018
Numbers Generator
numbers.c, numbers.cpp, numbers.c11, Numbers.java, numbers.py
Among the most popular games in Binary casino is a game called “The Binary Generator”. It
is played by multiple players and with a single coin. Each player ﬁrst chooses a sequence of
heads and tails of a given length. After that, players or the casino start ﬂipping the coin and
the winner is the player whose sequence ﬁrst appears as a contiguous subsequence of the ﬂip
results.
You believe all sequences chosen by players are equally good and so the choice of the sequence
does not matter. However, after losing all of your money, you became somewhat doubtful of
that. Write a program to prove you wrong. For a given list of sequences of heads and tails
of the same length, write the expected number of coin ﬂips which have to be performed until
one of the players’ chosen sequences appears as a contiguous subsequence in the ﬂip sequence.
The expected number of coin ﬂips is the average length of a ﬂip sequence over all possible
ﬂip sequences resulting in some player’s victory, where each ﬂip sequence is weighted by its
probability.
Input Speciﬁcation
The ﬁrst line of input contains two integers W and B (1 ≤ W ≤ 10, 1 ≤ B ≤ 30), the number
of players’ sequences and the length of players’ sequences, respectively. Next, W lines follow,
each consisting of a sequence of B letters. Each letter is either “H” for heads or “T” for tails.
Output Speciﬁcation
Output a single number – the expected number of ﬂips. The output will be considered correct
if it diﬀers by at most 0.1 from the correct answer.
Sample Input 1
Output for Sample Input 1
1 1
H
2.0
Sample Input 2
Output for Sample Input 2
2 3
HHT
THT
5.0
Sample Input 3
Output for Sample Input 3
2 3
HHH
HHT
7.0
Czech ACM Student Chapter
Czech Technical University in Prague
acm
acm
cz
cz
Charles University in Prague
Slovak University of Technology
University of ˇZilina
Matej Bel University in Bansk´a Bystrica
Technical University of Ostrava
Pavol Jozef ˇSaf´arik University in Koˇsice
Masaryk University
University of West Bohemia
CTU Open Contest 2018
Rullete
rullete.c, rullete.cpp, rullete.c11, Rullete.java, rullete.py
Binary Casino has established a new department to attract families with children. One of its
ﬁrst tasks is to design a game for children which will be not so diﬃcult to play. The result of a
week of hard work is a game called Rullete (sic!).
Each player gets a hand of 5 cards. Cards in the hand are ordered as ﬁrst, second, . . ., ﬁfth.
Each card is described by a rank and a suit. Card’s rank can be one of 2, 3, ..., 10, J, Q, K, A
and its suit can be one of D, H, C, or S (Diamonds, Hearts, Clubs, or Spades). Cards 2–10 have
scores equal to their rank and cards J, Q, K, and A all have a score of 10. Initially, a player’s
hand has a value given by the sum of scores of the cards in his hand. The initial hand value is
then changed according to the rules of the game. To make croupier’s life easier, your task is to
calculate the ﬁnal value of you hand of cards after all of the following fourteen rules are applied
in the given order:
1. If you have at least 4 cards in your hand then add 1 to the value. Also add to the value
the product of the number of J’s in your hand and the score of the ﬁrst card in your hand.
2. If you have at least 2 cards of the same suit in your hand then multiply the value by 2.
3. If you have at least one card of each suit in your hand then multiply the value by 2.
4. If the count of black (Clubs and Spades) and the count of red (Hearts and Diamonds)
cards in your hand diﬀer then add the absolute value of the diﬀerence of the counts to the
value.
5. If the value is currently even then add all positive integer divisors of the value (including
1 and the value itself) to the value.
6. If there are exactly 4 cards of rank 7 in your hand then subtract 112 from the value.
7. If the value is currently non-negative then add the score of the lowest score card in your
hand to the value.
8. If the value is currently negative then multiply the value by −1.
9. If there are at least 3 cards of Diamond suit in your hand then add 1 to the value and
then simultaneously swap ranks of all 6’s to 9’s, all 9’s to 6’s, all 2’s to 5’s, and all 5’s to
2’s in your hand.
10. If there is a straight in your hand then add ﬁve times the number of A’s in your hand to
the value.
11. If the value was modiﬁed by more than 8 rules so far then add the number of 1’s bits in
the binary representation of the value to the value.
12. If there is at least one card of rank 2 in your hand then apply once again the last rule
which changed the value (after that continue with rule 13).
13. If there is at least one card of rank 2 in your hand then add the product of all distinct
superfactors of the value to the value. A superfactor is a prime raised to the highest integer
power so that it divides the value evenly.
14. If the value is 674 you win!
A straight is a set of any 5 consecutive cards in the following order: 2, 3, 4, 5, 6, 7, 8, 9, 10, J,
Q, K, A.
Input Speciﬁcation
Input consists of a single line with ﬁve space-separated card descriptions, each containing the
card rank immediately followed by its suit.
Output Speciﬁcation
Output the score after applying all of the rules.
Sample Input 1
2D 5D JD KC AC
Sample Input 2
QC 8D JD 10S 9D
Output for Sample Input 1
170
Output for Sample Input 2
126
Czech ACM Student Chapter
Czech Technical University in Prague
acm
acm
cz
cz
Charles University in Prague
Slovak University of Technology
University of ˇZilina
Matej Bel University in Bansk´a Bystrica
Technical University of Ostrava
Pavol Jozef ˇSaf´arik University in Koˇsice
Masaryk University
University of West Bohemia
CTU Open Contest 2018
Security Guards
security.c, security.cpp, security.c11, Security.java, security.py
In the course of the last few weeks, Binary Casino has been aﬄicted by a local crime wave which
is primarily focused on casinos in the neighborhood. Although there are surveillance cameras
installed in Binary Casino, thieves usually manage to sneak out with relative ease as there is
almost nobody patrolling in the casino.
After the theft of all Friday’s earnings, the manager of Binary Casino has lost his patience and
decided to reinforce security of the casino by hiring a vast number of security guards. However,
nobody in the casino was capable of coming up with a plan on how to distribute guards across
the whole casino to maximize security. Security guards are thus scaterred across the casino in
no systematic way. Fortunately, their locations can be described by integer coordinates in a 2D
plane.
Because of the uneven distribution of security guards, in case of a reported robbery it is very
hard for security supervisors to determine which guard is closest to the location of the incident.
The task is even harder due to the constrained space in the casino which consists of endless
aisles of slot machines. This limitation forces each guard to travel from one location to another
in a sequence of steps. In each step, he/she can change each of his/her coordinates by 1, 0 or
−1. The distance between two locations is equal to the minimum number of steps the guard has
to do to get from one location to the other one.
The task is, for a given locations of guards and a set of locations of security incidents, to compute
for each incident its smallest distance to any of the guards. This will allow security supervisors
to alert appropriate guards and will greatly increase the casino security.
Input Speciﬁcation
The ﬁrst line of input contains two integers N and Q (1 ≤ N, Q ≤ 3 · 105), the number of
guards and the number of security incidents, respectively. After that, N lines follow. Each of
these lines contains two integers X and Y (0 ≤ X, Y ≤ 5000) which describe coordinates of a
guard in a 2D plane. Next, Q lines follow. Each of these lines contains two integers A and B
(0 ≤ A, B ≤ 5000) which describe coordinates of a security incident.
Output Speciﬁcation
For each of Q security incidents output a line containing shortest distance to any of the security
guards, measured in steps.
Sample Input 1
Output for Sample Input 1
2 3
0 1
4 0
5 0
4 3
1 2
1
3
1
Sample Input 2
Output for Sample Input 2
2 4
0 0
3 3
1 1
0 3
1 2
3 3
1
3
2
0
