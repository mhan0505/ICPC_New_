In memory of
Professor Kyung-Yong Chwa
who has always been the “correct answer”.
Problem Set
Please check that you have 12 problems that are spanned across 24 pages in total (including this
page).
A. Ant Colonies
B. Double Rainbow
C. Find the House
D. Friendship Graphs
E. Grid Triangle
F. John’s Gift
(2 pages)
(2 pages)
(2 pages)
(2 pages)
(1 page)
(2 pages)
G. Logistical Warehouse 2
(2 pages)
H. Postman
I. Security System
J. Squid Game
(2 pages)
(2 pages)
(2 pages)
K. Stock Price Prediction
(2 pages)
L. Trio
(2 pages)
ICPC 2021 Asia Regional – Seoul
Problem A
Ant Colonies
Time Limit: 2 Seconds
A group of scientists analyzed an ant nest where several ant colonies live. They found that the ant nest is a tree
structure in which each node represents the physical place where an ant colony lives, and each edge represents
a tunnel connecting two ant colonies. The most interesting thing is that each colony has exactly one color and
it sometimes changes its color. The color change mechanism depends on the closest pair of colonies with a
certain color 𝑐 among the colonies lying on the path between two given colonies 𝐴 and 𝐵. The distance between
two colonies is the number of tunnels of the path connecting them, that is, the number of edges of the path
connecting two corresponding nodes in the tree structure.
For example, Figure A.1 (a) shows a tree structure with five ant colonies numbered 1 to 5 of colors 1, 2, 2, 2,
1, labelled in orange above the colonies, in order from colony 1 to colony 5, respectively. For color 2 and two
colonies 2 and 5, the closest pair of colonies with color 2 on the path between colony 2 and colony 5 is the pair
(colony 2, colony 3). But for colony 2 and colony 4, the closest pair with color 2 is the pair (colony 3, colony
4).
Suppose now that the current color 2 of colony 3 changes to color 3 as shown in Figure A.1 (b). Then there is
no closest pair of colonies with color 2 on the path between colony 2 and colony 5 because only one colony has
color 2. The closest pair with color 2 for colony 2 and colony 4 becomes (colony 2, colony 4).
Given colors of ant colonies, a tree structure of the ant nest, and an ordered list of update commands for the
color change and query commands for the closest pair, write a program to find the closest pair of colonies with
color 𝑐 between the two colonies 𝐴 and 𝐵 for each query (𝐴, 𝐵, 𝑐).
Figure A.1 An ant nest with five colonies. The numbers in orange represent colony colors.
Input
Your program is to read from standard input. The input starts with a line containing two integers, 𝑛 and 𝑞 (2 ≤
𝑛 ≤ 100,000, 2 ≤ 𝑞 ≤ 100,000), where 𝑛 is the number of ant colonies and 𝑞 is the number of update and
query commands. Ant colonies are numbered from 1 to 𝑛 , and colors are identified with integers from
{1,2, … , 𝑛}. The next line consists of 𝑛 positive integers representing colors for ant colonies, in order from
colony 1 to colony 𝑛. In the following 𝑛 − 1 lines, the 𝑖-th line contains a pair of integers 𝑎𝑖, 𝑏𝑖 (1 ≤ 𝑎𝑖, 𝑏𝑖 ≤
𝑛, 𝑎𝑖 ≠ 𝑏𝑖) specifying the numbers of two ant colonies connected by a tunnel, which corresponds to an edge in
the tree structure. In the following 𝑞 lines, the 𝑖-th line has a form of (𝑆, 𝐴, 𝑐) or (𝑆, 𝐴, 𝐵, 𝑐), where 𝑆 is a single
ICPC 2021 Asia Regional – Seoul Problem A: Ant Colonies
uppercase character either ‘U’ or ‘Q’, representing the update and the query, respectively. In the case that 𝑆 =
U, it has the form of (𝑆, 𝐴, 𝑐) which is an update command to change (update) the current color of colony 𝐴 to
color 𝑐 (1 ≤ 𝐴, 𝑐 ≤ 𝑛). In the case of 𝑆 = Q, it has the form of (𝑆, 𝐴, 𝐵, 𝑐) which is a query command to output
the distance of the closest pair of colonies with color 𝑐 on the path between colony 𝐴 and colony 𝐵 (1 ≤
𝐴, 𝐵, 𝑐 ≤ 𝑛). These commands must be executed in the order given in the input.
Output
Your program is to write to standard output. For every query (𝑆, 𝐴, 𝐵, 𝑐) with 𝑆 = Q, print exactly one line
containing the distance of the closest pair of colonies with color 𝑐 on the path between colonies 𝐴 and 𝐵 under
the current status of the ant nest. If there is no pair with color 𝑐 between them, print -1.
The following shows sample input and output for two test cases. The first sample corresponds to Figure A.1.
Sample Input 1
Output for the Sample Input 1
2
1
-1
3
5 5
1 2 2 2 1
1 2
3 1
3 4
3 5
Q 2 5 2
Q 2 4 2
U 3 3
Q 2 5 2
Q 2 4 2
Sample Input 2
Output for the Sample Input 2
4 6
2 1 1 1
1 2
1 3
1 4
Q 2 3 1
Q 2 4 1
Q 3 4 1
U 1 1
Q 2 3 1
Q 2 4 1
2
2
2
1
1
ICPC 2021 Asia Regional – Seoul Problem A: Ant Colonies
Problem B
Double Rainbow
Time Limit: 1 Second
Let 𝑃 be a set of 𝑛 points on the 𝑥-axis and each of the points is colored with one of the colors 1,2, . . . , 𝑘. For
each color 𝑖 of the 𝑘 colors, there is at least one point in 𝑃 which is colored with 𝑖. For a set 𝑃′ of consecutive
points from 𝑃, if both 𝑃′ and 𝑃 ∖ 𝑃′ contain at least one point of each color, then we say that 𝑃′ makes a double
rainbow. See the below figure as an example. The set 𝑃 consists of ten points and each of the points is colored
by one of the colors 1, 2, 3, and 4. The set 𝑃′ of the five consecutive points contained in the rectangle makes a
double rainbow.
Given a set 𝑃 of points and the number 𝑘 of colors as input, write a program that computes and prints out the
minimum size of 𝑃′ that makes a double rainbow.
Input
Your program is to read from standard input. The input starts with a line containing two integers 𝑛 and 𝑘 (1 ≤
𝑘 ≤ 𝑛 ≤ 10,000), where 𝑛 is the number of the points in 𝑃 and 𝑘 is the number of the colors. Each of the
following 𝑛 lines consists of an integer from 1 to 𝑘, inclusively, and the 𝑖-th line corresponds to the color of the
𝑖-th point of 𝑃 from the left.
Output
Your program is to write to standard output. Print exactly one line. The line should contain the minimum size
of 𝑃′ that makes a double rainbow. If there is no such 𝑃′, print 0.
The following shows sample input and output for two test cases.
Sample Input 1
Output for the Sample Input 1
5
10 4
1
2
3
1
1
4
2
4
3
3
ICPC 2021 Asia Regional – Seoul Problem B: Double Rainbow
Sample Input 2
Output for the Sample Input 2
6 3
1
1
2
2
3
3
0
ICPC 2021 Asia Regional – Seoul Problem B: Double Rainbow
Problem C
Find the House
Time Limit: 1 Second
Younghee is currently on a one-dimensional road and looking for her friend Jisun’s house. To know the exact
position of Jisun’s house, Younghee sends a message to Jisun with her current position (assume that all the
positions are represented as integers). A couple of minutes later, Younghee gets a reply as a list of 𝑛 triples
from Jisun with an additional explanation as follows:
 For each triple (𝑖, 𝑗, 𝑘) in the list, 𝑖 is an integer which denotes the current position, 𝑗 denotes the
