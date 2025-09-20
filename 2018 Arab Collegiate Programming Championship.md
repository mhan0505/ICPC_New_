International Collegiate Programming Contest, Arab Collegiate Programming Contest (2018)
Sharm El-Sheikh, 2018
Problem A. Awesome Shawarma
Input ﬁle:
Output ﬁle:
Balloon Color:
awesome.in
standard output
Silver
Fouad has a raw awesome shawarma, and he is in a city which is represented as an undirected tree. He
heard that there is a magical oven that will cook the Shawarma, to make it so delicious. However, In order
to acquire the magical oven, there need to be two conditions that should be satisﬁed in this city:
• One extra edge that must be added to join two diﬀerent nodes in the tree (It is allowed to join two
nodes, which were previously connected by a direct edge).
• The number of bridges after adding the new edge should be between [L, R] inclusively.
Please help Fouad to acquire the magical oven, to cook the awesome shawarma by counting in how many
ways he can add an edge that satisﬁes the conditions above.
Input
The ﬁrst line of the input ﬁle contains a single integer T , the number of test cases.
Each test case begins with a line containing three integers N , L, and R (2 ≤ N ≤ 105, 0 ≤ L ≤ R ≤ N −1),
in which N is the number of nodes, and L and R are the minimum and maximum numbers of allowed
bridges, respectively.
Then N − 1 lines follow, each line contains two integers Xi and Yi (1 ≤ Xi, Yi ≤ N ), giving an edge
between nodes Xi and Yi.
Output
For each test case, print a single line containing the number of ways to add one new edge such that the
number of bridges in the new graph is within the range [L, R] inclusively.
awesome.in
standard output
6
10
Example
2
5 1 2
1 2
2 3
4 5
2 4
5 1 3
1 2
2 3
4 5
2 4
Note
A bridge in a graph is an edge, such that if it is removed, the graph will become disconnected.
In the second sample, the result is acquired by connecting an edge between any two diﬀerent nodes.
Page 1 of 16
International Collegiate Programming Contest, Arab Collegiate Programming Contest (2018)
Sharm El-Sheikh, 2018
Problem B. Baklava Tray
Input ﬁle:
Output ﬁle:
Balloon Color:
baklava.in
standard output
Cyan
In the ACPC closing, the contestants decided to celebrate their hard work during the whole season by
getting a very large tray of Baklava (Baklawa).
During the order process, they started to watch the baker making trays for other customers. They noticed
that he ﬁrst draws an N -sided regular polygon with area 1 and put crushed hazelnut on the whole polygon,
then he proceeds to draw the second polygon inside it by joining the midpoints of the sides of the ﬁrst one
and then put cashews on this polygon. Then, he proceeds with diﬀerent types of nuts to draw an inﬁnite
sequence of N -sided polygons inside each other and each of them is formed by joining the midpoints of
the sides of the latest drawn polygon. Consequently, the outer most polygon contains one type of nuts
(hazelnuts), the second polygon contains two types (hazelnuts and cashews) and so on; this way, each
polygon contains all the nuts of the polygons preceding it as well.
After the baker is done with the contestants’ order, 104 persons with their forks will hit the tray at
random places only once (yes people from other hotels all over Sharm were excited about this tray). The
deliciousness factor is then computed by summing the number of nut types hit by the fork of each person
and this is computed independently for each person. Please note that, if a person hits the ith inner-most
polygon, then he will hit exactly i nut types.
Help the Regional Contest Director determine the expected deliciousness factor for a tray with N sides.
The ﬁrst three polygons for N = 5.
Input
The ﬁrst line of the input contains a single integer T specifying the number of test cases.
Each test case consists of a single line containing a single integer N (3 ≤ N ≤ 800) representing the
number of sides of the tray.
Output
For each test case, print a single line containing a single decimal number (rounded to exactly 5 decimal
places) representing the expected deliciousness factor for the corresponding test case.
The output will be checked with a relative error, therefore a small diﬀerence in the output integer values
might be tolerated.
Page 2 of 16
International Collegiate Programming Contest, Arab Collegiate Programming Contest (2018)
Sharm El-Sheikh, 2018
Example
5
3
4
5
10
50
Note
baklava.in
standard output
13333.33333
20000.00000
28944.27191
104721.35955
2536365.55794
A regular polygon of N sides is a polygon where all the sides are of the same length, and all the inner
angles are the same.
Page 3 of 16
International Collegiate Programming Contest, Arab Collegiate Programming Contest (2018)
Sharm El-Sheikh, 2018
Problem C. Coﬀee
Input ﬁle:
Output ﬁle:
Balloon Color:
coffee.in
standard output
Green
Given the prices of diﬀerent types of coﬀee (latte, cappuccino, · · · ) for each size (small, medium, and
large), and a list of orders of a group of persons. Your task is to ﬁnd how much will each person pay
eventually. The cost that a person needs to pay is the cost of coﬀee he/she ordered in addition to the
delivery fees. The delivery fees for each person are 100$ divided by the number of persons (rounded down).
Eventually, the ﬁnal cost should ignore 1$ greater or less than what should be paid to the nearest multiple
of 5 (i.e 44$ and 46$ will be rounded to 45$. However, 47$ and 48$ will not be changed).
Input
The ﬁrst line of the input contains a single integer T specifying the number of test cases.
Each test case begins with a line containing two integers C and P (1 ≤ C, P ≤ 100), in which C is the
number of diﬀerent types of coﬀees, and P is the number of unique persons.
Then C lines follow, giving the coﬀee types. Each line contains a string N and three integers S, M , and
L (1 ≤ S, M, L ≤ 100), in which N is a coﬀee name, S, M , and L are the prices for small, medium, and
large sizes, respectively. Each coﬀee type will appear exactly once per test case.
Then P lines follow, giving the list of orders. Each line contains three strings X, Y , and Z, in which X is a
person name, Y is the coﬀee size (Y ∈ {small, medium, large}), and Z is a coﬀee name. It is guaranteed
that all the given P names are distinct, and each person will order coﬀee type that exists.
Both the coﬀee and person names are non-empty strings consisting of lowercase and uppercase English
letters with a length of no more than 15 letter.
Output
For each test case, print P lines in which each line contains two space-separated values, the name of the
person and the total cost he/she will pay for his/her order. Print the persons in the same order as given
in the input.
Example
coffee.in
1
3 3
cappuccino 28 34 41
latte 25 31 38
flatwhite 26 33 47
Mohammed medium cappuccino
Mostafa large latte
Ahmad small flatwhite
Note
standard output
Mohammed 67
Mostafa 70
Ahmad 60
The delivery fees is 100$ and divided by 3 persons, so each of them will pay (cid:98) 100
3 (cid:99) = 33$.
• The cost for “Mohammed” is 34$ for drinks, 33$ for delivery fees, this will be 67$, which is the ﬁnal
cost.
• The cost for “Mostafa” is 38$ for drinks, 33$ for delivery fees, which will be 71$, then 1$ is ignored
to the nearest multiple of 5, so the ﬁnal cost is 70$.
Page 4 of 16
International Collegiate Programming Contest, Arab Collegiate Programming Contest (2018)
Sharm El-Sheikh, 2018
• The cost for “Ahmad” is 26$ for drinks, 33$ for delivery fees, which will be 59$, then 1$ is ignored to
the nearest multiple of 5, so the ﬁnal cost is 60$.
Page 5 of 16
International Collegiate Programming Contest, Arab Collegiate Programming Contest (2018)
Sharm El-Sheikh, 2018
Problem D. Dull Chocolates
Input ﬁle:
Output ﬁle:
Balloon Color:
dull.in
standard output
Yellow
Fouad wants to eat a chocolate bar, so he bought a rectangular chocolate bar that has N rows and M
columns of chocolate.
Fouad found that most of the cells in that chocolate bar are dark chocolate except for K cells which are
white chocolate. Now, he wants to eat a preﬁx sub-grid of the bar. A preﬁx sub-grid is a rectangular
sub-grid that starts at the ﬁrst cell (1, 1) and ends at any cell (i, j). Fouad is also wondering how many
perfect preﬁx sub-grids of the bar. A perfect preﬁx sub-grid is a one that contains an odd number of white
chocolate cells.
Help Fouad ﬁnd the number of perfect preﬁx sub-grids and non-perfect preﬁx sub-grids.
Input
The ﬁrst line of the input containing a single integer T specifying the number of test cases.
Each test case begins with a line containing three integers N , M , and K (1 ≤ N, M ≤ 109, 0 ≤ K ≤ 103),
in which N and M are the number of rows and columns in the chocolate bar, respectively, and K is the
number of white chocolate cells.
Then K lines follow, each line containing two integers Xi and Yi (1 ≤ Xi ≤ N , 1 ≤ Yi ≤ M ), giving the
positions of the white chocolate cells. It is guaranteed that all the given positions are unique.
Output
For each test case, print a single line containing two space-separated integers representing the number of
perfect preﬁx sub-grids and non-perfect preﬁx sub-grids, respectively.
dull.in
standard output
0 9
4 5
14 11
Example
3
3 3 0
3 3 1
2 2
5 5 5
1 5
2 1
3 3
4 2
5 4
Note
In the second test case, the chocolate bar can be represented as follows:
ddd
dwd
ddd
in which ‘d’ represents dark chocolate cells while ‘w’ represents white chocolate cells. There are four perfect
preﬁx sub-grids that end at cells: (2, 2), (2, 3), (3, 2), and (3, 3).
Page 6 of 16
International Collegiate Programming Contest, Arab Collegiate Programming Contest (2018)
Sharm El-Sheikh, 2018
Problem E. Exciting Menus
Input ﬁle:
Output ﬁle:
Balloon Color:
exciting.in
standard output
White
In a restaurant, given N menus, where the menus are represented by the strings S1, · · · , SN . Each string
Si is associated with an array Ai (of the same length) of joy levels. In this problem, you should choose
a submenu deﬁned by three integers (i, j, k), where i is the index of one of the menus, and j, k specify a
substring of this chosen menu.
We need to ﬁnd the submenu of the highest quality, where the quality Q is deﬁned by the function:
Q(i, j, k) = popularity(Si
j,k) · Ai
k · |Si
j,k|
• Si
j,k = The substring [j, k] (where j, k are one-based, inclusive) of the string Si.
• popularity(Si
j,k) = number of menus (from S1, · · · , SN ) that contain the submenu-string Si
j,k as a
preﬁx.
• |Si
j,k| is the size of the submenu, which is the length of the substring representing the submenu.
• Ai
k is the joy level of the submenu (kth entry of the ith array), please note that the index j is not
used here.
Can you ﬁnd the submenu of the highest quality? Please output the corresponding highest quality of the
function Q.
Input
The ﬁrst line of the input contains a single integer T specifying the number of test cases.
Each test case begins with a line containing an integer N (1 ≤ N ≤ 105) specifying the number of menus
in the restaurant.
Then N lines follow, the ith line contains a string Si representing the ith menu. All the menus are non-
empty strings consisting of lowercase English letters, and the sum of their lengths will not exceed 105 per
test case.
Then N lines follow, the ith line contains array Ai, in which Ai has the same length as string Si and
(0 ≤ Ai
k ≤ 109). The values of each array are space-separated.
Output
For each test case, print a single line containing an integer Q representing the maximum quality
corresponding to the best submenu (i, j, k).
Page 7 of 16
International Collegiate Programming Contest, Arab Collegiate Programming Contest (2018)
Sharm El-Sheikh, 2018
exciting.in
standard output
500
600
Example
2
2
aabaa
aa
0 0 0 0 100
0 1
4
bbbaa
aa
aab
aax
0 0 0 0 100
0 0
0 0 0
0 0 0
Note
The triples corresponding to the answers of the two given cases are (1, 1, 5) and (1, 4, 5).
Page 8 of 16
International Collegiate Programming Contest, Arab Collegiate Programming Contest (2018)
Sharm El-Sheikh, 2018
Problem F. Flipping El-fetiera
Input ﬁle:
Output ﬁle:
Balloon Color:
fetiera.in
standard output
Orange
Fouad was craving for Fetiera, so he went to a Fetier restaurant and ordered one. The chef told him that
he sells a square Fetiera in the form of a N × N matrix.
On the surface of the Fetiera, there is one Semsema on each 1 × 1 cell of the Fetiera. Each Semsema can
be either on the top side or the bottom side of the Fetira, but he cannot have two Semsemas in one cell
on both sides.
Fouad loves to watch the chef ﬂipping Fetiera, and this one was way more interesting than usual. The
chef chooses a random (uniformly at random) rectangular submatrix and ﬂips it in place. Whenever he
ﬂips a submatrix of the Fetira, the Semsemas which were on top will be on the bottom and vice versa.
Given the initial state of the Fetiera, and knowing that the chef did the ﬂipping K times, Fouad was
wondering how many Semsemas will be on the top side of it. Therefore, he is asking you to help him ﬁnd
the expected number of Semsemas on the top side.
Input
The ﬁrst line of input contains a single integer T specifying the number of test cases.
Each test case begins with a line containing two space-separated integers N and K (1 ≤ N ≤ 300,
0 ≤ K ≤ 300), in which N is the size of the Fetiera matrix, and K is the number of ﬂipping operations.
Then N lines follow, each line i contains N space-separated values Fi1, · · · , FiN (Fij ∈ {0, 1}), in which
Fij representing the top side of the jth cell in the ith row of the Fetiera (1 means the Semsema is on the
top side and 0 means the Semsema is on the bottom side in the initial conﬁguration).
Output
For each test case, print a single line containing a single decimal number (rounded to exactly 5 decimal
places) representing the expected number of Semsemas on the Fetiera after making the ﬂipping operation
for exactly K times. The output will be checked with a relative error.
fetiera.in
standard output
7.57280
4.58728
Example
2
4 2
1 0 1 1
0 0 0 1
1 0 0 0
0 0 0 0
3 3
1 1 1
0 0 0
1 0 0
Page 9 of 16
International Collegiate Programming Contest, Arab Collegiate Programming Contest (2018)
Sharm El-Sheikh, 2018
Problem G. Greatest Chicken Dish
gcdrng.in
standard output
Gold
Input ﬁle:
Output ﬁle:
Balloon Color:
Fouad, the ACPC judges, and organizers were hungry, so they went to a restaurant. This restaurant makes
chicken cubes in seekh (skewers), such that each seekh has N chicken cubes in which the ith cube has
an integer Ai that represents the mixture of spices used to cook that cube. A set of successive cubes are
considered delicious from Fouad’s perspective when the greatest common divisor (GCD) of their mixture
of spices is exactly equal to D.
Since Fouad wants to try many sub-parts of the seekh, he keeps asking the judges some queries such that
each query consists of three integers L, R, and D, and he wants to know what is the number of consecutive
sub-parts of the seekh in the range AL, AL+1, · · · , AR that the GCD of their mixtures of spices is equal
to D; that is the count of all pairs (i, j) such that gcd(Ai, Ai+1, · · · , Aj) = D and L ≤ i ≤ j ≤ R.
Since the judges want to relax and not solve problems and just eat, they asked you to solve this problem
for them. Can you solve it?
Input
The ﬁrst line of the input contains a single integer T specifying the number of test cases.
Each test case begins with a line containing two integers N and Q (1 ≤ N ≤ 105, 1 ≤ Q ≤ 5 · 104), in
which N is the number of chicken cubes in a seekh, and Q is the number of queries Fouad will ask.
Then a line follows containing N integers A1, · · · , AN (1 ≤ Ai ≤ 106), in which Ai represents the mixture
of spices used to cook the ith chicken cube.
Then Q lines
(1 ≤ L ≤ R ≤ N, 1 ≤ D ≤ 106), giving the queries.
each line
contains
follow,
three
space-separated integers L, R,
and D
Output
For each test case, print a single line per query containing the number of consecutive sub-parts of the
seekh in the given range [L, R] that the GCD of their mixtures of spices is equal to D.
Example
gcdrng.in
standard output
1
8 4
1 12 24 8 4 16 2 3
3 7 4
1 8 1
1 4 3
2 6 4
Note
6
14
0
9
Greatest Common Divisors of multiple arguments is computed recursively according to the equation
gcd(x1, x2, · · · , xn) = gcd(gcd(x1, · · · , xn−1), xn).
Page 10 of 16
International Collegiate Programming Contest, Arab Collegiate Programming Contest (2018)
Sharm El-Sheikh, 2018
Problem H. Hawawshi Decryption
Input ﬁle:
Output ﬁle:
Balloon Color:
hawawshi.in
standard output
Pink
Hawawshi is a traditional dish in Egypt, it’s really appreciated that there are people who are storing it
in highly secure safes. The safes are encrypted by a pseudo-random number generator that generates a
sequence of random numbers according to the equation: Rn+1 = (a · Rn + b) mod p, where a, b, and p
are integers, p is a prime number, and R0 is the ﬁrst generated number which is also known as the seed
of the sequence.
Some secret information has been delivered to you that the seed of the random generator was an
integer selected at random from the range [A, B] inclusively, furthermore, that the key number of the
Hawawshi-safe is a number that appeared as one of the ﬁrst N generated random numbers (namely,
R0, R1, · · · , RN −1). You are going to try some diﬀerent key numbers X, but ﬁrst, you need to know what
is the probability that X has appeared in the ﬁrst N generated random numbers?
Input
The ﬁrst line of the input contains a single integer T specifying the number of test cases.
Each test case consists of a single line containing seven integers N , X, A, B, a, b, and p.
(1 ≤ N, X, A, B, a, b ≤ p − 1, 1 < p < 108, 1 ≤ A ≤ B ≤ min(100, p − 1)), in which p is a prime number.
Output
For each test case, print a single line containing a reduced fraction q/r (q, r are integers) representing the
probability that the number X appears in the ﬁrst N generated random numbers (by the pseudo-random
number generator given). It’s guaranteed that it is possible to represent the probability as a reduced
fraction of integers as requested.
Example
5
2 2 4 5 2 1 7
6 3 4 5 2 1 7
2 2 1 5 2 1 7
4 5 5 5 4 7 11
4 6 5 5 4 7 11
Note
hawawshi.in
standard output
1/2
0/1
2/5
1/1
0/1
As a demonstration of the pseudo-random number generator, if a = 2, b = 1, p = 7, R0 = 2, then the
generated numbers are 2, 5, 4, 2, 5, 4, 2, 5, 4, · · · .
In the last two test cases, a = 4, b = 7, p = 11, R0 = 5, and therefore the generated sequence is 5, 5, 5, · · · .
Page 11 of 16
International Collegiate Programming Contest, Arab Collegiate Programming Contest (2018)
Sharm El-Sheikh, 2018
Problem I. Ice-cream Knapsack
Input ﬁle:
Output ﬁle:
Balloon Color:
icecream.in
standard output
Blue
There is a wonderful ice-cream shop that contains N ice-creams, such that each ice-cream is represented
by two numbers Ci and Hi denoting the number of calories and the happiness value, respectively.
You want to buy exactly K ice-creams such that the calories of the densest ice-cream (the one with most
calories) are as minimal as possible. If there is more than one way to do that, you want to maximize
the total happiness of the ice-creams you will buy, that is the sum of the happiness values of the chosen
ice-creams.
Input
The ﬁrst line of the input contains a single integer T specifying the number of test cases.
Each test case begins with a line containing two integers N and K (1 ≤ K ≤ N ≤ 105), in which N is
the number of ice-creams in the shop, and K is the number of ice-creams you want to buy.
Then a line follows containing N integers C1, · · · , CN (0 ≤ Ci ≤ 109), in which Ci is the number of
calories in the ith ice-cream. Then a line follows containing N integers H1, · · · , HN (0 ≤ Hi ≤ 109), in
which Hi is the happiness value of the ith ice-cream.
Output
For each test case, print a single line containing two space-separated integers representing the calories of
the densest ice-cream you will buy and the total happiness of the ice-creams you will buy, respectively.
Remember that your goal is to buy K ice-creams such that the calories of the densest ice-cream (the one
with most calories) are as minimal as possible. If there is more than one way to do that, you want to
maximize the total happiness of the ice-creams you will buy.
Example
1
5 3
1 2 3 4 5
5 4 3 2 1
icecream.in
standard output
3 12
Page 12 of 16
International Collegiate Programming Contest, Arab Collegiate Programming Contest (2018)
Sharm El-Sheikh, 2018
Problem J. Journey to Jupiter
Input ﬁle:
Output ﬁle:
Balloon Color:
jupiter.in
standard output
Fucia
It’s the year 10, 007 AD, and all the delicious food in the Arab region has gone extinct. Luckily for you,
you made once a time travel in the past and you could taste how delicious this food was. An alien rumor
has come to you saying that there’s still remaining Arab food in Jupiter. Since the Alien rumors, unlike
humans’, are usually true, you decided to build your own spacecraft to go to Jupiter. In order to test the
control system you embedded in your spacecraft, you want to build a ﬂight simulator, which is a device
that artiﬁcially re-creates spacecraft ﬂight and the environment in which it ﬂies, for astronaut training
and other purposes.
In this problem, a ﬂight simulator consists of a 2-dimensional equilateral triangle of side length L, with
three actuators (mechanical devices, that can be treated as line segments of modiﬁable lengths) attached
to the vertices A, B, C of the triangle, respectively. The other ends of the actuators are all attached to a
static base point located at (0, 0, −H). The midpoint of the triangle (located at (0, 0, 0)) is attached to
the same base using a spherical connection, which means that the triangle can rotate in any direction but
its midpoint cannot move.
The yoke (a device used to control the rotations of the triangle) has the direction vector along
N = (Nx, Ny, Nz) which is always normal on the plane of the triangle. By changing the direction of
the yoke, the length of each actuator changes and the triangle rotates (the yoke will remain normal on
the triangle), while the midpoint remains at (0, 0, 0). Initially, all the actuators have the same length, the
triangle lies horizontally in the XY plane (i.e. z = 0) and the yoke is pointing along the positive Z-axis
(i.e. initially N = (0, 0, 1)). The point A is initially located on the negative X-axis (zA = yA = 0, xA < 0)
and the vertices A, B, C are in an anticlockwise order relative to the yoke direction.
We want you to write a program that makes the simulator rotate given a new yoke direction. Formally,
given both of a yoke direction and the location of the point A after rotation, we need you to calculate the
corresponding lengths of the actuators L1, L2, L3, which are attached to the vertices A, B, C respectively,
so that the yoke direction is still normal on the triangle.
Input
The ﬁrst line of the input contains a single integer T specifying the number of test cases.
Each test case consists of a single line containing eight integers Nx, Ny, Nz, Ax, Ay, Az, L, and H
(−500 ≤ Ax, Ay, Az, Nx, Ny ≤ 500, 1 ≤ Nz, H, L ≤ 500), in which Nx, Ny, and Nz is the yoke direction
Page 13 of 16
International Collegiate Programming Contest, Arab Collegiate Programming Contest (2018)
Sharm El-Sheikh, 2018
after rotation, Ax, Ay, and Az is the position of the point A after rotation, L is the side length of the
triangle, and H is the point in the base where actuators are attached
It is guaranteed that the following constraints hold for all test cases:
• Ax, Ay, Az (cid:54)= 0
• AxNx + AyNy + AzNz = 0
• A2
x + A2
y + A2
z = L2
3 .
Output
For each test case, print a single line containing three space-separated decimal numbers (rounded to exactly
6 decimal places), the lengths L1, L2, L3 of the actuators connected to the vertices A, B, C corresponding
to the given query.
The given input will guarantee that there is exactly one solution. The numbers will be checked with a
relative error.
Example
jupiter.in
2
13 -18 1 7 5 -1 15 12
-12 -17 1 7 -5 -1 15 3
Note
standard output
13.964240 20.238885 7.237923
8.831761 11.473743 6.507936
The ﬁgures below show diﬀerent positions of the ﬂight simulator for diﬀerent yoke directions :
Page 14 of 16
International Collegiate Programming Contest, Arab Collegiate Programming Contest (2018)
Sharm El-Sheikh, 2018
Problem K. Khoshaf
khoshaf.in
standard output
Black
Input ﬁle:
Output ﬁle:
Balloon Color:
The judges were sitting and they wanted to try Khoshaf (Mix of dried fruits soaked in Apricot juice).
They went to a restaurant to order it, however, they found that there is only one dish remaining, so they
decided to make a problem, and the ﬁrst to solve it will have this remaining dish.
The problem is as follows: Given four integers N , K, L, and R, count the number of arrays of length
N that contains integer values within the range [L, R] inclusively and has exactly K continuous sub-
intervals with sum divisible by 3. The output answer should be taken modulo 109 + 7. Please note that
the sub-intervals may overlap. Can you help the chief judge to have the ﬁnal dish?
Input
The ﬁrst line contains a single integer T specifying the number of test cases.
Each test case consists of a single line containing four integers N , K, L, and R (1 ≤ N, K ≤ 104,
1 ≤ L ≤ R ≤ 109), as described in the problem statement.
Output
For each test case, print a single line containing the number of arrays of length N that contains integer
values within the range [L, R] inclusively and has exactly K continuous sub-intervals with sum divisible
by 3. The output answer should be taken modulo 109 + 7.
Example
3
3 2 1 3
4 3 1 3
5 4 4 8
Note
khoshaf.in
standard output
6
20
1808
In the ﬁrst test case, any of the following arrays will contain exactly two sub-intervals whose sums are
divisible by 3:
[1,2,1] → The sub-intervals are [1,2] and [2,1] with indices [0,1] and [1,2] respectively.
[1,3,2] → [3], [1,3,2]
[2,1,2] → [2,1], [1,2]
[2,3,1] → [3], [2,3,1]
[3,1,3] → [3], [3]
[3,2,3] → [3], [3]
Page 15 of 16
International Collegiate Programming Contest, Arab Collegiate Programming Contest (2018)
Sharm El-Sheikh, 2018
Problem L. Looking for Taste
Input ﬁle:
Output ﬁle:
Balloon Color:
looking.in
standard output
Red
Fouad went to a restaurant and while reading the menu, he found out that it includes an interesting piece
of information about each meal. This piece of information was the tastes each meal contains.
The menu contains N meals such that each meal is represented by an integer Ai where the jth bit in the
binary representation of Ai represents the availability of taste j in this meal (1 means you will feel the
jth taste while eating it and 0 means you will not).
You will feel taste j if you eat some meals, such that any of them has the bit j equals to 1. In other words,
the tastes included by eating meals Ai and Aj are the tastes included by the number Ai (cid:12) Aj, where (cid:12)
is the bitwise OR operation.
Fouad wants to eat many meals so that he can enjoy the food as maximum as possible, but he cannot eat
more than K meals (because of his strict diet). Since not all the tastes are the same, he is asking for your
help to select a subset of K meals, such that the number representing the overall food is as maximum as
possible (the bitwise OR of the chosen meals is as maximum as possible).
Input
The ﬁrst line of the input consists of a single integer T , the number of test cases.
Each test case starts with a line containing two space-separated integers N, K (where 20 ≤ K ≤ N ≤ 105).
The second line of the test case contains N space-separated integers A1, · · · , AN (where for all i we have
0 ≤ Ai ≤ 106).
Output
For each test case, print a single line containing a single integer X representing the maximum value of
tastes Fouad can feel by eating a subset of at most K meals. If the subset of meals Fouad will eat will
contain the ith taste, then the ith bit of the number X must be 1, otherwise, the ith bit must be 0.
Example
looking.in
standard output
1
25 25
1 32 45 53 12 45 32 47 53 61 51 50 2 43
47 1 2 3 4 5 6 7 8 9 10
63
Note
In the sample, he can eat all the meals, so the result is bitwise OR of all the given numbers.
Page 16 of 16
