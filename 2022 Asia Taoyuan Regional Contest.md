2022 ICPC Asia Taoyuan Site
Problem A
Simplified Genome Translation
Time limit: 3 seconds
Memory limit: 1024 megabytes
Problem Description
The translation is a critical step for transferring the genome information (mRNA) into a biology
unit (protein). Specifically, it parses three RNA nucleotides into one amino acid according to
the codon table (Table 1).
amino acid
F
L
I
M
V
S
P
T
A
Y
H
Q
N
K
D
E
C
W
R
G
STOP
RNA nucleotides
UUU UUC
UUA UUG CUU CUC CUA CUG
AUU AUC AUA
AUG
GUU GUC GUA GUG
UCU UCC UCA UCG AGU AGC
CCU CCC CCA CCG
ACU ACC ACA ACG
GCU GCC GCA GCG
UAU UAC
CAU CAC
CAA CAG
AAU AAC
AAA AAG
GAU GAC
GAA GAG
UGU UGC
UGG
CGU CGC CGA CGG AGA AGG
GGU GGC GGA GGG
UAA UAG UGA
Table 1: The codon table.
For example, given an RNA sequence, 𝑅 = CUCAGCGUUACCUAGUUUCAUUGUGCU, its three code
parsing is CUC AGC GUU ACC UAG UUU CAU UGU GCU, and its translated amino acid is 𝑃 =
LSVT. Notice UAG is a stop codon that stops the translation process. There are three stop
codons, UAA, UAG, and UGA, in Table 1.
1
Input Format
2022 ICPC Asia Taoyuan Site
The first line contains an integer 𝑇 , which represents the number of test cases. Each test case
below has one line, an RNA sequence, 𝑅.
Output Format
Each test case outputs the corresponding translated amino acid, 𝑃 .
Technical Specification
(cid:136) 1 ≤ 𝑇 ≤ 50.
(cid:136) 𝑅 is the sequence of the alphabet Σ = {A, C, G, U}.
(cid:136) |𝑅| = 3 \* 𝑛, where 1 ≤ 𝑛 ≤ 333.
(cid:136) 𝑃 is the translated amino acids from the 𝑅 terminated by STOP codons if existing (i.e.,
the first test case) or complete translation if no STOP codon. STOP codon will not be
at the beginning of 𝑃 .
(cid:136) All string characters are uppercase letters.
Sample Input 1
Sample Output 1
5
UUUUAACACUUUAUCACUUAACACCAC
CAAAAUAUGAAAAAU
AUGUACUUUGCGUUUCACUAA
UUGCACUACUAC
UACGUGGGUAUC
F
QNMKN
MYFAFH
LHYY
YVGI
2
2022 ICPC Asia Taoyuan Site
Problem B
Multi-Ladders
Time limit: 3 seconds
Memory limit: 1024 megabytes
Problem Description
In order to attract customers in a store, the owner decided to order a special neon sign to
be placed in front of the store. This special neon sign is composed by several ladder-type
components. Each ladder-type component can be represented by a ladder graph 𝐿𝑛 that is a
planar, undirected graph with 2𝑛 vertices and 3𝑛 − 2 edges. Each vertex represents a light bulb
of the neon sign, and each edge represents a wire connecting two light bulbs. The ladder graph
can be obtained as the Cartesian product of two path graphs, one of which has only one edge:
𝐿𝑛 = 𝑃𝑛 × 𝑃2, where 𝑃𝑛 is a path of 𝑛 vertices. Figure 1 shows 𝐿6. The main frame for holding
Figure 1: 𝐿6.
𝑘 ladder-type components is 𝑘-regular polygon. Each edge of 𝑘-regular polygon is combined
with the top edge of 𝐿𝑛. Figure 2 shows the case with 𝑘 = 3 and 𝑛 = 4, and Figure 3 shows
the case with 𝑘 = 4 and 𝑛 = 3. For ease of description, the neon sign is represented by a graph
𝐺 = (𝑉, 𝐸) comprised by the bulbs (vertices) and wires (edges). To make the neon lights more
Figure 2: An example of 𝑘 = 3 and 𝑛 = 4.
3
2022 ICPC Asia Taoyuan Site
dazzling, the designer, Ray, came up with a way to specify the color of the bulbs (vertices) in 𝐺.
Ray would like to assign colors to blubs such that the following condition hold. A coloring of 𝐺
is said to be proper if we assign colors to the vertices of 𝐺 so that if 𝑢 and 𝑣 are adjacent, then
the colors assigned to 𝑢 and 𝑣 are different. The bulbs in 𝐺 = (𝑉, 𝐸) are distinguished, that
Figure 3: An example of 𝑘 = 4 and 𝑛 = 3.
is, the bulbs are named by labels 𝑣1, 𝑣2, . . . 𝑣𝑚. Consequently, two color assignments of bulbs in
𝐺 will be considered different if a proper coloring of the bulbs of 𝐺 that uses at most 𝜆 colors
is a function 𝑓 , with domain 𝑉 and codomain {1, 2, 3, . . . , 𝜆}, where 𝑓 (𝑢) ̸= 𝑓 (𝑣), for adjacent
vertices 𝑢, 𝑣 ∈ 𝑉 . Proper colorings are then different in the same way that these functions are
different. The maximum number of different ways to color 𝐺 using 𝜆 colors is called the critical
number of 𝐺.
Given (1) 𝑛 (for 𝐿𝑛), (2) 𝑘 (for 𝑘-regular polygon), and (3) the number of available colors 𝜆,
your task is to compute the critical number of 𝐺. Note that if the result is larger than or equal
to 109 + 7, you should output the value modulo 109 + 7, that is, the remainder obtained using
the actual value divided by 109 + 7.
Input Format
The first line of the input file contains an integer 𝐿 (𝐿 ≤ 20) that indicates the number of
test cases as follows. For each test case, the first line contains three integers (separated by
whitespaces) representing 𝑛, 𝑘, and 𝜆.
Output Format
The output contains one line for each test case. Each line contains one non-negative integer
representing the critical number of 𝐺. Note that if the result is larger than or equal to 109 + 7,
you should output the value modulo 109 + 7, that is, the remainder obtained using the actual
value divided by 109 + 7.
4
2022 ICPC Asia Taoyuan Site
Technical Specification
(cid:136) 1 ≤ 𝑛 ≤ 1000000000.
(cid:136) 3 ≤ 𝑘 ≤ 1000000000 for each test case.
(cid:136) 0 ≤ 𝜆 ≤ 1000000000.
Sample Input 1
Sample Output 1
1
2 3 3
162
5
2022 ICPC Asia Taoyuan Site
Almost blank page
6
2022 ICPC Asia Taoyuan Site
Problem C
Distance Calculator
Time limit: 3 seconds
Memory limit: 1024 megabytes
Problem Description
Wonder kingdom has 𝑛! cities. Each city is encoded with 𝑛 number 𝑑1𝑑2 . . . 𝑑𝑛 which is a
permutation of 1 2 . . . 𝑛. The castle of Wonder kingdom is located in the city encoded as
1 2 . . . 𝑛. Let 𝑎1𝑎2 . . . 𝑎𝑛 and 𝑏1𝑏2 . . . 𝑏𝑛 be the codes of cities 𝐴 and 𝐵, respectively. A road
with distance one is built between cities 𝐴 and 𝐵 in the kingdom if and only if there exists an
𝑖, 1 ≤ 𝑖 < 𝑛, such that the following two conditions are satisfied.
1. 𝑎𝑖 = 𝑏𝑖+1 and 𝑏𝑖 = 𝑎𝑖+1;
2. 𝑎𝑗 = 𝑏𝑗 for 𝑗 ∈ {1, 2, . . . , 𝑛} ∖ {𝑖, 𝑖 + 1}.
One day the king invites all mayors for a meeting in the castle. Please help mayors calculate
their travel distance to the castle. Notice that the city of the castle is encoded with 1 2 3 . . . 𝑛.
See the following example. There are 6 cities in the kingdom. Each city is encoded with a
permutation of 1 2 3.
Input Format
The first line contains an integer 𝑚 which represents the number of test cases. Each test case
below contains two lines. For each test case, the first line is an integer 𝑛, 3 ≤ 𝑛 ≤ 100 which
indicates that there are 𝑛! cities in the kingdom and the second line consists of different 𝑛
7
2022 ICPC Asia Taoyuan Site
numbers in {1, 2, . . . , 𝑛} with a space between two numbers which indicates the encoding of the
given city.
Output Format
For each test case, output one line containing an integer which indicates the distance between
the given city and the castle.
Technical Specification
(cid:136) 1 ≤ 𝑚 ≤ 50.
(cid:136) 1 ≤ 𝑛 ≤ 100.
Sample Input 1
Sample Output 1
5
3
3 1 2
4
4 3 2 1
5
4 1 2 3 5
7
2 6 1 5 4 3 7
10
3 2 1 5 7 6 4 10 8 9
2
6
3
8
9
8
2022 ICPC Asia Taoyuan Site
Problem D
Tangle: A DAG for storing transactions
Time limit: 3 seconds
Memory limit: 1024 megabytes
Problem Description
In general, a tangle-based cryptocurrency works in the following way. There is a directed
acyclic graph (DAG) that we call the Tangle. The network of DAG is composed of nodes, that
is, nodes are entities that issue and validate transactions. The transactions issued by nodes
constitute the site set of the Tangle graph, which is the ledger for storing transactions. The
edge set of the Tangle is obtained in the following way: when a new transaction 𝑋 arrives, it
must approve two previous transactions. These approvals are represented by directed edges, as
shown in Figure 4(a). If there is not a directed edge between transaction 𝐴 and transaction
𝐺, but there is a directed path of length at least two from 𝐴 to 𝐺, we say that 𝐴 indirectly
approves 𝐺. In Figure 4(a), 𝐴 direct approves 𝐵 and 𝐷 and indirectly approves 𝐹 , 𝐺, 𝐻, and 𝐼.
Let us define “Tips” as unapproved transactions in the Tangle graph. In the 𝑇 𝑎𝑛𝑔𝑙𝑒 snapshot
of Figure 4(a), the Tips are 𝐴 and 𝐶. When the new transaction 𝑋 arrives and approves 𝐴
and 𝐶 in the Tangle snapshot of Figure 4(b), 𝑋 becomes the only Tip.
We define the weight of a transaction, and related concepts. The weight of a transaction is
proportional to the amount of work that the issuing node invested into it. It is only important
that every transaction has a positive integer, its weight, attached to it. In general, the idea
is that a transaction with a larger weight is more “important” than a transaction with a
smaller weight. Assume that the transactions 𝑋 has an own weight equal to 𝑊𝑋, where
1 ≤ 𝑊𝑋 ≤ 𝑊𝑚𝑎𝑥. The cumulative weight 𝐶𝑊𝑋 of 𝑋 is the sum of its weight and weights of all
transactions which directly or indirectly approves it. The calculation of cumulative weight is
illustrated in Figure 4. The boxes represent transactions, the small number in the South-East
corner of each box denotes own weight, and the bold number denotes the cumulative weight.
For example, transaction 𝐹 is directly or indirectly approved by transactions 𝐴, 𝐵, 𝐶, and
𝐸. The cumulative weight of 𝐹 is 𝐶𝑊𝐹 = 3 + 1 + 3 + 1 + 1 = 9, which is the sum of the
own weight of 𝐹 and the weights of 𝐴, 𝐵, 𝐶, and 𝐸, respectively. After the new transaction
𝑋 (𝑊𝑋 = 3) approved, the cumulative weight of all other transactions increases by 3. The
cumulative weight of a transaction is a measure of the computational effort behind it. So, once
it reaches a threshold value 𝑇 𝐻, the transaction is marked as confirmed as the probability of
malicious modification is low. In other words, as a transaction receives additional approvals, it
is accepted by the system with a higher level of confidence. Approved transactions which have
cumulative weight less than the upper limit are called unconfirmed transactions. As shown in
9
2022 ICPC Asia Taoyuan Site
Figure 4: A 𝑇 𝑎𝑛𝑔𝑙𝑒 graph with weight assignments before and after a newly issued transaction
𝑋. The boxes represent transactions, the small number in the South-East(SE) corner of each
box denotes own weight, and the bold number denotes the cumulative weight.
Figure 4, transactions 𝐹 , 𝐺, 𝐻, and 𝐼 are confirmed, if we assume 𝑇 𝐻 = 12. In the beginning
of the 𝑇 𝑎𝑛𝑔𝑙𝑒, there was an address with a balance that contained all of the tokens. The
Genesis transaction sent these tokens to several other “founder” addresses. All of the tokens
were created in the Genesis transaction. Therefore, the “Genesis” transaction is approved either
directly or indirectly by all other transactions (in Figure 5). Initially when a node creates a
transaction, it selects two Tips (unapproved transactions) based on a Tip-selection algorithm.
Each new transaction should approve two previous transactions, which are represented by
directed edges. Other nodes in the network will verify the transaction and add it as a new Tip
in the DAG. When a transaction is added as a Tip in the DAG, it is unapproved. When any
further transactions select that Tip, it becomes approved. The cumulative weight associated
with a transaction will be updated whenever a transaction approves it directly/indirectly.
For convenience, the initial Tangle is shown in Figure 6(a). A new created transaction 𝑋
will select two Tips 𝑌 and 𝑍 (unapproved transactions) based on a Tip-selection algorithm.
In Figure 6 (b) shows the notations of weights and cumulative weights for 𝑋, 𝑌 , and 𝑍,
respectively.
10
2022 ICPC Asia Taoyuan Site
Figure 5: A Tangle graph with weight assignments to each transaction
Figure 6: A Tangle graph with weight assignments to each transaction
Input Format
The first line of the input is a pair of integer 𝑛 𝑇 𝐻, where 𝑛 denotes the number of transactions
and 𝑇 𝐻 denotes the threshold value of cumulative weight. The transactions are input in
increasing order of 𝑋. Each transaction is in one line, which contains a list of integers: 𝑋 𝑌 𝑍
𝑊𝑋, where 2 ≤ 𝑋 ≤ 10000, 0 ≤ 𝑌, 𝑍 ≤ 𝑋 − 1, 𝑌 ̸= 𝑍, and 1 ≤ 𝑊𝑋 ≤ 5.
Output Format
After processing the 𝑛 transactions, for a transaction 𝑇𝑋 in {𝑇2, 𝑇3 . . . , 𝑇𝑛} if 𝐶𝑊𝑋 ≥ 𝑇 𝐻, then
output the list of values: 𝑋 𝐶𝑊𝑋 in increasing order of 𝑋. Each line contains one transaction.
Finally, output the total number of confirmed transactions.
Technical Specification
(cid:136) 1 ≤ 𝑛 ≤ 10000
(cid:136) 2 ≤ 𝑋 ≤ 𝑛 + 1
11
2022 ICPC Asia Taoyuan Site
Figure 7: The Tangle graph for Sample Input 1, where 𝑇 𝐻 = 12 (𝐶𝑊𝑋 ≥ 𝑇 𝐻 for 𝑇2 and 𝑇3).
(cid:136) 0 ≤ 𝑌, 𝑍 ≤ 𝑋 − 1, 𝑌 ̸= 𝑍
Sample Input 1
Sample Output 1
6 12
2 0 1 3
3 0 2 2
4 1 2 1
5 2 3 3
6 3 4 4
7 3 5 5
2 18
3 14
2
12
2022 ICPC Asia Taoyuan Site
Problem E
Printing Stickers
Time limit: 30 seconds
Memory limit: 1024 megabytes
Problem Description
You work in the International Collaborative Printing Company (ICPC) which prints documents,
booklets, and stickers for all kinds of campaigns. Recently, your company acquired a new sticker
printing machine. This printing machine prints pre-configured triangle shades onto a huge
sticker sheet. The sheet can be described as a grid of 𝑀 × 𝑁 cells, where 𝑀 is the number of
rows and 𝑁 is the number of columns. Each cell is divided into two triangles in some specified
way, and the machine fills some of the triangles with inks. See Figure 8 as an example.
Figure 8: A printed sticker sheet before cutting into pieces of individual stickers.
Since each sticker is relatively small, the printer prints multiple stickers on a sheet, and then cuts
them off from the sheet. The cut can be made along the boundary of the triangles. However,
to ensure the high quality of a sticker, it is required that all cuts should not be cut along the
edge of any filled triangle. Notice that after cutting the sticker sheet into lots of smaller pieces,
the pieces without any filled triangles are thrown away. Each remaining sticker has at least one
filled triangle. Moreover, on each sticker, all the filled triangles are connected. That is, for any
two filled triangles there is a sequence of filled triangles on the same sticker such that every
pair of neighboring triangles share at least one common point. Figure 9 demonstrates valid and
invalid ways to cut the sticker sheet.
Figure 9: The leftmost sticker is valid, but the other two stickers are invalid.
After cutting off all the stickers from the sheet, an additional polishing step is applied to the
boundary of each sticker. Notice that it is possible for a sticker to have holes (see Sample Input
13
2022 ICPC Asia Taoyuan Site
2). In this case, the boundary of the holes also needs to be polished. Cutting the sheet is free,
but the polishing step is associated with some costs. Specifically, the boundary of each sticker
can be described by a collection of segments. Each segment refers to a horizontal cut, a vertical
cut, or a diagonal cut. Each horizontal cut is associated with a polishing cost of 𝐻 and each
vertical cut is associated with a polishing cost of 𝑉 . The diagonal cuts have slightly different
polishing costs {𝐷𝑖𝑗}, depending on the location of the cut. In particular, the diagonal cut
at the 𝑖th row and the 𝑗th column has a polishing cost 𝐷𝑖𝑗. The cost of polishing a sticker is
then defined by the sum of all polishing costs associated with the segments. See Figure 10 and
Figure 11.
Figure 10: An illustration of computing the cost for polishing stickers. Suppose 𝐻 = 𝑉 = 10,
and each diagonal cut has cost 𝐷𝑖𝑗 = 1. The first sticker on the left is comprised of 4 horizontal
segments, 4 vertical segments, and 6 diagonal segments, so the total cost is 86. The second
sticker on the right has a cost of 106.
Figure 11: An illustration to Sample Input 2. Notice that the boundary of holes requires
polishing. The polishing costs for each sticker are 723, 196, and 214 respectively.
Please write a program that helps the company compute for each sticker, the minimum cost of
cutting and then polishing. One can prove that there exists an optimal way to cut off all the
stickers from the sticker sheet at once, such that every sticker achieves the minimum polishing
cost simultaneously.
Input Format
The first line contains an integer 𝑇 , which represents the number of test cases. For each test
case, the first line contains four integers 𝑀, 𝑁, 𝐻, and 𝑉 , which represent the number of rows,
the number of columns, the polishing cost per horizontal segment, and the polishing cost per
vertical segment respectively. Then each of the following 𝑀 lines contains a string of length
14
2022 ICPC Asia Taoyuan Site
𝑁 , where each character in the string is either ‘/’ or ‘\’. The 𝑗th character of the 𝑖th string
denotes the direction of the diagonal. Then another 𝑀 lines follow. In each of the 𝑀 lines,
there is a string of length 2𝑁 . For each cell location (𝑖, 𝑗) in the grid, the (2𝑗 + 1)th character of
the 𝑖th string denotes whether or not the left-hand-side triangle of the diagonal is filled or not,
whereas the (2𝑗 + 2)th character of the 𝑖th string denotes whether or not the right-hand-side
triangle of the diagonal is filled. If a triangle is filled with ink then the corresponding character
is ‘#’, otherwise, the corresponding character is ‘.’. Finally, there are 𝑀 lines. In the 𝑖th line
there are 𝑁 integers 𝐷𝑖1, 𝐷𝑖2, . . . , 𝐷𝑖𝑁 , denoting the cost of polishing each diagonal.
Output Format
Each test case outputs two lines.
In the first line, there is an integer 𝑘, denoting the total
number of stickers. In the second line, there are 𝑘 integers 𝑐1, 𝑐2, . . . , 𝑐𝑘, denoting the minimum
cost for polishing all stickers, sorted in the non-decreasing order.
Technical Specification
(cid:136) 1 ≤ 𝑇 ≤ 50.
(cid:136) 𝑀 ≥ 2; 𝑁 ≥ 2; 4 ≤ 𝑀 × 𝑁 ≤ 10,000.
(cid:136) 1 ≤ 𝐻, 𝑉, 𝐷𝑖𝑗 ≤ 1,000 for all 1 ≤ 𝑖 ≤ 𝑀 and 1 ≤ 𝑗 ≤ 𝑁 .
(cid:136) For each test case, at least 1 and at most 1,000 stickers will be produced from the machine.
(cid:136) There is no filled triangle whose edge is the boundary of the entire sticker sheet.
Sample Input 1
1
4 9 10 10
\////\\/\
\\/\//\//
//\\/\\/\
\///\//\/
.....#...##.......
.##.#.....##...##.
...#.##....####...
..#.........#..##.
1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1
15
2022 ICPC Asia Taoyuan Site
Sample Output 1
2
86 106
Sample Input 2
1
8 12 20 19
\//\//\/\\\/
//\/\\\/////
///\/\\\\//\
\//\\\/\/\/\
\\\\\///\///
///\\\\\\\\\
//\/////\\\\
/////\//////
........................
..##################....
..##..............##....
..##..######....##......
..##..##......####..##..
..##........##......##..
..############....####..
........................
11 12 13 15 14 12 17 16 14 13 11 10
12 13 15 14 13 17 18 17 15 14 12 16
16 17 18 17 15 14 13 11 16 17 18 19
19 11 12 13 15 14 16 16 17 18 14 13
13 20 16 15 14 14 13 11 10 12 12 13
16 17 17 14 15 16 19 12 14 11 14 16
18 17 14 14 16 19 18 14 15 13 12 14
15 16 17 15 11 18 19 16 16 14 14 20
Sample Output 2
3
196 214 723
16
2022 ICPC Asia Taoyuan Site
Problem F
AA Country and King Dreamoon
Time limit: 2 seconds
Memory limit: 1024 megabytes
Problem Description
There is a prosperous country, AA, which is consisting of 𝑛 cities(numbering from 1 to 𝑛) and
𝑛 − 1 roads. Because of good road design, you can start from any city and go through several
roads to reach the destination you want to reach.
The king of the AA country, Dreamoon, wanted to inspect the law and order of all the cities
tomorrow, so he made a route plan, which consists of a path with 2 × 𝑛 − 2 edges, starting and
ending at city 1(the capital city of AA country). For the convenience of recording, Dreamoon
writes the numbers of the cities on this path on paper in order.
However, Dreamoon spilled the milk tea on the paper unfortunately, there are consecutive
numbers that are not clear now. Thus, he asks you to help restore these unclear numbers in
order to have a good journey.
If there are multiple solutions, please output the solution in the smallest lexicographical order.
In addition, it is guaranteed to have at least one solution for the given input.
Input Format
The first line contains one integer 𝑇 — the number of test cases. The following is a description
of the input data sets.
Each test case contains two lines. The first line of each test case contains one integer 𝑛 — the
number of cities in AA country. The second line of each test case contains 2 × 𝑛 − 1 integers
between 0 and 𝑛 - the 𝑖-th number representing the 𝑖-th city in this path. If the 𝑖-th number is
0, the number cannot be seen clearly because of the overturned milk tea. The input guarantees
that all 0s are consecutive and there is at least one 0.
Output Format
For each test case, please output a line containing 2 × 𝑛 − 1 numbers between 1 and 𝑛, rep-
resenting the path you restore. Remember, output the solution in the smallest lexicographical
order if there are multiple ones. It is guaranteed to have at least one solution for the given
input.
17
2022 ICPC Asia Taoyuan Site
Technical Specification
(cid:136) 1 ≤ 𝑇 ≤ 30, 000.
(cid:136) 1 ≤ 𝑛 ≤ 300, 000.
(cid:136) The cities are numbered from 1 to 𝑛.
(cid:136) At least one number of city Dreamoon writes on paper is not clear and all unclear numbers
are consecutive.
(cid:136) The sum of 𝑛 across all test cases does not exceed 300, 000.
Sample Input 1
9
5
1 2 3 2 0 2 1 5 1
5
1 2 3 0 0 2 1 5 1
5
1 2 0 0 0 2 1 5 1
5
1 2 0 0 0 0 1 5 1
5
1 0 0 0 0 0 1 5 1
5
1 0 0 0 0 0 0 5 1
5
1 0 0 0 0 0 0 0 1
5
1 0 0 0 0 0 0 0 0
5
0 0 0 0 0 0 0 0 0
Sample Output 1
1 2 3 2 4 2 1 5 1
1 2 3 2 4 2 1 5 1
1 2 3 2 4 2 1 5 1
1 2 1 3 1 4 1 5 1
1 2 1 3 1 4 1 5 1
1 2 1 3 1 4 1 5 1
1 2 1 3 1 4 1 5 1
1 2 1 3 1 4 1 5 1
1 2 1 3 1 4 1 5 1
18
2022 ICPC Asia Taoyuan Site
Problem G
Repetitive Elements
Time limit: 3 seconds
Memory limit: 1024 megabytes
Problem Description
The genome is a sequence with four nucleic acids, A, T, C, and G. Repetitive elements inside
the genome are patterns of nucleic acids that occur in multiple copies throughout the genome
without overlapping. For example, given a toy genome, 𝑆 = TATCGATCGAG, there are a couple
of repeat elements where 𝑅 = ATCG is the longest repetitive element appearing in TATCGATCGAG
and TATCGATCGAG instead of ATCGA, whose two appearing positions overlap. Your task is to
identify the longest repetitive element 𝑅 inside the given genome sequence, 𝑆.
Input Format
The first line contains an integer 𝑇 , which represents the number of test cases. Each test case
is a genome sequence, 𝑆.
Output Format
Each test case outputs 𝑅, a string corresponding to the longest repetitive element for the given
genome, 𝑆.
Technical Specification
(cid:136) 1 ≤ 𝑇 ≤ 50.
(cid:136) 𝑆 is the sequence of the alphabet Σ = {A, T, C, G}.
(cid:136) 15 ≤ |𝑆| ≤ 100.
(cid:136) If there are multiple longest repetitive elements, please output the one appearing first
(i.e., CTT instead of ATG in the fifth test case).
Sample Input 1
Sample Output 1
5
TATCGATCGAGTTGT
TCCGCGAGCGAGTCTCTCCATT
GTTTCATC ATACGAGGCCCCATACGCG CTGG
AGATGGGATCCTTATG
GC CCT TAGGCATGGGATGTCGTTTCTT G
ATCG
GCGA
CATACG
GAT
CTT
19
2022 ICPC Asia Taoyuan Site
Almost blank page
20
2022 ICPC Asia Taoyuan Site
Problem H
Meeting Places
Time limit: 1 second
Memory limit: 1024 megabytes
Problem Description
Welcome to the 2022 ICPC(International Collegiate Programming Contest) Taoyuan Regional
Contest!
It is designed to
ICPC is an algorithmic programming competition for university students.
showcase university students’ creativity, teamwork, and ability to write codes, analyze, and
solve problems under pressure.
This year, there are 𝑁 problem setters(numbering from 1 to 𝑁 ) for Taoyuan regional contest.
In order to make the quality of the whole competition better, the problem setters held several
meetings during the preparation.
And how to choose the meeting place is a very important thing, because it is necessary to
consider the residence of the problem setters.
For convenience, the organizer divided the problem setters into 𝐾 groups. Each group is
composed of consecutively numbered problem setters, and each problem setter will only appear
in one group.
For the same group of problem setters, there will be the same meeting place, and the cost of
this group is defined as the farthest distance from the members of the group to the meeting
place.
Now, you know the location of 𝑁 problem setters (as a point on a two-dimensional Cartesian
coordinate), and 𝐾, can you find the minimum sum of costs for these 𝐾 groups?
The distance here refers to the Euclidean distance, which means that for two points (𝑥1, 𝑦1), (𝑥2, 𝑦2),
the distance between them is √︀(𝑥1 − 𝑥2)2 + (𝑦1 − 𝑦2)2
This question may be a bit difficult for you, in addition, you unexpectedly discover a piece of
information, and you don’t know if it’s useful. That is, the residence of each problem setter will
satisfy the certain formula. In the other words, the 𝑁 points are generated by the following
formula:
𝑋𝑖 = 𝑌𝑖−1 × 233811181 + 1(mod(231 − 1)), ∀𝑖 ≥ 2.
𝑌𝑖 = 𝑋𝑖 × 233811181 + 1(mod(231 − 1)), ∀𝑖 ≥ 1.
21
The above stories are purely fictitious, and any coincidences are purely similar.
2022 ICPC Asia Taoyuan Site
Input Format
The first line contains three integers, 𝑁, 𝐾, 𝑋1, which represent the number of points, the
number of intervals, and the random seed.
Output Format
Output one floating point which represents the minimum value of the sum of the radii of the
smallest enclosing circles in the 𝐾 segments.
Your answer will be considered correct if its absolute or relative error on both coordinates
does not exceed 10−6. Formally let your answer be 𝑎, jury answer be 𝑏. Your answer will be
considered correct if
|𝑎−𝑏|
𝑚𝑎𝑥(1,|𝑏|) ≤ 10−6.
Technical Specification
(cid:136) 1 ≤ 𝑁, 𝐾 ≤ 2000.
(cid:136) 1 ≤ 𝑋1 ≤ 8831
Sample Input 1
100 23 213
Sample Output 1
1319350480.8007326126
22
2022 ICPC Asia Taoyuan Site
Problem I
Cell Nuclei Detection
Time limit: 6 seconds
Memory limit: 1024 megabytes
Problem Description
International Cancer Pathology Company (ICPC) is a company devoted to developing
Artificial Intelligent (AI) models to detect cancer cells from the pathology images of tumors. In
the preprocessing stage, the AI model will detect cell nuclei on a pathology image and use the
so-called “bounding box” to enclose each cell nuclei, as shown in Figure 12. A bounding box is
a rectangle that is represented as a 4-tuple (𝑥1, 𝑦1, 𝑥2, 𝑦2), where (𝑥1, 𝑦1) are the coordinates
of its top-left corner, and (𝑥2, 𝑦2) are the coordinates of its bottom-right corner. A bounding
box drawn by the AI model is called a detected bounding box.
Figure 12: A pathology image with detected bounding boxes.\*
To evaluate the performance of the AI model, the researchers of ICPC will prepare a set of test
data (pathology images), and medical experts will help to annotate the ground truth (indeed
cell nucleus) of the test data by bounding boxes in advance. Those bounding boxes are called
ground-truth bounding boxes. Then the researchers will apply the AI model to detect cell nuclei
on the test data set and see how many ground truth cell nuclei are detected. We say a cell
nuclei with ground-truth bounding box 𝐺 is detected by the AI model if there exists a detected
bounding box 𝐷 overlaps 𝐺 with at least half the area of 𝐺, i.e., |𝐷 ∩ 𝐺|/|𝐺| ≥ 1/2. Notice
that a detected bounding box may overlap with two or more ground-truth bounding boxes,
but only one can be said to be detected by this detected bounding box. Figure 13 shows an
example of ground-truth bounding boxes and detected bounding boxes. Moreover, the width
and height of a bounding box have a limited bound since the size of cell nuclei is limited.
23
2022 ICPC Asia Taoyuan Site
Figure 13: A pathology image with ground-truth bounding boxes (blue boxes) and detected
bounding boxes (green boxes).\*
Given a set of ground-truth bounding boxes and a set of detecting bounding boxes, please write
a program to determine the maximum number of cell nuclei detected.
Input Format
The first line contains an integer 𝑡, which represents the number of test cases. For each test
case, the first line contains a pair of integers 𝑚 and 𝑛, separated by a blank, and represents the
numbers of the ground-truth bounding boxes and the detected bounding boxes, respectively.
The following 𝑚 + 𝑛 lines represent the 4-tuple (𝑥1, 𝑦1, 𝑥2, 𝑦2) of the bounding boxes’ coordi-
nates, in which a blank separates every two consecutive integers. The first 𝑚 lines represent
the ground-truth bounding boxes and the following 𝑛 lines represent the detected bounding
boxes.
Output Format
Each test case outputs one integer 𝑘 in a line, where 𝑘 is the maximum number of cell nucleus
detected by the given detected bounding boxes.
Technical Specification
(cid:136) 1 ≤ 𝑡 ≤ 5.
(cid:136) 1 ≤ 𝑚, 𝑛 ≤ 50000.
\* The images in the Figures are cited from the paper of URL: https://www.kitware.com/cell-nuclei-
detection-on-whole-slide-histopathology-images-using-histomicstk-and-faster-r-cnn-deep-learning-models/.
24
2022 ICPC Asia Taoyuan Site
(cid:136) 0 ≤ 𝑥1, 𝑦1, 𝑥2, 𝑦2 ≤ 2000.
(cid:136) Variables 𝑡, 𝑚, 𝑛, 𝑥1, 𝑦1, 𝑥2, 𝑦2 are integers.
(cid:136) The maximum length of the width and the height of a bounding box is 4.
(cid:136) No two ground-truth bounding boxes have the containment relation, i.e., one contains
the other, and no two detecting bounding boxes.
Sample Input 1
Sample Output 1
3
2 2
1 1 3 3
3 3 5 5
2 2 4 4
4 4 6 6
2 3
1 1 3 3
3 3 5 5
1 3 3 5
2 1 4 5
3 1 5 3
3 3
1 1 2 2
2 2 3 3
3 3 4 4
1 1 3 3
2 2 4 4
3 3 5 5
0
1
3
25
2022 ICPC Asia Taoyuan Site
Almost blank page
26
2022 ICPC Asia Taoyuan Site
Problem J
Traveling in Jade City
Time limit: 3 seconds
Memory limit: 1024 megabytes
Problem Description
Jade City has a circular railroad system, which has 𝑁 stations labeled by 1, 2, . . . , 𝑁 in the
clockwise direction. Due to the city’s rapid development in recent years, an extra line that
connects Station 1 and Station 𝐾 (1 < 𝐾 ≤ 𝑁 ) is now in use, and apart from these two
terminal stations, there are 𝑀 other stations on the line. These 𝑀 stations are labeled by
𝑁 + 1, 𝑁 + 2, . . . , 𝑁 + 𝑀 , from the direction of Station 1 to Station 𝐾. See Figure 14 for an
illustration.
Figure 14: An illustration of Jade City’s railroad system
The rails connecting adjacent stations have different lengths, so that traveling along them
requires different amount of time. For simplicity, we label these rails as follows:
(cid:136) 𝑐𝑖: For 1 ≤ 𝑖 ≤ 𝑁 − 1, the rail between Station 𝑖 and Station 𝑖 + 1;
(cid:136) 𝑐𝑁 : For the rail between Station 𝑁 and Station 1;
(cid:136) 𝑥0: For the rail between Station 1 and Station 𝑁 + 1;
(cid:136) 𝑥𝑗: For 1 ≤ 𝑗 ≤ 𝑀 − 1, the rail between Station 𝑁 + 𝑗 and Station 𝑁 + 𝑗 + 1;
(cid:136) 𝑥𝑀 : For the rail between Station 𝑁 + 𝑀 and Station 𝐾.
Given the traveling time for each of these rails, we want to compute the fastest way to travel
from some station 𝑢 to some station 𝑣 using this railroad system. However, from time to time,
27
N+1N+2N+M231NK2022 ICPC Asia Taoyuan Site
some of the rails may become unavailable due to maintenance, so that the train cannot pass
through them. (Initially, all the rails are available.)
Input Format
The first line contains three integers 𝑁 , 𝐾, and 𝑀 , as specified in the problem description, fol-
lowed by an integer 𝑄, representing the total number of query or update operations. The second
line contains 𝑁 positive integers, which denote the traveling times 𝑡 for the rail 𝑐1, 𝑐2, . . . , 𝑐𝑁 ,
respectively. The third line contains 𝑀 + 1 positive integers, which denote the traveling times
𝑡 for the rail 𝑥0, 𝑥1, . . . , 𝑥𝑀 , respectively. Then, 𝑄 lines follow, where each line specifies an
operation by the following format:
(cid:136) If the line begins with the letter “q” and is followed by two integers 𝑢 and 𝑣 (1 ≤ 𝑢, 𝑣 ≤
𝑁 + 𝑀 ): It requests us to output the fastest time to travel from station 𝑢 to station 𝑣,
if there is a way. Else, output the word “impossible”.
(cid:136) If the line begins with the letter “c”, followed by an integer 𝑖 (1 ≤ 𝑖 ≤ 𝑁 ): It means the
state of edge labeled by 𝑐𝑖 is toggled. Precisely, if 𝑐𝑖 is originally available, then after this
operation, 𝑐𝑖 becomes unavailable. In contrast, if 𝑐𝑖 is originally unavailable, then after
this operation, 𝑐𝑖 becomes available.
(cid:136) If the line begins with the letter “x”, followed by an integer 𝑗 (0 ≤ 𝑗 ≤ 𝑀 ): It means the
state of edge labeled by 𝑥𝑗 is toggled. Precisely, if 𝑥𝑗 is originally available, then after
this operation, 𝑥𝑗 becomes unavailable. In contrast, if 𝑥𝑗 is originally unavailable, then
after this operation, 𝑥𝑗 becomes available.
Output Format
For each query, output on a separate line the corresponding answer.
Technical Specification
(cid:136) 1 ≤ 𝑁, 𝐾, 𝑀, 𝑄 ≤ 106;
(cid:136) The traveling time of any rail is a positive integer at most 200.
28
Sample Input 1
Sample Output 1
2022 ICPC Asia Taoyuan Site
6
8
9
impossible
6
4 3 1 9
2 3 8 4
1 1
q 3 4
x 0
q 3 4
c 3
q 3 4
c 1
q 3 4
x 0
q 3 4
29
2022 ICPC Asia Taoyuan Site
Almost blank page
30
2022 ICPC Asia Taoyuan Site
Problem K
Group Guests
Time limit: 8 seconds
Memory limit: 1024 megabytes
Problem Description
There are 𝑛 guests at a party. Each of the 𝑛 guests has 2 different hobbies. No two guests have
the same set of hobbies. The party host would like to divide the guests into groups of size 2 or
3 so that every two guests in a group have a hobby in common. That is, each group belongs to
one of the following cases:
(cid:136) Type A: a group of two guests who have one hobby in common;
(cid:136) Type B: a group of three guests, all of whom have a hobby in common;
(cid:136) Type C: a group of three guests, all pairs of whom have a hobby in common, excluding
the case of type B.
The party host would like to reduce the number 𝛼 of guests who are not assigned to any group
to the minimum possible. If multiple solutions have the minimum 𝛼, we need to find a solution
that minimizes the number 𝛽 of type-B groups used in the solution while retaining 𝛼 minimized.
Write a program to determine the two numbers.
Figure 15: The above gives two different solutions to the third testcase. The solution on the
right does not use any type-B group, so it is better than the one on the left.
31
Input Format
2022 ICPC Asia Taoyuan Site
Each test case consists of 𝑛 + 1 lines. Two integers 𝑛 and ℎ are given in the first line. Then 𝑛
lines follow. The (𝑖 + 1)-th line consists of two integers 𝑥 and 𝑦 with 1 ≤ 𝑥, 𝑦 ≤ ℎ, indicating
that the 𝑖-th guest has hobbies 𝑥 and 𝑦.
Output Format
Find a best solution, and output the number 𝛼 of the unassigned guests and the number 𝛽
of the used type-B groups in the solution. Note that our goal is to minimize 𝛼 and then to
minimize 𝛽 while retaining 𝛼 minimum possible.
Technical Specification
(cid:136) 2 ≤ 𝑛 ≤ 106.
(cid:136) 3 ≤ ℎ ≤ 2𝑛.
Sample Input 1
Sample Output 1
2 4
1 2
3 4
2 0
Sample Input 2
Sample Output 2
2 3
1 2
3 1
0 0
Sample Input 3
Sample Output 3
5 5
1 2
2 3
2 4
5 2
5 4
0 0
32
2022 ICPC Asia Taoyuan Site
Problem L
Programmable Virus
Time limit: 3 seconds
Memory limit: 1024 megabytes
Problem Description
A great old ancient country is developing viruses for military purposes. Currently, they have
found a way to do computation in human cells. They designed a special enzyme. This enzyme
has 4 binding points. One is for reading RNAs as inputs, one is for generating RNAs as outputs.
One is for both reading and generating RNA back and forth to keep temporary computation
states, and the final one is for reading an RNA back and forth which indicates the program
commands. They need some sample programs (RNAs) for demonstration. They don’t have
enough time to prepare the programs. So they ask for your help.
The enzyme deals with 3 nucleobases (G,U,A,C) as a unit when reading and writing RNAs.
Not all 43 = 64 combinations of nucleobases are in use. They only choose 11 of them. They
interpret them as numeric data, or commands.
The 11 combinations are:
Nucleobases Value Command
-1
0
1
2
3
4
5
6
7
8
9
STOP
NEXT
PREV
INC
DEC
OUT
IN
BEGIN
END
(DEBUG)
GAC
CCC
ACG
UGA
UGC
UAC
GCG
UCC
AGG
UGU
CAC
Once the input binding point of an enzyme is attached to an RNA chain, the computing process
starts. The enzyme moves the input binding point to the first data unit of the input RNA,
moves the program binding point to the first code point of the program RNA, initializes the
output binding point to empty, and generates an RNA which contains only one unit and then
initializes the state binding point to it.
The enzyme executes the program commands one by one, until reaching a command called
33
2022 ICPC Asia Taoyuan Site
‘STOP mark’. The program commands are very simple, much different from modern program-
ming languages. There are only 9 kinds of commands:
0 STOP mark. Stop the execution.
1 Move the state binding point to the next one. If it is after the last one, put a 0 unit.
2 Move the state binding point to the previous one. If it is before the first one, put a 0
unit.
3 Replace the data unit under the state binding point with the numerically larger one. If
it goes above the largest one (9), then replace it with -1.
4 Replace the data unit under the state binding point with the numerically smaller one. If
it goes below the smallest one (-1), then replace it with 9.
5 Copy the data unit under the state binding point to the output point.
6 If there are no input data units, replace the data unit under the state binding point with
-1. Otherwise, replace the data unit under the state binding point with the data unit
under the input point. And move the input binding point to the next data unit.
7 If the data unit under the state binding point is not 0, then move the program bind
point to the next command. Otherwise, move the program binding point forward to the
command after the ‘matching’ 8 command.
8 If the data unit under the state binding point is 0, then move the program binding point
to the next command. Otherwise, move the program binding point backward to the
command after the ‘matching’ 7 command.
The word ‘matching’ means to treat command 7 and command 8 as parentheses ‘(’ and ‘)’.
They should form a valid paired expression. And the matched commands correspond to the
matched parentheses. The paired command 7 and command 8 are often used as a loop.
The program binding point moves to the next command after executing the current one, except
command 0,7, and 8.
The demonstration problem is simple: Read a series of non-negative digits as a decimal number
and determine if it is a multiple of 𝑘. Additionally, the program length and the running steps
should not exceed 106.
They prepared a simulation program (simu.c) for you. The first line of the input for the
simulator is the RNA program. The following lines are input RNAs for the RNA program.
Use the symbol ’-’ in the input to represent -1, and symbols ’0’ to ’9’ to represent 0 to 9. The
simulator will execute the program for each input data, and output the final result and the
34
2022 ICPC Asia Taoyuan Site
running step counts. The simulator additionally accepts a special command, ‘9’. Every time
it reaches command ‘9’, it will output the current result, the state data, and the running step
counts. The execution of command ‘9’ didn’t count into the steps.
35
2022 ICPC Asia Taoyuan Site
/\* simu . c \*/
/\* gcc -o simu simu . c \*/
# include < stdio .h >
# include < string .h >
char \* cmds [10] =
{ " CCC " , " ACG " , " UGA " , " UGC " , " UAC "
, " GCG " , " UCC " , " AGG " , " UGU " , " CAC "
};
char code [1000002] , memory [2000001] , input [1000001];
static inline int get\_cmd ( char \* code ){
for ( int i =9; i >=0; --i )
if ( strncmp ( cmds [ i ] , code , 3)==0 )
return i ;
return -1;
}
int main (){
if ( ! fgets ( code , 1000002 , stdin ) ){
puts (" no code ");
return 1;
}
int code\_len = strlen ( code );
if ( code [ code\_len -1]!= ’\ n ’ ){
puts (" code too long ");
return 1;
}
code [ - - code\_len ] = 0;
while ( fgets ( input , 1000001 , stdin ) ){
char \* ip = code , \* input\_p = input ;
char \* mem = memory + 1000000;
char \* mem\_begin = mem , \* mem\_end = mem ;
\* mem = 0;
int step = 0 , eof = 0;
while (1){
if ( step == 1000000 ){
puts (" step out of bound ");
break ;
36
2022 ICPC Asia Taoyuan Site
}
if ( code + code\_len - ip < 3 ){
puts (" code out of bound ");
break ;
}
int cmd = get\_cmd ( ip );
if ( cmd <0 ){
printf (" invalid code point : % c % c % c \ n " ,
ip [0] , ip [1] , ip [2]);
break ;
}
if ( cmd ==0 ){
puts (" stop normally ");
break ;
}
if ( cmd ==1 ){
++ mem ;
if ( mem > mem\_end )
\*++ mem\_end = 0;
}
else if ( cmd ==2 ){
-- mem ;
if ( mem < mem\_begin )
\* - - mem\_begin = 0;
}
else if ( cmd ==3 ){
if ( \* mem ==9 )
\* mem = -1;
else
++\* mem ;
}
else if ( cmd ==4 ){
if ( \* mem == -1 )
\* mem = 9;
else
- -\* mem ;
}
else if ( cmd ==5 ){
if ( \* mem == -1 )
37
2022 ICPC Asia Taoyuan Site
putchar ( ’ - ’);
else
putchar ( ’0 ’ + \* mem );
}
else if ( cmd ==6 ){
while (1){
if ( !\* input\_p || \* input\_p == ’\ n ’ ){
\* mem = -1;
break ;
}
if ( \* input\_p == ’ - ’ ){
\* mem = -1;
++ input\_p ;
break ;
}
if ( ’0 ’ <=\* input\_p && \* input\_p <= ’9 ’ ){
\* mem = \* input\_p ++ - ’0 ’;
break ;
}
++ input\_p ;
}
}
else if ( cmd ==7 ){
if ( !\* mem ){
int skip = 1;
while ( skip ){
ip += 3;
if ( code + code\_len - ip < 3 ){
puts (" 7 can ’ t find matched 8");
goto END ;
}
if ( strncmp ( cmds [8] , ip , 3)==0 )
-- skip ;
else if ( strncmp ( cmds [7] , ip , 3)==0 )
++ skip ;
}
}
}
else if ( cmd ==8 ){
38
2022 ICPC Asia Taoyuan Site
if ( \* mem ){
int skip = 1;
while ( skip ){
ip -= 3;
if ( ip < code ){
puts (" 8 can ’ t find matched 7");
goto END ;
}
if ( strncmp ( cmds [7] , ip , 3)==0 )
-- skip ;
else if ( strncmp ( cmds [8] , ip , 3)==0 )
++ skip ;
}
}
}
else if ( cmd ==9 ){
printf ("\ nstep : %d , state : " , step );
for ( char \* p = mem\_begin ; p <= mem\_end ; ++ p )
if ( p == mem )
printf ("[% c ]" , \*p <0 ? ’-’ : ’0 ’+\* p );
else
putchar (\* p <0 ? ’-’ : ’0 ’+\* p );
printf (" , code :");
for ( char \* p = code ; p < code + code\_len ; p +=3)
printf ("% c % c % c % c " ,
p == ip ? ’[ ’ : p == ip +3 ? ’] ’ : ’ ’,
p [0] , p [1] , p [2]);
if ( code + code\_len == ip +3 )
putchar ( ’] ’);
puts ("");
-- step ;
}
++ step ;
ip += 3;
}
END :;
}
return 0;
}
39
2022 ICPC Asia Taoyuan Site
Input Format
The only line includes a positive integer: 𝑘.
Output Format
The output file should contain one line, which is the command RNA.
This program will read a series of non-negative digits as a decimal integer 𝑛. If 𝑛 is a multiple
of 𝑘, output 1, otherwise output 0.
Your program reads and writes numeric data directly. The enzyme will transform them from
and to nucleobases.
The RNA code length should not exceed 106. The number of running steps should not exceed
106.
Technical Specification
(cid:136) 1 ≤ 𝑘 ≤ 6
(cid:136) 1 ≤ 𝑛 ≤ 109
There’s only one line in each sample output. We broke it into lines in samples because of the
paper layout. You should concatenate them into one line.
The following is the running example of the first sample program.
Program
UCC AGG UAC UGU UGC GCG CCC
UCC AGG UAC UGU UGC GCG CCC
UCC AGG UAC UGU UGC GCG CCC
UCC AGG UAC UGU UGC GCG CCC
UCC AGG UAC UGU UGC GCG CCC
UCC AGG UAC UGU UGC GCG CCC
UCC AGG UAC UGU UGC GCG CCC
UCC AGG UAC UGU UGC GCG CCC
UCC AGG UAC UGU UGC GCG CCC
UCC AGG UAC UGU UGC GCG CCC
UCC AGG UAC UGU UGC GCG CCC
UCC AGG UAC UGU UGC GCG CCC
Memory Input Output Comment
3
IN
BEGIN: 3 != 0
DEC
END: 2 != 0
DEC
END: 1 != 0
DEC
END: 0 == 0
INC
OUT
STOP
1
1
3
3
2
2
1
1
0
0
1
1
1
40
2022 ICPC Asia Taoyuan Site
Sample Input 1
Sample Output 1
1
UCCAGGUACUGUUGCGCGCCC
Sample Input 2
Sample Output 2
2
UGCAGGUACACGAGGUACUG UUGA AGGU AC AC
GUGCUGAUGUUCCUGCUGUA CGUG CAGG UA CU
GAUGCACGAGGUACUGAUAC ACGA GGUA CU GA
UGCACGAGGUACUGAUACAC GAGG UACU GA UG
CACGAGGUACUGAUACACGA GGUA CUGA UG CA
CGAGGUACUGAUACACGAGG UACU GAUG CA CG
AGGUACUGAUACACGUGUUG UUGU UGUU GU UG
UUGUUGUUGUUGUUGAGCGCCC
Sample Input 3
Sample Output 3
3
UGCAGGACGACGUCCAGGUA CACG UGCA CG UG
CUGAUGAUGUACGACGACGU GCUG AUGC AG GU
ACACGAGGUACUGUUGAUGU ACGA GGUG AU GA
UGAUGCUGAAGGUACACGAG GUAC UGUU GA UG
UACGGCGCCCUGUUGAUGAA GGUA CUGA UG CA
CGAGGUACUGAUGCACGAGG UACU GAUA CU AC
ACGAGGUACUGAUGCACGAG GUAC UGAU GC AC
GAGGUACUGAUACUACACGA GGUA CUGA UG CA
CGAGGUACUGAUGCACGAGG UACU GAUA CU AC
ACGUGUUGUUGUUGUUGUUG UUGU UGUU GU UG
AAGGUACUGAUGCACGUGUU GAAG GUAC AC GU
GCUGAAGGUACACGUGCUGA AGGU ACAC GU AC
UACUGAAGGUACACGUGCUG AUGU UGUU GU UG
UACGAGGUACUGAUGCA CG UGUU GAUG AU GU
41
Sample Input 4
Sample Output 4
2022 ICPC Asia Taoyuan Site
6
UGCAGGACGACGUCCAGGUA CACG UGCA CG UG
CUGAUGAUGUACGACGACGU GCUG AUGC AG GU
ACACGAGGUACUGUUGAUGU ACGA GGUG AU GA
UGAUGAAGGAGGUACUGUGC GCCC UGUA CG AC
GACGACGACGACGUGCAGGU ACUG AUGC AC GA
GGUACUGAUACACGAGGUAC UGAU GCAC GA GG
UACUGAUACACGAGGUACUG AUGC ACGA GG UA
CUGAUACACGAGGUACUGAU GCAC GAGG UA CU
GAUACACGAGGUACUGAUGC ACGA GGUA CU GA
UACACGUGUUGUUGUUGUUG UUGU UGUU GU UG
UUGUUGAGCGCCCUGUUGAA CGAC GAGG UA CU
GUACGAGGUACUGUUGAUGA UGAU GAAG GU AC
ACGACGACGUGCACGUGCUG AUGA UGAU GA UG
UACGACGACGAGGUACUGAU GAUG AUGC AC GA
CGACGUGUUGAUGAUGAAGG UACU GAUG CA CG
AGGUACUGAUGCACGAGGUA CUGA UACU AC AC
GAGGUACUGAUGCACGAGGU ACUG AUGC AC GA
GGUACUGAUACUACACGAGG UACU GAUG CA CG
AGGUACUGAUGCACGAGGUA CUGA UACU AC AC
GUGUUGUUGUUGUUGUUGUU GUUG UUGU UG AA
GGUACUGAUGCACGUGUUGA AGGU ACAC GU GC
UGAAGGUACACGUGCUGAAG GUAC ACGU AC UA
CUGAAGGUACACGUGCUGAU GUUG UUGU UG UA
CGAGGUACUGAUGCACGU GUUGAUGAUGU
42
2022 ICPC Asia Taoyuan Site
Problem M
Connectivity Problem
Time limit: 3 seconds
Memory limit: 1024 megabytes
Problem Description
Captain Jack occupies 𝑛 islands. He wants to build a kingdom in the 𝑛 islands. He names each
island with an index 𝑖, 1 ≤ 𝑖 ≤ 𝑛. At the beginning, there was no bridge between any two
islands. However, Jack wants to inspect any two islands 𝑝 and 𝑞 by car. When Jack cannot
travel from island 𝑝 to island 𝑞, he will build a bridge between islands 𝑝 and 𝑞. Given two
island indices 𝑝 and 𝑞, please write a program to help Jack to see whether he can travel from 𝑝
to 𝑞. For example, at first Jack wants to travel from island 2 to island 3, but there is no bridge
between them. Then the program must output ”N” because he cannot travel from island 2 to
island 3 by car. After that, Jack decides to build a bridge between island 2 and island 3. Next,
Jack wants to travel from island 3 to island 4, but there is still no bridge connecting island 4
to any other islands that are connected to island 3. So your program must output ”N”. Next,
Jack wants to travel from island 2 to island 4, your program will output ”Y” because there is
a bridge between islands 2 and 3 and there is a bridge between 3 and 4. In Table 2, we give an
example of this process.
Table 2: Connectivity example
Input 𝑝 𝑞 Output Previous pairs imply that 𝑝 is connected to 𝑞
Build a bridge between island 2 and island 3
Build a bridge between island 3 and island 4
There is a bridge between islands 2 and 3
and there is a bridge between 3 and 4.
2 3
3 4
2 4
N
N
Y
Input Format
The first line of input is an integer 𝑛, 1 ≤ 𝑛 ≤ 10000, denoting the number of times that Jack
travels between two islands. The following 𝑛 lines contains two integers 𝑝 and 𝑞 separated with
a space indicating that Jack wants to travel from island 𝑝 to island 𝑞 where 0 ≤ 𝑝, 𝑞 < 1000.
Output Format
For each test case, output one line containing ”Y” or ”N” which indicates whether Jack can
travel from island 𝑝 to island 𝑞 or not.
43
2022 ICPC Asia Taoyuan Site
Technical Specification
(cid:136) 1 ≤ 𝑛 ≤ 10000
(cid:136) 0 ≤ 𝑝, 𝑞 < 1000, and 𝑝 ̸= 𝑞.
Sample Input 1
Sample Output 1
12
3 4
4 9
8 1
2 3
5 6
2 9
5 9
7 3
4 8
5 6
1 8
6 1
N
N
N
N
N
Y
N
N
N
Y
Y
Y
44