direction to move from 𝑖, represented as 𝐿 (left) or 𝑅 (right), and 𝑘 is a positive integer which
denotes the distance to move from 𝑖.
 For any two triples (𝑖, 𝑗, 𝑘) and (𝑖′, 𝑗′, 𝑘′) in the list, 𝑖 and 𝑖′are distinct.

If you are currently on the position 𝑖, there always exists a triple (𝑖, 𝑗, 𝑘) in the list (unless all the
triples in the list are referred before). In this case, refer to the triple (𝑖, 𝑗, 𝑘) and move to 𝑖 − 𝑘 (if 𝑗 =
𝐿) or 𝑖 + 𝑘 (if 𝑗 = 𝑅).
 Each of the triples in the list is referred exactly once.
 The position after referring to all the triples in the list is a position of Jisun’s house.
For example, suppose Younghee is currently at the position 0 with a list of four triples – (3, 𝑅, 4), (0, 𝐿, 2),
(7, 𝐿, 5), and (−2, 𝑅, 5). Then Younghee first refers to the triple (0, 𝐿, 2) and move to the position 0 − 2 =
−2. After that, Younghee refers to the triples (−2, 𝑅, 5), (3, 𝑅, 4), and (7, 𝐿, 5) in order and moves to the
position 2, which is the position of Jisun’s house. Given 𝑛, Younghee’s current position, and a list of 𝑛 triples,
write a program to find Jisun’s house’s position.
Input
Your program is to read from standard input. The input starts with a line containing an integer 𝑛 (1 ≤ 𝑛 ≤
10,000), where 𝑛 is the number of triples in the list. In the following 𝑛 lines, 𝑛 triples are given where each
triple is represented as three values 𝑖 , 𝑗 , and 𝑘 , consisting of two integers 𝑖 and 𝑗 and one character 𝑘
(−1,000,000 ≤ 𝑖 ≤ 1,000,000, 𝑗 ∈ {𝐿, 𝑅}, and 1 ≤ 𝑘 ≤ 2,000,000). After 𝑛 lines of triples, there is a line
containing Younghee’s current position as an integer between −1,000,000 and 1,000,000.
Output
Your program is to write to standard output. Print exactly one line. The line should contain the position of
Jisun’s house.
The following shows sample input and output for two test cases.
Sample Input 1
4
3 R 4
0 L 2
7 L 5
-2 R 5
0
Output for the Sample Input 1
2
ICPC 2021 Asia Regional – Seoul Problem C: Find the House
Sample Input 2
5
3 L 3
-1 R 11
5 L 6
1 R 4
10 L 7
1
Output for the Sample Input 2
0
ICPC 2021 Asia Regional – Seoul Problem C: Find the House
Problem D
Friendship Graphs
Time Limit: 1 Second
Given a collection of people who interact, we can define a graph whose vertices are people, with an edge
between two people if and only if they are friends with one another. Such graphs are called social networks
and are well defined on any set of people, for example, the students in a college or the residents of a small
town. An entire science analyzing social networks has sprung up in recent years, because many interesting
aspects of people and their behavior are best understood as properties of this friendship graph.
Given a friendship graph where the vertices are the students in the Problem Solving class, your job is to write
a program that decomposes the students in the class into two groups, 𝐴 and 𝐵, so that the following three
conditions are satisfied simultaneously:
 Each student in the class belongs to exactly one group, 𝐴 or 𝐵.
 Any two students in each group are friends with each other.
 The difference between the sizes of groups 𝐴 and 𝐵, denoted as ||𝐴| − |𝐵||, is as small as possible.
