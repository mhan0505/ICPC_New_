The 2021
Asia Macau Regional Contest
Contest Session
April 3, 2022
Problem List
So I’ll Max Out My Constructive Algorithm Skills
The Matching System
Laser Trap
Shortest Path Fast Algorithm
Pass the Ball!
Sandpile on Clique
Cyclic Buffer
Permutation on Tree
LCS Spanning Tree
Colorful Tree
Link-Cut Tree
A
B
C
D
E
F
G
H
I
J
K
This problem set should contain 11 (eleven) problems on 14 (fourteen) numbered pages. Please
inform a runner immediately if something is missing from your problem set.
Prepared by SUA Programming Contest Problem Setter Team.
https://sua.ac/
Hosted by
Problem Set Prepared by
It’s against the rules to open non-contest websites during the contest.
If you’re interested (which is our pleasure),
please scan the QR code only after the contest.
The 2021 ICPC Asia Macau Regional Contest
2022/04/03
Problem A. So I’ll Max Out My Constructive Algorithm Skills
BaoBao the Witch is stuck in a maze with n rows and n columns, where the height of the cell in the i-th
row and the j-th column is hi,j. To get out of the maze, BaoBao has to ﬁnd a path which passes through
each cell exactly once. Each time she can only move into the neighboring cell sharing a same edge with
the current one. But as we know, BaoBao is super lazy, so every time when she climbs up (that is to
say, moving from a cell with a smaller height to another with a larger height) her happiness value will
decrease. As her helping hand, your task is to ﬁnd a valid path so that when moving along the path, the
number of times BaoBao climbs up will not be more than the number of times she climbs down.
More formally, you need to ﬁnd a sequence (x1, y1), (x2, y2), · · · , (xn2, yn2) such that:
• For all 1 ≤ i ≤ n2, 1 ≤ xi, yi ≤ n;
• For all 1 ≤ i, j ≤ n2, i (cid:54)= j, (xi, yi) (cid:54)= (xj, yj);
• For all 2 ≤ i ≤ n2, |xi − xi−1| + |yi − yi−1| = 1;
•
[hxi−1,yi−1 < hxi,yi] ≤
n2
(cid:80)
i=2
when it is false.
n2
(cid:80)
i=2
[hxi−1,yi−1 > hxi,yi], where [P ] equals 1 when P is true, and equals 0
Additionally, you discover that the heights in all cells are a permutation of n2, so you just need to output
the height of each cell in a valid path.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T (1 ≤ T ≤ 100) indicating
the number of test cases. For each test case:
The ﬁrst line contains an integer n (2 ≤ n ≤ 64) indicating the size of the maze.
For the following n lines, the i-th line contains n integers hi,1, hi,2, · · · , hi,n (1 ≤ hi,j ≤ n2) where hi,j
indicates the height of the cell in the i-th row and the j-th column. It’s guaranteed that all integers in
the input make up a permutation of n2.
Output
For each test case output one line containing n2 separated by a space indicating the heights of each cell
in a valid path. If there are multiple valid answers you can output any of them. It’s easy to prove that an
answer always exists.
Please, DO NOT output extra spaces at the end of each line, or your answer may be considered incorrect!
Example
1
2
4 3
2 1
standard input
standard output
4 3 1 2
Page 1 of 14
The 2021 ICPC Asia Macau Regional Contest
2022/04/03
Problem B. The Matching System
As the leader of the safety department, you are asked to check an ancient matching system in your
company.
The system is fed with two strings, a to-be-matched string and a pattern string, and will determine
whether the former can match the latter. The former string is a strict binary string(i.e., contains only 0
and 1), and the latter string consists of four types of characters 0, 1, \*, ˆ, where \* means match zero or
more arbitrary binary characters, and ˆ means match exactly one binary character.
The system has two matching methods: maximum matching and minimum matching.
Consider the starting positions of the two strings. The maximum matching method will make diﬀerent
decisions based on the current character of the pattern string:
• \*: The system will enumerate i from L to 0, where L is the remaining length of the to-be-matched
string. Before each enumeration starts, the system consumes 1 unit of energy. Then it temporarily
assumes that the current \* in the pattern string matches the consecutive i characters in the to-be-
matched string, and tries to match the remaining positions of two strings recursively. As long as
one attempt is successful, the system will give up the remaining enumeration and stop the whole
system. Otherwise, it will try the next enumeration until all attempts are tried and ﬁnally return
to the previous \* enumeration.
• 0,1: The system will stop and return to the previous \* enumeration if the to-be-matched string has
been exhausted. Otherwise, it consumes 1 unit of energy to compare the current characters between
the pattern string and the to-be-matched string. It will continue analyzing the remaining positions
of these two strings if the result is the same, otherwise, return back to the previous \* enumeration.
• ˆ: The system will stop and return to the previous \* enumeration if the to-be-matched string has
been exhausted. Otherwise, it consumes 1 unit of energy and moves on of two strings.
When the pattern string is exhausted, the system will check the to-be-matched string at the same time.
It will return“Yes” and stop the whole process if the to-be-matched string is also exhausted, otherwise, it
will return to the previous \* enumeration. After all attempts are tried and no matching method is found,
the system will eventually return “No”.
Minimum matching does a similar thing except for the enumeration order of \* (i.e., enumerate i from 0
to L).
These two matching methods seem not very eﬀective, so you want to hack them. Please construct both
a pattern string and a to-be-matched string of length n for each matching method, so that the system
answers “Yes” and the energy consumption is as large as possible.
Page 2 of 14
The 2021 ICPC Asia Macau Regional Contest
2022/04/03
Input
There is only one test case in each test ﬁle.
The ﬁrst and only line contains an integer n (1 ≤ n ≤ 103) indicating the length of strings need to be
constructed.
Output
Please output the pattern string, the to-be-matched string, and the energy cost for the maximum matching
method in the ﬁrst 3 lines. Then output the pattern string, the to-be-matched string, and the energy cost
for the minimum matching method in the next 3 lines.
If there are multiple constructing ways, you can output any of them.
The energy cost may be very large, so you need to output the value modulo (109 + 7). Note that this is
only for your convenience and you need to maximize the energy cost before the modulus.
Example
3
standard input
standard output
\*0\*
011
8
\*\*1
101
7
Page 3 of 14
The 2021 ICPC Asia Macau Regional Contest
2022/04/03
Problem C. Laser Trap
BaoBao is playing the famous game Elden Ring these days. It’s an open-world game in which you can
control your character to travel from places to places. However, your character could also enter a trap
and you need to ﬁgure out how to escape. Right now, BaoBao’s character is stuck in a 2-dimensional
plane with deadly lasers. There are n laser generators (each can be regarded as a point) shooting laser
beams between every pair of them (so there are n(n−1)
laser beams in total). The beams start and end at
generator points and do not stretch to inﬁnity.
Starting at point (0, 0), BaoBao wants to escape to point (1010101010
) without touching any laser
beam or generator. In order to do so, BaoBao can ask her friend DreamGrid to remove any number of laser
generators, together with any laser beam that starts or ends at these generators. Output the minimum
number of laser generators that need to be erased for the escape.
, 1010101010
2
Note that BaoBao does not need to move in a speciﬁc direction to escape. Her escaping route can even
be a curve if necessary.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains an integer n (1 ≤ n ≤ 106) indicating the number of laser generators.
For the following n lines, the i-th line contains two integers xi and yi (−109 ≤ xi, yi ≤ 109) indicating the
location of the i-th laser generator.
It is guaranteed that no two generators coincide, and no laser beam or generator will touch (0, 0).
It is also guaranteed that the sum of n of all test cases will not exceed 106.
Output
For each test case output one line containing one integer indicating the minimum number of generators
that need to be removed.
Page 4 of 14
The 2021 ICPC Asia Macau Regional Contest
2022/04/03
standard input
standard output
0
1
2
Example
3
2
1 0
2 0
3
1 0
0 1
-1 -1
5
2 -1
1 2
-1 2
-2 -1
0 -2
Note
The second and the third sample test cases are shown below. Solid dots and lines represent the remaining
laser generators and beams, while hollow dots and dashed lines represent the removed laser generators
and beams. The arrow is the escaping route.
Page 5 of 14
The 2021 ICPC Asia Macau Regional Contest
2022/04/03
Problem D. Shortest Path Fast Algorithm
Recently, BaoBao has learned the Shortest Path Fast Algorithm (SPFA, or more formally, Bellman-Ford-
Moore Algorithm) to solve the shortest path problem eﬃciently. He realizes that the algorithm looks so
similar to the Dijkstra’s algorithm after replacing the FIFO queue with priority queue, and shows you the
below pseudo code.
3:
4:
5:
6:
7:
8:
9:
10:
11:
12:
13:
14:
15:
16:
17:
18:
19:
20:
21:
22:
23:
Algorithm 1 The Shortest Path Fast Algorithm
1: function Spfa(G, s)
2:
Create vertex priority queue Q
for each vertex v in G do
dist[v] ← +∞
vis[v] ← false
end for
dist[s] ← 0
Add s into Q with priority value 0
vis[s] ← true
cnt ← 0
while Q is not empty do
Pick and remove best vertex u from Q
vis[u] ← false
cnt ← cnt + 1
for each neighbor v of u in G do
(cid:46) G is the given graph and s is the source vertex
(cid:46) Unknown distance from s to v
(cid:46) No vertex is in Q at the beginning
(cid:46) Initialize distance from s to s to be 0
(cid:46) Number of times we poll the priority queue
(cid:46) Explained below
d ← dist[u] + wu,v
if dist[v] > d then
dist[v] ← d
if vis[v] is false then
(cid:46) wu,v is the weight of edge connecting vertices u and v in G
(cid:46) Update dist[v] if d is better
Add v into Q with priority value d
vis[v] ← true
end if
end if
24:
end for
end while
25:
26: end function
By picking the best vertex from Q we mean picking the vertex with the smallest priority value (in case
that multiple vertices have the smallest priority value, pick the vertex with the largest index among them).
You, the future computer scientist, ﬁnd the BaoBao-modiﬁed SPFA algorithm works so slow in some
carefully construted graph. However, BaoBao is sure that his algorithm works well, unless you show him
a simple undirected graph that makes the variable cnt in the SPFA function no less than a certain k at
some time.
Just teach him a lesson!
Input
There is only one test case in each test ﬁle.
The ﬁrst and only line of the input contains a single integer k where k = 1 for the sample test case and
k = 105 for the only secret test case.
Output
Output several lines in the following format to describe the input data of a simple undirected graph that
makes the variable cnt in the SPFA function no less than k at some time.
Page 6 of 14
The 2021 ICPC Asia Macau Regional Contest
2022/04/03
The ﬁrst line contains two integers n (1 ≤ n ≤ 100) and m (0 ≤ m ≤ 103), indicating the number of
vertices and edges in the graph.
Then m lines follow, the i-th of which contains three integers ui, vi (1 ≤ ui, vi ≤ n) and wi (1 ≤ wi ≤ 106),
indicating that the i-th edge in the graph has a weight of wi and connects the ui-th and the vi-th vertices.
Note that a simple graph contains no self-loops and no multiple edges.
Example
1
Note
standard input
standard output
4 6
1 2 1
2 3 2
3 4 3
4 1 4
1 3 5
2 4 6
For your convenience, you can copy the C++ code, which corresponds to the given pseudo code, from the
contest website. Save the code as spfa.cpp, use g++ spfa.cpp -O2 -o spfa to compile it and you will
get an executable ﬁle named spfa. Run spfa, feed your output to its standard input and it will print out
the ﬁnal value of cnt. Given the sample output it will print out 4, which means the sample output is not
suﬃcient to pass the secret test case.
Note that the given code does not check the validity of your output (for example it does not check if
your output is really a simple graph). You might still fail the test if your output is invalid, even if the
executable prints out a large value.
Page 7 of 14
The 2021 ICPC Asia Macau Regional Contest
2022/04/03
Problem E. Pass the Ball!
There are n children playing with n balls. Both children and balls are numbered from 1 to n.
Before the game, n integers p1, p2, · · · , pn are given. In each round of the game, child i will pass the ball
he possesses to child pi. It is guaranteed that no child will pass his ball to himself, which means pi (cid:54)= i.
Moreover, we also know that after each round, each child will hold exactly one ball.
Let bi be the ball possessed by child i. At the beginning of the game, child i (1 ≤ i ≤ n) will be carrying
ball i, which means bi = i initially. You’re asked to process q queries. For each query you’re given an
integer k and you need to compute the value of
i × bi after k rounds.
n
(cid:80)
i=1
Input
There is only one test case for each test ﬁle.
The ﬁrst line of the input contains two integers n (2 ≤ n ≤ 105) and q (1 ≤ q ≤ 105), indicating the
number of children and the number of queries.
The second line contains n integers p1, p2, · · · , pn (1 ≤ pi ≤ n) indicating how the children pass the balls
around.
For the following q lines, the i-th line contains one integer ki (1 ≤ ki ≤ 109) indicating a query asking for
the result after ki rounds.
Output
For each query output one line containing one integer indicating the answer.
standard input
standard output
25
20
25
30
Example
4 4
2 4 1 3
1
2
3
4
Note
The sample test case is explained below.
Round b1
3
4
2
1
1
2
3
4
b2
1
3
4
2
b3
4
2
1
3
b4 Answer
2
1
3
4
25
20
25
30
Page 8 of 14
The 2021 ICPC Asia Macau Regional Contest
2022/04/03
Problem F. Sandpile on Clique
The Abelian Sandpile Model is a famous dynamical system displaying self-organized criticality. It has been
studied for decades since it was introduced by Per Bak, Chao Tang and Kurt Wiesenfeld in a 1987 paper.
The sandpile prediction is of wide interest in physics, computer science, and mathematics, both for its
beautiful algebraic structure and for its relevance to applications like load balancing and derandomization
of models like internal diﬀusion-limited aggregation. The sandpile model is related to many other models
and physical phenomena, like the rotor-routing model, avalanche models.
In the sandpile model, we are given an undirected graph G whose vertices are indexed from 1 to n. We’re
also given n integers a1, a2, · · · , an where ai indicates that there are ai chips placed on vertex i initially.
Each turn we will pick an arbitrary vertex v such that the number of chips on v is not smaller than the
number of edges connecting v, denoted as dv. For each neighbor of v, it will receive one chip from v.
Therefore, v will lost dv chips. This process is called ﬁring or toppling. Firing will keep happening until
no vertex v has at least dv chips.
It can be proven that the order of ﬁring doesn’t aﬀect the result. Meanwhile, it is also possible that the
ﬁring will never terminate. This instance is described as “recurrent”. Now you are given a clique and the
initial number of chips. Determine whether this instance is a recurrent one. If not, please output the ﬁnal
number of chips for each node respectively.
A clique (also called a complete graph) is a graph where every two vertices are connected with an edge.
Input
There is only one test case in each test ﬁle.
The ﬁrst line of the input contains an integer n (2 ≤ n ≤ 5 × 105) indicating the size of the clique.
The second line contains n integers a1, a2, · · · , an (0 ≤ ai ≤ 109) where ai indicates the initial number of
chips placed on vertex i.
Output
Output one line. If the given sandpile instance will terminate, output n integers separated by a space
where the i-th integer indicates the ﬁnal number of chips on the i-th vertex. Otherwise output “Recurrent”
(without quotes) instead.
Please, DO NOT output extra spaces at the end of each line or your solution may be considered incorrect!
Examples
5
5 0 3 0 3
2
1 0
standard input
standard output
3 3 1 3 1
Recurrent
Note
For the ﬁrst sample test case:
• We can only select vertex 1 at the beginning. The number of chips becomes {1, 1, 4, 1, 4}.
• We can now select vertex 3 or 5 because both of them have at least 4 chips. We select vertex 3 and
the number of chips becomes {2, 2, 0, 2, 5}. Selecting vertex 5 will lead to the same result.
• We now select vertex 5. The number of chips becomes {3, 3, 1, 3, 1}. There is no vertex with at least
4 chips so the ﬁring terminates.
For the second sample test case, we can select vertex 1 and 2 repeatedly. The ﬁring never terminates.
Page 9 of 14
The 2021 ICPC Asia Macau Regional Contest
2022/04/03
Problem G. Cyclic Buﬀer
There is a cyclic buﬀer of size n with readers from the 1-st position to the k-th position (both inclusive).
Let ai (1 ≤ i ≤ n) be the integer at the i-th position of the buﬀer initially. What’s more, a1, a2, · · · , an
form a permutation of n.
We’re going to visit all the integers from 1 to n (both inclusive) in increasing order. An integer can be
visited only when it is residing in positions with readers (that is to say, when it is in the ﬁrst k positions).
In case that an integer cannot be visited, we can shift the whole buﬀer in either directions any number of
times.
• If we shift the buﬀer to the left once, integers in the i-th position will be moved to the (i − 1)-th
position if i > 1, and integer in the 1-st position will be moved to the n-th position.
• If we shift the buﬀer to the right once, integers in the i-th position will be moved to the (i + 1)-th
position if i < n, and integer in the n-th position will be moved to the 1-st position.
What’s the minimum number of times to shift the buﬀer so that we can visit all the integers in increasing
order?
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains two integers n and k (1 ≤ k ≤ n ≤ 106) indicating the size of the buﬀer and the
number of readers.
The second line contains n integers a1, a2, · · · , an (1 ≤ ai ≤ n) where ai indicates the integer in the i-th
position of the buﬀer initially.
It’s guaranteed that the given n integers form a permutation of n. It’s also guaranteed that the sum of n
of all test cases will not exceed 106.
Output
For each test case output one line containing one integer indicating the minimum number of times to shift
the buﬀer so that all integers can be visited in increasing order.
standard input
standard output
3
0
Example
2
5 3
2 4 3 5 1
1 1
1
Note
For the ﬁrst sample test case:
• Shift to the right once so the buﬀer becomes {1, 2, 4, 3, 5}. 1 and 2 can now be visited in order as
they are in the ﬁrst 3 positions.
• Shift to the left twice so the buﬀer becomes {4, 3, 5, 1, 2}. 3, 4 and 5 can now be visited in order as
they are in the ﬁrst 3 positions.
Page 10 of 14
The 2021 ICPC Asia Macau Regional Contest
2022/04/03
Problem H. Permutation on Tree
Given a tree with n vertices where vertex r is the root, we say a permutation p1, p2, · · · , pn of n is good
if it satisﬁes the following constraint:
Let ax be the index of x in the permutation (That is, pax = x). For all 1 ≤ u, v ≤ n, if vertex
u is an ancestor of vertex v in the tree, then au < av.
Deﬁne the score of a permutation to be
|pi − pi+1| where |x| is the absolute value of x. Calculate the
sum of scores of all diﬀerent good permutations.
n−1
(cid:80)
i=1
Input
There is only one test case in each test ﬁle.
The ﬁrst line contains two integers n and r (2 ≤ n ≤ 200, 1 ≤ r ≤ n) indicating the size of the tree and
the root.
For the following (n − 1) lines, the i-th line contains two integers ui and vi (1 ≤ ui, vi ≤ n) indicating an
edge connecting vertex ui and vi in the tree.
Output
For each test case output one line containing one integer indicating the sum of scores of all diﬀerent good
permutations. As the answer may be large, output the answer modulo (109 + 7).
standard input
standard output
15
2
Examples
4 2
1 2
2 3
1 4
3 1
1 2
2 3
Note
For the ﬁrst sample test case, there are three good permutations: {2, 1, 3, 4}, {2, 1, 4, 3} and {2, 3, 1, 4}.
Their scores are 4, 5 and 6 respectively so the answer is 4 + 5 + 6 = 15.
For the second sample test case, there is only one good permutation: {1, 2, 3}. It’s score is 2.
Page 11 of 14
The 2021 ICPC Asia Macau Regional Contest
2022/04/03
Problem I. LCS Spanning Tree
Given a complete undirected graph of n vertices and n strings s1, s2, · · · , sn, the weight of edge connecting
vertices i and j is equal to the length of the longest common substring (LCS) between si and sj. Compute
the maximum total weight of any spanning tree on this graph.
A substring of a string can be obtained by removing some (possibly zero) characters from the beginning
and/or the end of that string. For example, “maca”, “aca” and “cau” are all substrings of “macau”, while
“acu” is not.
Input
There is only one test case in each test ﬁle.
The ﬁrst line of the input contains one integer n (1 ≤ n ≤ 2 × 106) indicating the number of vertices and
strings.
For the following n lines, the i-th line contains one string si (1 ≤ |si| ≤ 2×106) consisting only of lowercase
English letters.
It’s guaranteed that the sum of lengths of all strings will not exceed 2 × 106.
Output
Output one line containing one integer indicating the answer.
Examples
4
icpc
macau
regional
contest
3
ababa
babab
aba
standard input
standard output
4
7
Page 12 of 14
The 2021 ICPC Asia Macau Regional Contest
2022/04/03
Problem J. Colorful Tree
Your task is to maintain a colorful tree and process queries.
At the beginning, there is only one vertex numbered 1 with color C on the tree. Then there are q operations
of two types coming in order:
• 0 x c d: Add a new vertex indexed (n + 1) with color c to the tree, where n is the current number of
existing vertices. An edge connecting vertex x and (n + 1) with length d will also be added to the
tree.
• 1 x c: Change the color of vertex x to c.
After each operation, you should ﬁnd a pair of vertices u and v (1 ≤ u, v ≤ n) with diﬀerent colors in
the current tree so that the distance between u and v is as large as possible.
The distance between two vertices u and v is the length of the shortest path from u to v on the tree.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line of the input contains two integers q and C (1 ≤ q ≤ 5 × 105, 1 ≤ C ≤ q) indicating the
number of operations and the initial color of vertex 1.
For the following q lines, each line describes an operation taking place in order with 3 or 4 integers.
• If the i-th line contains 4 integers 0, xi, ci and di (1 ≤ xi ≤ n, 1 ≤ ci ≤ q, 1 ≤ d ≤ 109), the i-th
operation will add a new vertex (n + 1) with color ci to the tree and connect it to vertex xi with an
edge of length di.
• If the i-th line contains 3 integers 1, xi and ci (1 ≤ xi ≤ n, 1 ≤ ci ≤ q), the i-th operation will
change the color of vertex xi to ci.
It’s guaranteed that the sum of q of all test cases will not exceed 5 × 105.
Output
For each operation output the maximum distance between two vertices with diﬀerent colors. If no valid
pair exists output 0 instead.
Example
2
1 1
0 1 1 1
5 1
0 1 1 1
0 1 2 1
0 3 3 1
1 4 1
1 3 1
standard input
standard output
0
0
2
3
2
0
Page 13 of 14
The 2021 ICPC Asia Macau Regional Contest
2022/04/03
Problem K. Link-Cut Tree
BaoBao just learned how to use a data structure called link-cut tree to ﬁnd cycles in a graph and decided
to give it a try. BaoBao is given an undirected graph with n vertices and m edges, where the length of
the i-th edge equals 2i. She needs to ﬁnd a simple cycle with the smallest length.
A simple cycle is a subgraph of the original graph containing k (3 ≤ k ≤ n) vertices a1, a2, · · · , ak and k
edges such that for all 1 ≤ i ≤ k there is an edge connecting vertices ai and a(i mod k)+1 in the subgraph.
The length of a simple cycle is the total length of the edges in the cycle.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains two integers n and m (3 ≤ n ≤ 105, 1 ≤ m ≤ 105) indicating the number of vertices
and edges in the original graph.
For the following m lines, the i-th line contains two integers ui and vi (1 ≤ ui, vi ≤ n) indicating an edge
connecting vertices ui and vi with length 2i. There are no self loops nor multiple edges. Note that the
graph is not necessarily connected.
It’s guaranteed that neither the sum of n nor the sum of m of all test cases will exceed 106.
Output
For each test case output one line. If there are no simple cycles in the graph output “-1” (without quotes);
Otherwise output k integers separated by a space in increasing order indicating the indices of the edges
in the simple cycle with the smallest length. It can be shown that there is at most one answer.
Please, DO NOT output extra spaces at the end of each line, or your solution may be considered incorrect!
standard input
standard output
2 4 5 6
-1
Example
2
6 8
1 2
2 3
5 6
3 4
2 5
5 4
5 1
4 2
4 2
1 2
4 3
Note
The ﬁrst sample test case is shown below. The integers beside the edges are their indices (outside the
parentheses) and lengths (inside the parentheses). The simple cycle with the smallest length consists of
edges 2, 4, 5 and 6 with a length of 22 + 24 + 25 + 26 = 120.
Page 14 of 14
