The 2019 ICPC Asia Yinchuan Regional Contest
Ningxia Institute of Science and Technology, Sunday October 20, 2019
Problem A. Girls Band Party
Input ﬁle:
Output ﬁle:
standard input
standard output
You are currently playing a game called “Garupa”. In an event of the game, you are trying to get more
event points. You have n cards, each with its own name, color, and power. When you play the game, you
can put ﬁve cards of diﬀerent names into your deck. The base point of this event is the sum of the power
of the cards in your deck. On top of that, the event publishes a color and ﬁve names as bonus attributes,
which means that each time you have a card with a bonus color in the deck, you end up with a 20%
increase in event point. And each time you have a card with a bonus name in the deck, you will eventually
get 10% of the event point (bonus values are calculated by addition, and we round down when calculating
the ﬁnal event point). Please ﬁnd the maximum event point you will eventually get.
Input
The ﬁrst line is an integer T (1 ≤ T ≤ 50), which is the number of test cases.
For each set of input data, input a positive integer n (5 ≤ n ≤ 100000) in the ﬁrst line to indicate the
number of cards you have.
The next n lines,
integer
poweri (1 ≤ poweri ≤ 50000) separated by spaces, indicating the name, color, and power of the i-th
card. The input data ensures that there are at least ﬁve cards with diﬀerent names.
colori and a positive
two strings namei,
i-th line
input
the
The next line input ﬁve strings representing the ﬁve bonus names. The input data guarantees that the
bonus names are diﬀerent.
The last line input a string representing a bonus color.
The input data ensures that all strings consist of only uppercase and lowercase letters and the max length
of them is 10, and the sum of n in all sets of input data does not exceed 1500000.
Output
For each set of data, output only one line of a positive integer, indicating the maximum number of bonus
points that you will eventually get.
standard output
382500
Example
standard input
1
6
Saaya Power 45000
Kokoro Happy 45000
Kasumi Cool 45000
Rimi Power 45000
Aya Pure 45000
Aya Power 2000
Saaya Tae Kasumi Rimi Arisa
Power
Page 1 of 15
The 2019 ICPC Asia Yinchuan Regional Contest
Ningxia Institute of Science and Technology, Sunday October 20, 2019
Problem B. So Easy
Input ﬁle:
Output ﬁle:
standard input
standard output
Mr. G invents a new game whose rules are given as follows.
Firstly, he has a n × n matrix, all elements of which are 0 initially. Then, he follows up with some
operations: in each time he chooses a row or a column, and adds an arbitrary positive integer to all the
elements in the selected row or column. When all operations have been ﬁnished, he hides an element in
the matrix and the element is modiﬁed to −1.
Now given the ﬁnal matrix, you are asked to ﬁnd out what the hidden element should be before the very
last hiding operation.
Input
The ﬁrst line contains a single integer n (2 ≤ n ≤ 1000).
Next n lines represent the matrix after the operations. Each element in the matrix satisﬁes
−1 ≤ ai,j ≤ 1000000, and exactly one element is −1.
Output
Output a single integer, the hidden element.
Example
3
1 2 1
0 -1 0
0 1 0
standard input
standard output
1
Page 2 of 15
The 2019 ICPC Asia Yinchuan Regional Contest
Ningxia Institute of Science and Technology, Sunday October 20, 2019
Problem C. Image Processing
Input ﬁle:
Output ﬁle:
standard input
standard output
Brabo has n images and an image processing APP. The i-th image, for any 1 ≤ i ≤ n, has a contrast
value vi. To make the images better, the APP receives a batch of images together (which contains at least
k images) and the contrast between these images should be as close as possible.
Brabo has already known the contrast values vi of all these images, and now he has to determine a
partition splitting images into groups so that each group has at least k images, and each image should
belong to a certain group. Moreover, the maximal diﬀerence of contrast values for images in the same
group should be as small as possible. Note that Brabo cannot rearrange the order of these images. That
is, each group must contain several images with continuous indexes.
Let’s denote ci as the smallest maximal diﬀerence of contrast values for splitting the ﬁrst i images into
groups. Your task is to compute these values: c1, c2, · · · , cn. Note that when it is impossible to partition
the ﬁrst i images, ci is regarded as 0.
Input
The ﬁrst line contains two integers n (1 ≤ n ≤ 1000000) and k (1 ≤ k ≤ n) — the number of images, and
each group of images should contain no less than k images.
The next line contains n integers x1, x2, · · · , xn (0 ≤ xi ≤ 2 × 109) — the encrypted contrast vi of these
images. The actual vi is xi ⊕ ci−1, where ⊕ denotes bitwise exclusive-or. Note that c0 = 0. It is guaranteed
that 1 ≤ vi ≤ 109 after decryption.
Output
Output n lines, where the i-th (1 ≤ i ≤ n) line contains a single integer, the smallest contrast diﬀerences
ci.
Example
standard input
standard output
5 2
50 110 190 120 34
0
60
80
90
80
Note
In the sample test, v = [50, 110, 130, 40, 120].
Page 3 of 15
The 2019 ICPC Asia Yinchuan Regional Contest
Ningxia Institute of Science and Technology, Sunday October 20, 2019
Problem D. Easy Problem
Input ﬁle:
Output ﬁle:
standard input
standard output
A sequence (a1, a2, · · · , an) is (n, m, d)-good if 1 ≤ ai ≤ m (1 ≤ i ≤ n) and gcd(a1, a2, · · · , an) = d.
Given four integers n, m, d and k, you are asked to calculate the sum of f (q, k) for each (n, m, d)-good
sequence q, where f ((a1, a2, ...an), k) = (a1a2 · · · an)k for the sequence q = (a1, a2, ...an).
Since the answer could be very large, you only need to output the answer modulo 59964251.
Input
The ﬁrst line is an integer T (1 ≤ T ≤ 20), which is the number of test cases.
For each test case, the ﬁrst line contains four integers n (1 ≤ n ≤ 10100000), m (1 ≤ m ≤ 100000),
d (1 ≤ d ≤ 100000), k (1 ≤ k ≤ 109), which are described in the problem description.
Output
For each test case, output a line containing a single integer.
Example
1
3 3 3 1
standard input
standard output
27
Page 4 of 15
The 2019 ICPC Asia Yinchuan Regional Contest
Ningxia Institute of Science and Technology, Sunday October 20, 2019
Problem E. XOR Tree
standard input
standard output
Input ﬁle:
Output ﬁle:
You are given a tree with n nodes labelled from 1 to n, the root of which is the node 1, and the node i
has a given value ai for each i = 1, 2, . . . , n.
We deﬁne d(x, y) as the number of edges in the shortest path from the node x to the node y, and deﬁne
a multiset p(x, k) as {ay | y is in the subtree of x and d(x, y) ≤ k}. Note that here ax ∈ p(x, k).
We deﬁne the score of any arbitrary set as the sum of squares of XORs of any two numbers. For example,
the score of the set {1, 1, 2, 3} should be
(1 ⊕ 1)2 + (1 ⊕ 2)2 + (1 ⊕ 3)2 + (1 ⊕ 2)2 + (1 ⊕ 3)2 + (2 ⊕ 3)2 = 27
where ⊕ denotes the bitwise exclusive-or.
Now you are given the parameter k. For each node x you need to compute the score of p(x, k).
Input
The ﬁrst line of input contains two integers n, k (1 ≤ k ≤ n ≤ 100000), the number of nodes of the tree
and the parameter described above.
The second line of input contains n integers, the i-th number ai (1 ≤ ai ≤ 109) is the value of the i-th
node.
The third line of input contains n − 1 integers, the i-th number fi+1 (1 ≤ fi+1 ≤ i) is the parent of the
(i + 1)-th node.
Output
Output n lines, the i-th line contains a single integer, the score of p(i, k). Note that the answer can be
extremely large, please output it modulo 264 instead.
Example
6 1
4 3 2 4 3 1
1 1 2 2 5
standard input
standard output
86
98
0
0
4
0
Page 5 of 15
The 2019 ICPC Asia Yinchuan Regional Contest
Ningxia Institute of Science and Technology, Sunday October 20, 2019
Problem F. Function!
standard input
standard output
Input ﬁle:
Output ﬁle:
Deﬁne the function
fa (x) = ax (a > 0 ∧ a (cid:54)= 1)
for all x ∈ (−∞, +∞).
You are asked to calculate the value of
(cid:32)
a
n
(cid:88)
a=2
n
(cid:88)
b=a
(cid:33)
(cid:98)f −1
a
(b)(cid:99)(cid:100)f −1
b
(a)(cid:101)
a
(x) is the inverse function of fa (x), (cid:98)x(cid:99) is the largest integer that is less than or equal to x,
where f −1
and (cid:100)x(cid:101) is the smallest integer that is greater than or equal to x.
Since the value could be very large, please output the value modulo 998244353.
Input
An integer n (2 ≤ n ≤ 1012) described above.
Output
An integer denotes the value you have calculated modulo 998244353.
Examples
2
10
standard input
standard output
2
236
Page 6 of 15
The 2019 ICPC Asia Yinchuan Regional Contest
Ningxia Institute of Science and Technology, Sunday October 20, 2019
Problem G. Pot!!
Input ﬁle:
Output ﬁle:
standard input
standard output
Little Q is very sleepy, and he really needs some impenetrable hard problems coﬀee to make him awake.
At this time, Little L brings a pot to Little Q, and he states the pot as follows.
For a prime number p, if pm|n and pm+1 (cid:54) |n, we say pot
The pot is very special that it can make everyone awake immediately.
p(n) = m.
Now Little L provides n (1 ≤ n ≤ 105) integers a1, a2, · · · , an to Little Q, each of which is 1 initially.
After that, Little L shows 2 types of queries:
• MULTIPLY l r x : For every i ∈ [l, r] (1 ≤ l ≤ r ≤ n), multiply ai by x (2 ≤ x ≤ 10).
• MAX l r : Calculate the value of
(cid:26)
max
l≤i≤r
max
p|ai
(cid:27)
(cid:8)pot
p(ai)(A)
(1 ≤ l ≤ r ≤ n),
where p is prime.
Now you need to perform q (1 ≤ q ≤ 105) queries of these two types of queries described above.
If you perform a “MULTIPLY” query, you don’t need to output anything.
If you perform a “MAX” query, you need to output a line like “ANSWER y”, where y the value you’ve
calculated.
Input
The ﬁrst line contains two integers n (1 ≤ n ≤ 105) and q (1 ≤ q ≤ 105), the number of integers and the
number of queries.
Each of the next q lines contains one type of query described above.
Output
For each “MAX” query, output one line in the format of “ANSWER y”, where y the value you have calculated.
Example
standard input
standard output
ANSWER 1
ANSWER 2
5 6
MULTIPLY 3 5 2
MULTIPLY 2 5 3
MAX 1 5
MULTIPLY 1 4 2
MULTIPLY 2 5 5
MAX 3 5
Note
If m and n are non-zero integers, or more generally, non-zero elements of an integral domain, it is said
that m divides n if there exists an integer k, or an element k of the integral domain, such that m × k = n,
and this is written as m | n.
Page 7 of 15
The 2019 ICPC Asia Yinchuan Regional Contest
Ningxia Institute of Science and Technology, Sunday October 20, 2019
Problem H. Delivery Route
Input ﬁle:
Output ﬁle:
standard input
standard output
Pony is the boss of a courier company. The company needs to deliver packages to n oﬃces numbered from
1 to n. Especially, the s-th oﬃce is the transfer station of the courier company.
There are x ordinary two-way roads and y one-way roads between these oﬃces. The delivery vans will
consume ci power if they pass through the i-th road. In general, the power consumption on one road must
be non-negative. However, thanks to the experimental charging rail, the consumption may be negative on
some one-way roads.
Besides, Pony got the following public information. The relevant department promised that if there is a
one-way street from ai to bi, it is impossible to return from bi to ai.
To avoid the delivery vans anchoring on the road, Xiaodao wants to ﬁnd these lowest power consumptions
from the transfer station to these oﬃces.
Input
The ﬁrst line contains four integers n (1 ≤ n ≤ 25000), x, y (1 ≤ x, y ≤ 50000), and s (1 ≤ s ≤ n). This
is followed by x + y lines, each line of which contains three integer ai, bi (1 ≤ ai, bi ≤ n, ai (cid:54)= bi) and
ci (−10000 ≤ ci ≤ 10000) describing the roads. The ﬁrst x given roads are ordinary two-way roads, and
the last y given roads are one-way roads.
Output
The output should contain n lines, the i-th line represents the minimum energy consumption from s-th
to the i-th oﬃce if possible, or output “NO PATH” if it is impossible to reach the i-th oﬃce.
Example
6 3 3 4
1 2 5
3 4 5
5 6 10
3 5 -100
4 6 -100
1 3 -10
standard input
standard output
NO PATH
NO PATH
5
0
-95
-100
Page 8 of 15
The 2019 ICPC Asia Yinchuan Regional Contest
Ningxia Institute of Science and Technology, Sunday October 20, 2019
Problem I. Base62
Input ﬁle:
Output ﬁle:
standard input
standard output
As we already know, base64 is a common binary-to-text encoding scheme. Here we deﬁne a special series
of positional systems that represent numbers using a base (a.k.a. radix) of 2 to 62. The symbols ‘0’ –
‘9’ represent zero to nine, and ‘A’ – ‘Z’ represent ten to thirty-ﬁve, and ‘a’ – ‘z’ represent thirty-six to
sixty-one. Now you need to convert some integer z in base x into base y.
Input
The input contains three integers x, y (2 ≤ x, y ≤ 62) and z (0 ≤ z < x120), where the integer z is given
in base x.
Output
Output the integer z in base y.
Example
16 2 FB
standard input
standard output
11111011
Page 9 of 15
The 2019 ICPC Asia Yinchuan Regional Contest
Ningxia Institute of Science and Technology, Sunday October 20, 2019
Problem J. Toad’s Travel
Input ﬁle:
Output ﬁle:
standard input
standard output
A toad is travelling in Byteland, which consists of some cities and some roads, each of which connects
a pair of cities. More speciﬁcally, the map of Byteland is an undirected connected edge-weighted graph
in which every edge lies on at most one simple cycle. The toad is in the city numbered by 1 at ﬁrst and
wants to go through all the roads at least once.
TIME IS MONEY!
The toad must minimize the total length of the path in his travelling.
Input
The ﬁrst line contains two integers n, m (2 ≤ n ≤ 105, n − 1 ≤ m ≤ 2n − 2), indicates the number of cities
and roads in Byteland.
(cid:54)= vi, 0 ≤ wi ≤ 105),
Each of the next m lines contains three integers ui, vi, wi (1 ≤ ui, vi ≤ n, ui
representing a road with a length of wi connects ui and vi. It’s guaranteed that each pair of cities will be
connected with at most one road.
Output
Output a single integer, indicating the minimum possible sum.
standard input
standard output
8
Example
6 7
1 2 1
1 3 1
2 3 1
3 4 1
3 5 1
4 5 1
2 6 1
Note
In the sample test, one of the best paths is
and the total length of the path is 8.
1 → 2 → 6 → 2 → 3 → 4 → 5 → 3 → 1
Page 10 of 15
The 2019 ICPC Asia Yinchuan Regional Contest
Ningxia Institute of Science and Technology, Sunday October 20, 2019
Problem K. Largest Common Submatrix
Input ﬁle:
Output ﬁle:
standard input
standard output
You are given two n×m matrices, and the elements of each matrix are ranged from 1 to n×m and pairwise
distinct. You need to ﬁnd the common submatrix with the largest size between these two matrices.
Example:
Matrix A:
Matrix B:
Largest common submatrix:
Input
1 2 3
4 5 6
8 7 9
5 6 1
7 9 3
2 4 8
5 6
7 9
The ﬁrst line of input contains two integers n (1 ≤ n ≤ 1000) and m (1 ≤ m ≤ 1000), denoting the
number of rows and columns of each matrix.
Each of the next n lines contain m integers per line, denoting the ﬁrst matrix A = (ai,j)n×m. And again,
each of the next n lines contains m integers per line, denoting the second matrix B = (bi,j)n×m.
It is guaranteed that 1 ≤ ai,j, bi,j ≤ n × m, and ai1,j1 (cid:54)= ai2,j2 ∧ bi1,j1 (cid:54)= bi2,j2
(i1, j1) and (i2, j2), where i1 (cid:54)= i2 ∨ j1 (cid:54)= j2.
always holds for each pair of
Output
Output an integer representing the size of the largest common submatrix.
standard input
standard output
Example
3 4
5 6 7 8
1 2 3 4
9 10 11 12
5 6 8 7
1 2 4 3
12 11 10 9
Note
Largest common submatrix in the sample test:
4
5 6
1 2
Page 11 of 15
The 2019 ICPC Asia Yinchuan Regional Contest
Ningxia Institute of Science and Technology, Sunday October 20, 2019
Problem L. Xian Xiang
Input ﬁle:
Output ﬁle:
standard input
standard output
In recent days, Raven is addicted to a game called Xian Xiang.
At the beginning of this game, there are some objects in an n × m rectangle. Every object has k types of
attributes. The player could delete any two objects by linking these two objects with a folding line, each
part of which is either horizontal or vertical. However, the line can only change direction at most once,
and there cannot be any object on its path (the rule is similar to that of Lian Lian Kan). Whenever the
objects are deleted, the cells of the object will be left empty, and a score will be given according to the
number of matching attributes of the two deleted objects. If there is 0 common attribute between two
objects, the score will be s0; if there is 1 common attribute, the score will be s1, ...; and if there are p
common attributes, the score will be sp.
There is a scoreboard and Raven is eager to go to the top of the scoreboard. So he must try his best to
get the highest score in the game.
Input
The ﬁrst line is an integer T (1 ≤ T ≤ 20), which indicates the number of test cases.
Each case starts with three positive integers n, m, k (1 ≤ n, m ≤ 7, 1 ≤ k ≤ 5), representing the length,
width, and the number of the attributes of the object respectively.
Next, there are n × m strings with a length of k, showing the corresponding objects. Initially, if the cell
is blank, the string is assigned with k “-”; if there is an object in the cell, the string is assigned with k
small-case letters. Each small-case letter represents a kind of attribute. If the letters at the same position
of the string are the same for the linked two objects, it indicates that the two objects have the same
attribute of that position.
Then there are k + 1 positive integers s0, s1, · · · , sk (1 ≤ si ≤ 10000) in the last line for every group of
data.
It is guaranteed that the number of objects in each group of data is an even number and no more than
18.
Output
For each case, output an integer in a line, showing the highest possible score for the game.
Example
standard input
standard output
3
2 2 3
aaa aaa
bbb bbb
1 10 100 1000
2 3 3
aaa --- bbb
bbb --- aaa
1 10 100 1000
1 4 3
aaa bba abb aaa
1 10 100 1000
2000
2
1010
Page 12 of 15
The 2019 ICPC Asia Yinchuan Regional Contest
Ningxia Institute of Science and Technology, Sunday October 20, 2019
Note
In the ﬁrst sample, delete two objects in the ﬁrst row and the second row and you will score 2000 points.
In the second sample, as the same objects cannot be linked, you can only score 2 points.
In the third sample, delete two objects in the middle, and then delete two objects at the far left and far
right.
Page 13 of 15
The 2019 ICPC Asia Yinchuan Regional Contest
Ningxia Institute of Science and Technology, Sunday October 20, 2019
Problem M. Crazy Cake
Input ﬁle:
Output ﬁle:
standard input
standard output
Mr. Li buys a circular strawberry cake on his birthday, and the pastry chef puts n identical strawberries
around the cake evenly. Now Mr. Li wants to divide the cake following the rules below:
• Each cutting track must be a segment connecting two strawberries.
• Any two cutting tracks cannot intersect strictly inside the cake, but they may share a common
strawberry.
Note that cutting tracks are allowed to connect two adjacent strawberries, and Mr. Li can also do nothing.
You are asked to help Mr. Li calculate the number of diﬀerent ways in cutting the cake. Two ways are
regarded as the same if they coincide after rotating the cake. Since the answer could be very large, you
only need to tell him the answer modulo 1000000007.
Input
The ﬁrst line contains an integer T (1 ≤ T ≤ 105), the number of test cases.
Each of the test cases contains an integer n (2 ≤ n ≤ 106), the number of strawberries.
Output
For each test case, output an integer denotes the number of diﬀerent ways of cutting the cake modulo
1000000007.
Example
2
2
3
Note
standard input
standard output
2
4
The following ﬁgure shows the 4 ways of cutting the cake with 3 strawberries.
Page 14 of 15
The 2019 ICPC Asia Yinchuan Regional Contest
Ningxia Institute of Science and Technology, Sunday October 20, 2019
Problem N. Fibonacci Sequence
Input ﬁle:
Output ﬁle:
standard input
standard output
The Fibonacci sequence is a sequence of natural numbers, and is deﬁned as follows:
• F1 = 1;
• F2 = 1; and
• Fn = Fn−1 + Fn−2 for n > 2.
Write a program to output the ﬁrst 5 numbers in the Fibonacci sequence.
Input
There is no input for this problem.
Output
Output 5 integers indicating the ﬁrst 5 numbers in the Fibonacci sequence. Any two adjacent numbers
in the output are separated by exactly one space and there is no extra space or symbol at the end of the
line.
Example
(no input)
standard input
standard output
1 1 2 3 5
Page 15 of 15