For example, suppose we are given a friendship graph shown in the figure below. Decomposing the students
into 𝐴 = {𝑢1, 𝑢2, 𝑢3, 𝑢6} and 𝐵 = {𝑢4, 𝑢5, 𝑢7} is not possible because 𝑢2 and 𝑢6 are not friends. On the other
hand, in the decomposition into 𝐴 = {𝑢1, 𝑢2} and 𝐵 = {𝑢3, 𝑢4, 𝑢5, 𝑢6, 𝑢7}, any two students in each group are
friends with each other; however, the size difference (|2 − 5| = 3) between the two groups is larger than the
difference (|3 − 4| = 1) in the decomposition into 𝐴 = {𝑢1, 𝑢2, 𝑢3} and 𝐵 = {𝑢4, 𝑢5, 𝑢6, 𝑢7}. The last one is
an optimal decomposition we want.
Input
Your program is to read from standard input. The first line contains two integers 𝑛 and 𝑚, respectively
indicating the numbers of vertices and edges of a friendship graph, in which we assume 2 ≤ 𝑛 ≤ 1,000 and
0 ≤ 𝑚 ≤ (
). The vertices are indexed from 1 to 𝑛. In the following 𝑚 lines, each line contains two integers
𝑢 and 𝑣 which represent an edge (𝑢, 𝑣) of the graph.
𝑛
2
Output
Your program is to write to standard output. Print exactly one line that contains an integer. The integer should
be the minimum of the size differences between two groups if the students can be decomposed into two
groups satisfying the above three conditions; otherwise, the integer should be -1.
ICPC 2021 Asia Regional – Seoul Problem D: Friendship Graphs
The following shows sample input and output for three test cases.
Sample Input 1
7 13
1 2
2 3
3 1
3 4
3 5
3 6
3 7
4 5
5 7
7 6
6 4
4 7
5 6
Sample Input 2
5 5
1 2
2 3
3 4
4 5
5 1
Sample Input 3
4 4
4 3
3 2
2 1
1 4
Output for the Sample Input 1
1
Output for the Sample Input 2
-1
Output for the Sample Input 3
0
ICPC 2021 Asia Regional – Seoul Problem D: Friendship Graphs
Problem E
Grid Triangle
Time Limit: 0.5 Seconds
A grid triangle in the 3-dimensional grid system is a triangle of three integral points including the origin
(0,0,0) that satisfy the following property:
There exist three different positive integers X, Y, Z such that for every pair of the three points
of the triangle, you can rotate and translate the cuboid of size X × Y × Z in parallel with the
grid system so that the pair are diagonally opposite (and so the farthest way) vertices of the
cuboid.
For instance, the triangle of the three points (0,0,0), (1,2,3), (−2,3,1) is a grid triangle with the cuboid of size
1 × 2 × 3. More specifically, the two points (1,2,3), (−2,3,1) are the diagonally opposite vertices of the
cuboid {(𝑥, 𝑦, 𝑧)| − 2 ≤ 𝑥 ≤ 1, 2 ≤ 𝑦 ≤ 3, 1 ≤ 𝑧 ≤ 3} of size 3 × 1 × 2; the two points (0,0,0), (1,2,3) are
the diagonally opposite vertices of the cuboid {(𝑥, 𝑦, 𝑧)|0 ≤ 𝑥 ≤ 1, 0 ≤ 𝑦 ≤ 2, 0 ≤ 𝑧 ≤ 3} of size 1 × 2 × 3;
and the two points (0,0,0), (−2,3,1) are the diagonally opposite vertices of the cuboid {(𝑥, 𝑦, 𝑧)| − 2 ≤ 𝑥 ≤
0, 0 ≤ 𝑦 ≤ 3, 0 ≤ 𝑧 ≤ 1} of size 2 × 3 × 1. Further, all three cuboids are parallel with the grid system.
Write a program to output the number of grid triangles within a bounded 3-dimenional grid system. The grid
system is bounded by three given positive integers, 𝐴, 𝐵, 𝐶, in such a way that all points of grid triangles
should be within {(𝑥, 𝑦, 𝑧)| − 𝐴 ≤ 𝑥 ≤ 𝐴, −𝐵 ≤ 𝑦 ≤ 𝐵, −𝐶 ≤ 𝑧 ≤ 𝐶}.
Input
Your program is to read from standard input. The input is exactly one line containing three integers, 𝐴, 𝐵, 𝐶
(1 ≤ 𝐴, 𝐵, 𝐶 ≤ 10,000,000).
Output
Your program is to write to standard output. Print exactly one line. The line should contain the number of grid
triangles in the 3-dimensional grid system bounded by 𝐴, 𝐵, 𝐶.
The following shows sample input and output for three test cases.
Sample Input 1
3 3 3
Sample Input 2
3 3 2
Sample Input 3
3 2 2
Output for the Sample Input 1
48
Output for the Sample Input 2
16
Output for the Sample Input 3
0
ICPC 2021 Asia Regional – Seoul Problem E: Grid Triangle
Problem F
John’s Gift
Time Limit: 1.2 Seconds
Every morning, John, a storekeeper, receives 𝑛 goods of distinct values and 𝑛 price tags all of which have
different prices. As John wants to sell as many goods as possible, he sets up a match between the goods and
the price tags to minimize the maximum difference (max-difference in short) between the two pair, where
different goods should match different price tags. For example, if John has two goods of values 10, 30 and
two price tags of prices 10, 20, then the max-difference can be minimized to be 10 by matching (10, 10) and
(30, 20). This smallest max-difference is called the matching score.
Today, Jane, a friend of John, has a birthday party and John decides to pick a birthday gift from his goods.
When selecting a good, he does not want to lose too much profit, and therefore wants to select a good whose
removal results in the smallest matching score for the remaining 𝑛 − 1 goods against the original 𝑛 price tags.
By the way, when matching 𝑛 − 1 goods, John leaves one price tag unpaired to make a proper match.
For instance, John has two goods 𝐺1 and 𝐺2 whose values are 10 and 30, respectively, and two price tags 10
and 20. If he picks 𝐺1 for a gift, then a possible price for 𝐺2 is either 10 or 20. Then the matching score is 10
when 𝐺2 is priced at 20. On the other hand, if he picks 𝐺2 for a gift, then the matching score is zero when 𝐺1
is priced at 10. Therefore, in order to obtain the smallest matching score, John would select 𝐺2 as a gift. In
other words, among 𝑛 goods, John can pick any single good as gift, and this defines a new matching score
between the remaining 𝑛 − 1 goods against the original 𝑛 price tags. Among 𝑛 possible gift choices, John
wants to find a good whose removal produces the smallest matching score.
Given 𝑛 good values and 𝑛 price tags, write a program that prints a value of a gift good that John should pick
in order to produce the smallest matching score between the remaining 𝑛 − 1 goods and the 𝑛 price tags. If
there are two or more candidate goods to select, print the smallest value of the candidate goods.
Input
Your program is to read from standard input. The input starts with a line containing an integer 𝑛 (2 ≤ 𝑛 ≤
106), where 𝑛 is the number of goods and the number of price tags. The following line contains 𝑛 positive
and distinct integers that represent the values of 𝑛 goods. The third line contains 𝑛 positive and distinct
integers that represent 𝑛 price tags. The good values and the tag prices are no more than 109.
Output
Your program is to write to standard output. Print exactly one line. The line should contain the value of the
good that John picks for Jane’s birthday gift such that its removal produces the smallest matching score in the
remaining 𝑛 − 1 goods. If there are multiple candidate goods, print the smallest value among the candidate
goods.
ICPC 2021 Asia Regional – Seoul Problem F: John’s Gift
The following shows sample input and output for three test cases.
Sample Input 1
2
10 30
10 20
Sample Input 2
3
20 30 40
30 20 10
Sample Input 3
4
24 68 51 10
20 40 50 30
Output for the Sample Input 1
30
Output for the Sample Input 2
40
Output for the Sample Input 3
68
ICPC 2021 Asia Regional – Seoul Problem F: John’s Gift
Problem G
Logistical Warehouse 2
Time Limit: 1 Second
KOPANG is one of largest online vendors in Korea and introduced so called “early-morning delivery” for the
first time. To cope with the growing demand, KOPANG plans to build new logistical warehouses. The
locations of logistical warehouses must be within a certain distance from customers to keep the delivery time
guaranteed by KOPANG to the customers.
The logistics network is modelled as a connected tree 𝑇. Each node of 𝑇 represents a region such as a city or a
province in Korea, and each edge of 𝑇 represents a transportation road connecting two regions. KOPANG
wants to select one or more nodes of 𝑇 satisfying the distance restriction for the logistical warehouses. Before
the selection, KOPANG first fixed a distance parameter 𝐾 through sufficient research. KOPANG now wants
to select the minimum number of nodes satisfying the distance restriction that the distance from every node of
𝑇 to its closest selected node (warehouse) is at most 𝐾. The distance of two nodes 𝑢 and 𝑣 is the number of
edges of the (unique) path in 𝑇 that connects 𝑢 and 𝑣. Note that the distance is defined as zero if 𝑢 = 𝑣.
For example, Figure G.1 below shows a tree 𝑇 with nine nodes and eight edges. For 𝐾 = 1 , if three
warehouses are located at nodes 2, 5, and 8, marked with red circles as in Figure G.1 (a), then the distance of
every node of 𝑇 to the closest warehouse is at most one. Two warehouses are not enough to satisfy the
distance restriction, so three warehouses are the minimum. For 𝐾 = 2, three warehouses are still required;
warehouses at nodes 2, 5, and 8 for 𝐾 = 1 are the ones for 𝐾 = 2. Of course, the locations of the minimum
number of warehouses are not unique; three warehouses at nodes 4, 7, and 1 as in Figure G.1 (b) also satisfy
the distance restriction for 𝐾 = 2.
Given a connected tree 𝑇 and a positive integer 𝐾, write a program to select the minimum number of nodes
(warehouses) of 𝑇 satisfying the distance restriction, that is, the distance of every node of 𝑇 to its closest
warehouse is at most 𝐾.
Figure G.1 The nodes marked with red circles are the ones selected for warehouses.
ICPC 2021 Asia Regional – Seoul Problem G: Logistical Warehouse 2
Input
Your program is to read from standard input. The input starts with a line containing two integers 𝑛 and 𝐾 (1 ≤
𝐾 ≤ 𝑛 ≤ 105), where 𝑛 is the number of nodes in a connected tree and the maximum distance from each
node in the tree to its closest selected node is at most 𝐾. In the following 𝑛 − 1 lines, the edge information is
given; the 𝑖-th line contains two positive integers representing two indices of the end nodes of the 𝑖-th edge.
The nodes are indexed from 1 to 𝑛.
Output
Your program is to write to standard output. Print exactly one line that contains the minimum number of the
selected nodes for logistical warehouses satisfying the distance restriction for the given tree and the distance
parameter 𝐾.
The following shows sample input and output for three test cases. The first two samples correspond to Figure
G.1 (a) and (b), respectively.
Output for the Sample Input 1
3
Output for the Sample Input 2
3
Output for the Sample Input 3
1
Sample Input 1
9 1
2 1
7 3
3 4
4 5
6 5
7 8
3 2
8 9
Sample Input 2
9 2
2 1
7 3
3 4
4 5
6 5
7 8
3 2
8 9
Sample Input 3
9 8
2 1
7 3
3 4
4 5
6 5
7 8
3 2
8 9
ICPC 2021 Asia Regional – Seoul Problem G: Logistical Warehouse 2
Problem H
Postman
Time Limit: 1.5 Seconds
There is a straight road on which two types trams run. One is an east-to-west tram which moves from east to
west, and the other is a west-to-east tram. For each type, several trams run regularly, so anyone can ride the
tram in any direction at any time. To use the tram, you have to pay a ticket for each direction you take. In other
words, to use a tram that moves from east to west, you must pay a W-ticket (west bound ticket), and conversely,
to use a tram that moves from west to east, you must pay an E-ticket (east bound ticket). You can get on and off
the tram at any time and place you want, and once you get on the tram, you can ride it as long as you want.
Bob, a post office worker, goes to the post office every day to deliver the mails assigned to him. He uses the
tram to deliver them. Each location where mail will be delivered is represented by an 𝑥 -coordinate for
convenience, and the post office locates at 𝑥 = 0.
To deliver 𝑛 pieces of mail, the post office gives Bob 𝑛 tram tickets. Bob uses one ticket to deliver one piece of
mail. However, among the 𝑛 tickets provided by the post office, the number of W-tickets is 𝑤 and that of E-
tickets is 𝑒(𝑒 = 𝑛 − 𝑤). By using the tickets he received at the post office, Bob wants not only to figure out the
order in which the 𝑛 pieces of mail should be delivered, but also to minimize the distance he travels using the
tram.
Depending on the order in which the pieces of mail are delivered, it is divided into two types. The first type,
denoted by 𝑡 = 1, is the case that the order of mail delivery is not important. The second type, denoted by 𝑡 =
2, is the case one specific designated piece of mail must be delivered at last and all the others can be delivered
in any order.
For example, suppose that 𝑛 = 5, 𝑤 = 4 (the number of W-tickets), 𝑡 = 2, and the 𝑥-coordinates of the places
where the mails should be delivered are (−20, −15, 20, 30, 10), and that the 𝑥-coordinate of the specific
designated mail which must be finally delivered is 𝑥 = 10. The optimal delivery route is shown in Figure H.1
and the total distance moved using trams is 90. As shown in Figure H.1, four W-tickets and one E-ticket are
used and the designated mail is delivered at last.
Figure H.1
Consider another example where all information is the same as above except for 𝑡 = 1. The optimal delivery
route for this case is shown in Figure H.2 and the total distance is 80. In this case, you can see that four W-
tickets and one E-ticket are used as well.
ICPC 2021 Asia Regional – Seoul Problem H: Postman
Given information about the mail that Bob should deliver, write a program that finds the minimum distance he
travels using trams.
Figure H.2
Input
Your program is to read from standard input. The input starts with a line containing three integers, 𝑛, 𝑤 and 𝑡
(1 ≤ 𝑛 ≤ 3 × 105, 0 ≤ 𝑤 ≤ 𝑛, 1 ≤ 𝑡 ≤ 2), where 𝑛 is the number of pieces of mail, 𝑤 is the number of W-
tickets, and 𝑡 indicates the delivery order type as explained above. Note that the number of E-tickets is 𝑛 − 𝑤.
In the following line, 𝑛 integers are given. The 𝑖-th integer 𝑥𝑖 (1 ≤ 𝑖 ≤ 𝑛, −109 ≤ 𝑥𝑖 ≤ 109, 𝑥𝑖 ≠ 0) is the
𝑥-coordinate of the location where the 𝑖-th mail should be delivered. When 𝑡 = 2, 𝑥𝑛 denotes the 𝑥-coordinate
of the specific designated mail that must be delivered at last.
You can assume no two 𝑥𝑖’s are the same.
Output
Your program is to write to standard output. Print exactly one line. The line should contain the minimum
distance Bob travels to deliver all the pieces of mail. If it is impossible for Bob to deliver them using the tickets
print -1.
The following shows sample input and output for three test cases.
Sample Input 1
5 4 2
-20 -15 20 30 10
Sample Input 2
5 4 1
-20 -15 20 30 10
Output for the Sample Input 1
90
Output for the Sample Input 2
80
Sample Input 3
7 1 2
10 13 -30 24 50 -5 -21
Output for the Sample Input 3
-1
ICPC 2021 Asia Regional – Seoul Problem H: Postman
Problem I
Security System
Time Limit: 0.8 Seconds
The management committee plans to introduce a new security system to monitor the museum at night time.
The floor plane of the museum has a shape of a rectilinear polygon 𝑃 whose edges are either horizontal or
vertical. In addition, 𝑃 has the 𝑥-monotone boundary, that is, the intersection of 𝑃 and any vertical line is
either empty or a single line segment.
The new security system is based on infrared laser beam sensors. Moving along a straight track placed inside
of 𝑃, an infrared laser beam sensor unit emits the laser beam in a direction perpendicular to the track. When it
detects any motion, an emergency alarm is issued immediately.
Tracks are represented as horizontal or vertical line segments. Tracks are unlimited in length. A point 𝑞 in 𝑃 is
monitored by a sensor located at a point 𝑝 on a track if 𝑞 = 𝑝 or the following conditions are satisfied.
(i) The line segment connecting 𝑝 and 𝑞 does not meet the outside of 𝑃.
(ii) The track and the line segment connecting 𝑝 and 𝑞 are orthogonal to each other.
A polygon 𝑃 is said to be completely monitored by a set 𝑇 of tracks if each point inside 𝑃 is monitored by a
sensor on a track of 𝑇. The committee wants to know the minimum number of infrared laser beam sensor units
required to completely monitor the museum. There are two things to note. The first is that the boundary of 𝑃
do not intersect a track excluding its endpoints, and the second is that the tracks must not intersect each other,
even at their endpoints. For example, at least 3 sensor units are required to monitor the 𝑥-monotone rectilinear
polygon as shown in the figure below. In this figure, blue lines represent tracks.
Given an 𝑥-monotone rectilinear polygon, write a program to compute the minimum number of sensor units
required to completely monitor the polygon.
Input
Your program is to read from standard input. The input starts with a line containing an integer, 𝑛 (4 ≤ 𝑛 ≤
100,000), where 𝑛 is the number of vertices of an 𝑥-monotone rectilinear simple polygon. The following 𝑛
lines give the coordinates of the vertices in counterclockwise direction. Each vertex is represented by two
numbers separated by a single space, which are the 𝑥 -coordinate and the 𝑦 -coordinate of the vertex,
respectively. Each coordinate is given as an integer between −100,000,000 and 100,000,000, inclusively.
ICPC 2021 Asia Regional – Seoul Problem I: Security System
Output
Your program is to write to standard output. Print exactly one line. The line should contain an integer
representing the minimum number of sensor units required to completely monitor the given polygon.
The following shows sample input and output for two test cases.
Output for the Sample Input 1
3
Output for the Sample Input 2
2
Sample Input 1
20
5 1
14 1
14 7
16 7
16 9
18 9
18 11
13 11
13 13
11 13
11 4
9 4
9 6
7 6
7 10
3 10
3 12
1 12
1 8
5 8
Sample Input 2
12
12 5
4 5
4 3
1 3
1 1
6 1
6 3
9 3
9 1
15 1
15 3
12 3
ICPC 2021 Asia Regional – Seoul Problem I: Security System
Problem J
Squid Game
Time Limit: 1 Second
You are one of the 456 players participating in a series of children’s
games with deadly penalties. Passing through a number of maze-like
hallways and stairways, you have opened the gate of the next game.
There are three buckets with infinite capacity, each of which contains an
integral number of liters of water. The buckets are numbered from 1 to 3.
The amounts of water initially contained in buckets 1, 2, and 3 are given
as 𝑋, 𝑌, and 𝑍, respectively.
At any time, you can double the amount of one bucket by pouring into it from another one. Specifically, you
can pour from a bucket of 𝑦 liters into one of 𝑥 (≤ 𝑦) liters until the latter contains 2𝑥 liters and the former
does 𝑦 − 𝑥 liters. Note that 𝑥 and 𝑦 are always integers and 𝑥 ≤ 𝑦. See the Figure J.1.
Figure J.1 A process of pouring
In order to survive, you have to empty one of the buckets in a limited number of pouring. Fortunately, it is
always possible to empty one of the buckets. Given the initial amounts 𝑋, 𝑌, and 𝑍 of water in three buckets,
write a program to output a sequence of pouring until one of the buckets is empty for the first time.
Input
Your program is to read from standard input. The input starts with a line containing three integers 𝑋, 𝑌, and 𝑍
(1 ≤ 𝑋 ≤ 𝑌 ≤ 𝑍 ≤ 109), representing the initial amounts of water in buckets 1, 2, and 3, respectively.
Output
Your program is to write to standard output. The first line should contain the number 𝑚 of pouring until one
of the buckets is empty for the first time. The number 𝑚 should be no more than 1,000. Each of the following
𝑚 lines contains two integers 𝐴 and 𝐵 (1 ≤ 𝐴 ≠ 𝐵 ≤ 3), which means you pour from bucket 𝐴 into bucket 𝐵
in a process of pouring. You should guarantee that one of buckets is empty for the first time after the 𝑚
pouring. If there are several ways to empty one of the buckets, then print one of them.
ICPC 2021 Asia Regional – Seoul Problem J: Squid Game
The following shows sample input and output for two test cases.
Sample Input 1
1 2 3
Sample Input 2
1 4 6
Output for the Sample Input 1
2
3 2
3 1
Output for the Sample Input 2
3
2 1
3 1
1 3
ICPC 2021 Asia Regional – Seoul Problem J: Squid Game
Problem K
Stock Price Prediction
Time Limit: 1 Second
Mr. Kim is a stock market analyst. Recently, he found something interesting while looking at the stock charts
of several companies. Most of the stocks that rose for four consecutive days fell the next day. Also, the stock
price that fell on the fifth day was often located between the price of the second and third days of the stock
price during the four days of the uptrend. For example, Company A's stock price was 500 won, 560 won, 600
won, and 680 won for four consecutive days, and the fifth day's stock price of Company A was 580 won. Also,
Company B's stock price was 1,000 won, 1,200 won, 1,400 won, and 1,700 won for four consecutive days,
and the fifth day's stock price of Company B was 1,350 won.
Mr. Kim thinks that if he can find a part in the previous stock price sequence that matches the price movement
pattern over the last few days, he will be able to predict the stock price for the next day quite accurately. He
also thinks that the relative ranks in a stock price sequence are more important than the actual prices because
if the relative ranks of two stock price sequences are the same, their patterns in charts look similar. In the
above example, the stock price sequence of Company A for five consecutive days, 500 won, 560 won, 600
won, 680 won, 580 won, can be represented as (1, 2, 4, 5, 3) because 500 is the smallest among the five
numbers, 550 is the second smallest, 600 is the fourth, and so on. Moreover, the stock price of Company B for
five consecutive days, 1,000 won, 1,200 won, 1,400 won, 1,700 won, 1,350 won, can also be represented as
(1, 2, 4, 5, 3) due to the same reason. Their relative ranks are the same and their charts of five consecutive
days look very similar as shown in Figure K.1.
Figure K.1 Charts of Company A and B for five consecutive days
Mr. Kim decided to consider two sequences as a match if all the relative ranks of same positions of two
sequences are the same. Mr. Kim formally defined R-match of two sequences of same length (number of
integers) as follows: Two sequences of integers 𝑥 = (𝑥1, … , 𝑥𝑚) and 𝑦 = (𝑦1, … , 𝑦𝑚) of the same length are
an R-match if and only if for each 𝑖 (1 ≤ 𝑖 ≤ 𝑚), 𝑥𝑖's rank in 𝑥 and 𝑦𝑖's rank in 𝑦 are the same. Next, he
defined the R-pattern matching problem as follows: Given two sequences of integers 𝑥 of length 𝑚 and 𝑦 of
length 𝑛 (𝑚 ≤ 𝑛), find every position 𝑖 of 𝑦 such that 𝑥 and (𝑦𝑖, … , 𝑦𝑖+𝑚−1) are an R-match. For example,
when 𝑥 = (33,40,22,40,41,28) and 𝑦 = (10,20,16,27,32,12,32,33,20,25,15,25,31,17) , 𝑥 and (𝑦4, … , 𝑦9)
are an R-match. Also, 𝑥 and (𝑦9, … , 𝑦14) are an R-match.
ICPC 2021 Asia Regional – Seoul Problem K: Stock Price Prediction
Given two sequences of integers 𝑥 of length 𝑚 and 𝑦 of length 𝑛 (𝑚 ≤ 𝑛), write a program to solve the R-
pattern matching problem for 𝑥 and 𝑦.
Input
Your program is to read from standard input. The input starts with a line containing two integers, 𝑚 and 𝑛
(1 ≤ 𝑚 ≤ 10,000, 1 ≤ 𝑛 ≤ 1,000,000, 𝑚 ≤ 𝑛), where 𝑚 is the length of 𝑥, and 𝑛 is the length of 𝑦. In the
second line, the 𝑚 integers in 𝑥 are given in turn. In the third line, the 𝑛 integers in 𝑦 are given in turn. Each
integer in 𝑥 and 𝑦 ranges from 1 to 109.
Output
Your program is to write to standard output. Print exactly one line. The line should contain every position 𝑖 of
𝑦 such that 𝑥 and (𝑦𝑖, … , 𝑦𝑖+𝑚−1) are an R-match. Each position must appear in increasing order. If there is no
such position, print 0.
The following shows sample input and output for three test cases.
Sample Input 1
5 12
500 560 600 680 580
30 25 40 60 70 90 65 30 35 50 55 40
Output for the Sample Input 1
3 8
Sample Input 2
5 15
1000 1200 1400 1700 1350
1 2 3 4 5 6 7 8 7 6 5 4 3 2 1
Output for the Sample Input 2
0
Sample Input 3
6 14
33 40 22 40 41 28
10 20 16 27 32 12 32 33 20 25 15 25 31 17
Output for the Sample Input 3
4 9
ICPC 2021 Asia Regional – Seoul Problem K: Stock Price Prediction
Problem L
Trio
Time Limit: 2 Seconds
Let 𝐴 be any set of 𝑛 natural numbers whose decimal representations consist of exactly four digits without 0
in any decimal place.
A trio is a set of three numbers {𝑎, 𝑏, 𝑐} chosen from 𝐴 such that the following conditions are fulfilled
simultaneously:
 The ones decimals of three numbers 𝑎, 𝑏, 𝑐 are either all equal or all distinct.
 The tens decimals of three numbers 𝑎, 𝑏, 𝑐 are either all equal or all distinct.
 The hundreds decimals of three numbers 𝑎, 𝑏, 𝑐 are either all equal or all distinct.
 The thousands decimals of three numbers 𝑎, 𝑏, 𝑐 are either all equal or all distinct.
For examples, {1425, 1113, 1354} is a trio if the three numbers are members of 𝐴 because the ones decimals
of the three numbers are all distinct, their tens decimals are all distinct, their hundreds decimals are all distinct,
and their thousands decimals are all equal. The set {1425, 1113, 5436}, however, is not a trio, even if 𝐴
contains those three numbers.
Given a set 𝐴 as input, write a program that computes and prints out the number of different trios.
Input
Your program is to read from standard input. The input starts with a line consisting of a single integer 𝑛 (1 ≤
𝑛 ≤ 2,000) that represents the number of members in 𝐴. Each of the following 𝑛 lines consists of a positive
integer in decimal form that consists of exactly four digits without 0 in any decimal place. These 𝑛 numbers
are supposed to be all distinct and the members of the input set 𝐴.
Output
Your program is to write to standard output. Print exactly one line. The line should consists of a single integer
that represents the number of different trios for the input set 𝐴.
The following shows sample input and output for two test cases.
Output for the Sample Input 1
1
Sample Input 1
6
1234
1235
1244
1233
7133
8133
ICPC 2021 Asia Regional – Seoul Problem L: Trio
Output for the Sample Input 2
84
Sample Input 2
9
1234
5678
9123
4567
8912
3456
7891
2345
6789
ICPC 2021 Asia Regional – Seoul Problem L: Trio
