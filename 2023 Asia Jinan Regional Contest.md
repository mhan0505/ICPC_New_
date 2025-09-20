The 2023 aa
Asia Jinan Regional Contest
Contest Session
December 3, 2023
Problem List
Many Many Heads
Graph Partitioning 2
Turn on the Light 2
Largest Digit
I Just Want... One More...
Say Hello to the Future
Gifts from Knowledge
Basic Substring Structure
Strange Sorting
Computational Intelligence
Rainbow Subarray
Ticket to Ride
Almost Convex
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
L
M
This problem set should contain 13 (thirteen) problems on 19 (nineteen) numbered pages. Please
inform a runner immediately if something is missing from your problem set.
Prepared by SUA Programming Contest Problem Setter Team.
https://sua.ac/
Hosted by
Problem Set Prepared by
It’s against the rules to open non-contest websites during the contest.
If you’re interested (which is our pleasure),
please scan the QR code only after the contest.
The 2023 ICPC Asia Jinan Regional Contest
2023/12/03
Problem A. Many Many Heads
Multi-Heads Cup, or MHC for short, is a worldwide programming contest made for the participants with
many many heads. The Chief Judge of the competition, Little Cyan Fish, is considering to design an
identiﬁcation number for each participant.
“And that’s it,” Little Cyan Fish thought, “Let’s use some bracket sequences!” He assigned a unique
balanced bracket sequence to each participant, with two kinds of the brackets - the round brackets (also
known as parentheses), and the square brackets. To make sure you understand the concepts of balanced
bracket sequence, Little Cyan Fish prepared a formal deﬁnition of the balanced bracket sequence:
• ε (an empty string) is a balanced bracket sequence.
• If A is a balacned bracket sequence, then (A) and [A] are both balanced bracket sequences.
• If A and B are balanced bracket sequences, then AB is also a balanced bracket sequence.
For example, “()”, “[()]” and “[()]()” are balanced bracket sequences, but “)(”, “[(])“ and “[)“ are
not.
For our multi-headed participants, memorizing a bracket sequence is not a diﬃcult task. However, the
challenge lies in their unique ability: because they have too much heads, they can’t discern the direction
of each bracket! Consequently, compared to the original balanced bracket sequence, they might recall
the sequence with some brackets changing their directions. For example, the bracket sequence “[()]()”
might be memorized as “]))]))” or “]()]))”. Fortunately, the type of brackets are guaranteed to remain
unchanged.
On the contest day, as Little Cyan Fish receives each participant’s bracket sequence, a question arises: Can
the original bracket sequence be deduced uniquely? In other words, Little Cyan Fish needs to determine
if the provided bracket sequence maps to exactly one balanced bracket sequence.
Please, help Little Cyan Fish to ﬁnish this task, so our multi-heads friends will be able to participate in
the contest!
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T , indicating the number of
test cases. For each test case:
The ﬁrst line contains a string S consisting of ‘(’, ‘)’, ‘[’, and ‘]’ (1 ≤ |S| ≤ 105), indicating the bracket
sequence.
It is guaranteed that:
• The sum of |S| over all test cases does not exceed 106.
• Each bracket sequence is obtained by changing the directions of some brackets in a balanced bracket
sequence.
Page 1 of 19
The 2023 ICPC Asia Jinan Regional Contest
2023/12/03
Output
For each test case:
• If the provided bracket sequence maps to more than one balanced bracket sequence, output a single
line No.
• Otherwise, output a single line Yes.
Example
6
))
((()
[()]
()[()]()
([()])
([])([])
Note
standard input
standard output
Yes
No
Yes
No
Yes
No
In the ﬁrst test case, the bracket sequence maps to exactly one balanced bracket sequence: (). So the
answer is Yes.
In the second test case, the bracket sequence corresponds to two distinct balanced bracket sequences: (())
and ()(). So the answer is No.
In the third test case, the bracket sequence maps to exactly one balanced bracket sequence: [()]. So the
answer is Yes.
In the fourth test case, the bracket sequence corresponds to two distinct balanced bracket sequences:
(([()])) and ()[()](). So the answer is No.
In the ﬁfth test case, the bracket sequence maps to exactly one balanced bracket sequence: ([()]). So
the answer is Yes.
In the sixth test case, the bracket sequence corresponds to three distinct balanced bracket sequences:
([])([]), ([]()[]) and ([[()]]). So the answer is No.
Page 2 of 19
The 2023 ICPC Asia Jinan Regional Contest
2023/12/03
Problem B. Graph Partitioning 2
After successfully solving the problem Cut Cut Cut!, Little Cyan Fish seeks to further hone his skills in
partitioning connected components within graphs.
One day, Little Cyan Fish is challenged by a mysterious sage with a unique problem. He is presented with
an unrooted tree containing n vertices and is given an integer k. Let E represent the set of all edges in
the tree. Little Cyan Fish’s objective is to identify a subset E(cid:48) ⊆ E. Upon removing all edges in E(cid:48), the
graph should split into several connected components, each with a size of either k or (k + 1).
As an expert in partitioning, Little Cyan Fish adeptly solves this problem. However, the mysterious sage’s
curiosity extends beyond mere mastery. He seeks to explore all potential outcomes. Consequently, he tasks
Little Cyan Fish with determining the total number of diﬀerent ways to select E(cid:48) ⊆ E while adhering to
the stated condition. Two ways are considered diﬀerent if the selected subsets of edges are diﬀerent.
Please help Little Cyan Fish to ﬁnish this challenge. As the answer may be large, you only need to provide
the answer modulo 998 244 353.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains two integers n and k (2 ≤ n ≤ 105, 1 ≤ k ≤ n) indicating the number of vertices
in the tree and the target size of the smaller connected components.
For the following (n − 1) lines, the i-th line contains two integers ui and vi (1 ≤ ui, vi ≤ n) indicating an
edge connecting vertices ui and vi in the tree.
It’s guaranteed that the sum of n of all test cases will not exceed 3 × 105.
Output
For each test case, output one line containing one integer indicating the number of ways to choose a subset
E(cid:48) modulo 998 244 353.
standard input
standard output
2
1
Example
2
8 2
1 2
3 1
4 6
3 5
2 4
8 5
5 7
4 3
1 2
1 3
2 4
Note
Let (u, v) be an edge connecting vertices u and v. For the ﬁrst sample test case, the two valid subsets of
edges are {(2, 4), (3, 5)} and {(1, 2), (3, 5)}.
Page 3 of 19
The 2023 ICPC Asia Jinan Regional Contest
2023/12/03
Problem C. Turn on the Light 2
Lux et Veritas
(Light and Truth)
The much-anticipated Universal Cup Final is around the corner! Little Cyan Fish is busy preparing the
venue for the competition. To make the venue gorgeous, Little Cyan Fish is planning to hang some light
bulbs.
Little Cyan Fish has m wires and plans to connect n light bulbs using these wires. Each wire needs to
connect two distinct bulbs and make all the bulbs form a single connected component. To maintain safety,
for any two bulbs there can be at most one wire connecting them directly, and no more than d wires can
be attached to a single bulb.
Once the bulbs are connected, Little Cyan Fish wants to illuminate some of them. Given that active bulbs
generate heat, positioning two lit bulbs adjacent to each other could be dangerous. Therefore, if two bulbs
are directly connected by a wire, they must not be illuminated at the same time. On the other hand,
he doesn’t want too few lights on, so he does not want to see an unlit bulb, such that all bulbs directly
connected to it are also unlit.
This leads Little Cyan Fish to wonder about the number of diﬀerent plans to turn on those bulbs to
fulﬁll the requirements. More so, he is keen on ﬁnding the optimal way to connect all the light bulbs to
maximize the number of the feasible lighting plans.
Given the integers m and d, your goal is to assist Little Cyan Fish in determining the optimal way to
connect n bulbs using all m wires, with the intent of maximizing the number of the ways to illuminate
the bulbs. Note that you have to determine the value of n by yourself.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T (1 ≤ T ≤ 200), indicating
the number of test cases. For each test case:
The ﬁrst and only line contains two integers m and d (2 ≤ m ≤ 20, 2 ≤ d ≤ m).
Output
For each test case:
In the ﬁrst line, output an integer w (1 ≤ w ≤ 2m+1), indicating the maximum number of ways to
illuminate the bulbs.
In the second line, output an integer n (1 ≤ n ≤ m + 1), indicating the number of bulbs Little Cyan Fish
should use.
Then output m lines, where the i-th line contains two integers ui and vi (1 ≤ ui, vi ≤ n, ui (cid:54)= vi) separated
by a space, indicating a wire connecting the ui-th and the vi-th bulb.
Page 4 of 19
The 2023 ICPC Asia Jinan Regional Contest
2023/12/03
Example
3
2 2
5 4
6 2
standard input
standard output
2
3
1 2
2 3
5
5
1 2
1 3
2 3
1 4
4 5
7
7
1 2
2 3
3 4
4 5
5 6
6 7
Note
We use colored circles to represent lit bulbs.
For the ﬁrst sample test case, the 2 ways to illuminate the bulbs are illustrated below.
For the second sample test case, the 5 ways to illuminate the bulbs are illustrated below.
Page 5 of 19
The 2023 ICPC Asia Jinan Regional Contest
2023/12/03
Problem D. Largest Digit
Let f (x) be the largest digit in the decimal representation of a positive integer x. For example, f (4523) = 5
and f (1001) = 1.
Given four positive integers la, ra, lb and rb such that la ≤ ra and lb ≤ rb, calculate the maximum value
of f (a + b), where la ≤ a ≤ ra and lb ≤ b ≤ rb.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T (1 ≤ T ≤ 103) indicating
the number of test cases. For each test case:
The ﬁrst and only line contains four integers la, ra, lb and rb (1 ≤ la ≤ ra ≤ 109, 1 ≤ lb ≤ rb ≤ 109).
Output
For each test case output one line containing one integer indicating the maximum value of f (a + b).
Example
standard input
standard output
2
178 182 83 85
2 5 3 6
Note
7
9
For the ﬁrst sample test case, the answer is f (182 + 85) = f (267) = 7.
For the second sample test case, the answer is f (4 + 5) = f (9) = 9.
Page 6 of 19
The 2023 ICPC Asia Jinan Regional Contest
2023/12/03
Problem E. I Just Want... One More...
After writing the paper Sandpile Prediction on Structured Undirected Graphs, Little Cyan Fish wants
everyone to solve more graph theory tasks. “We cannot survive without graph theory problems, and
everyone should come to do the sandpile prediction!”
A bipartite graph is a graph whose vertices can be divided into two disjoint sets U and V , such that every
edge in the graph connects a vertex in U to one in V . If the number of vertices in U and V are the same,
then this graph is called a balanced bipartite graph.
A matching in an undirected graph is a set of edges, in which any two edges have no common vertices.
A maximum matching of the graph is a matching containing the largest possible number of edges. The
matching number of a graph is the number of edges in its maximum matching.
Now, Little Cyan Fish gives you a balanced bipartite graph. You are asked to count the number of ways
to add exactly one edge between a vertex in U and a vertex in V , such that the matching number of the
graph is increased.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains two integers n and m (1 ≤ n, m ≤ 105) indicating number of vertices in U and V ,
and the number of edges.
For the following m lines, the i-th line contains two integers ui and vi (1 ≤ ui, vi ≤ n) indicating the i-th
edge connects the ui-th vertex in U and the vi-th vertex in V . The graph may contain multiple edges.
It’s guaranteed that the sum of (n + m) of all test cases will not exceed 4 × 105.
Output
For each test case output one line containing one integer indicating the answer.
standard input
standard output
6
0
4
Example
3
4 3
1 2
3 2
4 3
3 3
1 3
2 2
3 1
3 2
1 2
1 2
Note
For the ﬁrst sample test case, the matching number of the original graph is 2. By adding edge (1, 1), (1, 4),
(2, 1), (2, 4), (3, 1) or (3, 4), we can increase the matching number to 3. So the answer is 6.
For the second sample test case, the matching number of the original graph is 3. Obviously we cannot
increase the matching number since all vertices are in the matching, so the answer is 0.
For the third sample test case, the matching number of the original graph is 1. By adding edge (2, 1),
(2, 3), (3, 1) or (3, 3), we can increase the matching number to 2. So the answer is 4.
Page 7 of 19
The 2023 ICPC Asia Jinan Regional Contest
2023/12/03
Problem F. Say Hello to the Future
“Ugh... Well, can we restart our friendship?”
“What do you mean... You said, restart?”
“...”
A long time ago, Little Cyan Fish prepared a programming contest with his best friend Little F. They
proposed n problems in total, indexed with the integers from 1 to n. The i-th problem (1 ≤ i ≤ n) has a
diﬃculty rating ai.
Time ﬂies fast. It has been ﬁfteen months since their contest. Instead of being a participant in the
Informatics Olympiad, Little Cyan Fish has transitioned into a coach. But they once had a pact to run a
series of championships together.
Little Cyan Fish didn’t forget about it.
Now, Little Cyan Fish would like to group these n problems into several training activities. To ensure
the stories in the statements of the tasks are consistent, Little Cyan Fish wants to divide these n tasks
into several intervals. A dividing plan of the problems can be represented by a sequence of integers
0 = r0 < r1 < r2 < · · · < rk = n, meaning that there will be k training activities, and the i-th training
activity will contain all tasks whose indices are between (ri−1 + 1) and ri (both inclusive).
Furthermore, Little Cyan Fish doesn’t want an activity to be too unbalanced. If there is a hard problem
in an activity, then the activity needs to contain more problems. Formally, if task j is in the i-th activity
(i.e. ri−1 < j ≤ ri), then the inequality ri − ri−1 ≥ aj must hold.
Little Cyan Fish is interested in how many ways he could divide the problems to satisfy all the requirements
above, denoted by f (a). This question is easy for him, so Little Cyan Fish calculated it easily.
One day before the activities, Little Cyan Fish suddenly realized that those problems were too hard for
the participants. Therefore, he came up with a new easy problem with a diﬃculty rating of only 1. He is
wondering, for each 1 ≤ j ≤ n, if we deﬁne the sequence a(j) in the following way, what is the value of
f (a(j)).
a(j)
i =
(cid:40)
1
ai
i = j
otherwise
Since the value of f (a(j)) can be extremely large, you only need to output it modulo 998 244 353.
Input
There is only one test case in each test ﬁle.
The ﬁrst line of the input contains an integer n (1 ≤ n ≤ 2 × 105) indicating the number of problems.
The second line of the input contains n integers a1, a2, · · · , an (1 ≤ ai ≤ n), where ai is the diﬃculty
rating of the i-th problem.
Output
Output one line contains n integers separated by a space, where the i-th integer denotes the value of
f (a(i)), modulo 998 244 353.
Please, DO NOT output extra spaces at the end of each line, or your solution may be considered incorrect!
Page 8 of 19
The 2023 ICPC Asia Jinan Regional Contest
2023/12/03
Example
5
1 3 2 1 2
Note
standard input
standard output
3 6 3 3 6
In the sample test case, for j = 1, we have a(j) = [1, 3, 2, 1, 2]. There are 3 ways to assign the problems to
the activities, all as follows:
• [1], [3, 2, 1, 2]
• [1, 3, 2], [1, 2]
• [1, 3, 2, 1, 2]
For j = 2, we have a(j) = [1, 1, 2, 1, 2]. There are 6 ways to assign the problems to the activities, all as
follows:
• [1], [1], [2, 1, 2]
• [1], [1, 2], [1, 2]
• [1], [1, 2, 1, 2]
• [1, 1], [2, 1, 2]
• [1, 1, 2], [1, 2]
• [1, 1, 2, 1, 2]
For j = 3 and j = 4, all the plans are identical to the plans in j = 1.
For j = 5, we have a(j) = [1, 3, 2, 1, 1]. There are 6 ways to assign the problems to the activities, all as
follows:
• [1], [3, 2, 1], [1]
• [1], [3, 2, 1, 1]
• [1, 3, 2], [1], [1]
• [1, 3, 2], [1, 1]
• [1, 3, 2, 1], [1]
• [1, 3, 2, 1, 1]
Page 9 of 19
The 2023 ICPC Asia Jinan Regional Contest
2023/12/03
Problem G. Gifts from Knowledge
After studying the paper Solving Sparse Linear Systems Faster than Matrix Multiplication by Richard
Peng, and Santosh Vempala, Little Cyan Fish becomes obsessed with anything that is sparse. For example,
a sparse matrix. Here, a sparse matrix refers to a matrix in which the number of zero elements is much
higher than the number of non-zero elements. Now, Little Cyan Fish comes up with a problem about
binary sparse matrices and he wants you to try solving it.
Given a binary matrix (a matrix containing only 0s and 1s) with r rows and c columns, you can choose
whether to reverse each row or not. Find the number of ways to choose a set of rows to reverse (it is
allowed not to choose any row), so that every column has at most one 1. Two ways are considered diﬀerent
if a row is chosen in one of them but not the other.
By reversing a row, we mean this: Let the elements on the i-th row be bi,1, bi,2, · · · , bi,c from the ﬁrst
column to the last column. If you reverse the i-th row, it becomes bi,c, bi,c−1, · · · , bi,1.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains two integers r and c (1 ≤ r, c ≤ 106, 1 ≤ r × c ≤ 106) indicating the number of
rows and columns of the matrix.
For the following r lines, the i-th line contains a string bi,1bi,2 · · · bi,c (bi,j ∈ {0, 1}) where bi,j is the element
on the i-th row and the j-th column of the matrix.
It’s guaranteed that the sum of r × c of all test cases does not exceed 106.
Output
For each test case output one line containing one integer indicating the number of ways. As the answer
might be large, print the answer modulo (109 + 7).
standard input
standard output
4
0
2
Example
3
3 5
01100
10001
00010
2 1
1
1
2 3
001
001
Note
For the ﬁrst sample test case, the set of selected rows can be empty, {1, 3}, {2} or {1, 2, 3}. So the answer
is 4.
Page 10 of 19
The 2023 ICPC Asia Jinan Regional Contest
2023/12/03
Problem H. Basic Substring Structure
After writing the paper Faster Algorithms for Internal Dictionary Queries, Little Cyan Fish and
Kiwihadron decided to write this problem.
Let lcp(s, t) be the length of the longest common preﬁx of two strings s = s1s2 . . . sn and t = t1t2 . . . tm,
which is deﬁned as the maximum integer k such that 0 ≤ k ≤ min(n, m) and s1s2 . . . sk equals t1t2 . . . tk.
Little Cyan Fish gives you a non-empty string s = s1s2 . . . sn. Let f (s) =
is the suﬃx of s starting from si (i.e. suf(s, i) = sisi+1 . . . sn). Note that in this problem, the alphabet
contains n letters, not just 26.
For each i = 1, 2, · · · , n, you are asked to answer the following query: if you MUST change si to another
diﬀerent character c (c (cid:54)= si), choose the best character c and calculate the maximum value of f (s(i)),
where s(i) = s1 . . . si−1csi+1 . . . sn.
lcp(s, suf(s, i)), where suf(s, i)
n
(cid:80)
i=1
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains an integer n (2 ≤ n ≤ 2 × 105) indicating the length of the string.
The second line contains n integers s1, s2, . . . , sn (1 ≤ si ≤ n) where si indicates that the i-th character
of the string is the si-th letter in the alphabet.
It’s guaranteed that the sum of n over all test cases doesn’t exceed 2 × 105.
Output
Let m(i) be the maximum value of f (s(i)). To decrease the size of output, for each test case output one
line containing one integer which is
(m(i) ⊕ i), where ⊕ is the bitwise exclusive or operator.
n
(cid:80)
i=1
Example
standard input
standard output
2
4
2 1 1 2
12
1 1 4 5 1 4 1 9 1 9 8 10
Note
15
217
For the ﬁrst sample test case, let’s ﬁrst calculate the value of m(1).
• If you change s1 to 1, then f (s(1)) = 4 + 2 + 1 + 0 = 7.
• If you change s1 to 3 or 4, then f (s(1)) = 4 + 0 + 0 + 0 = 4.
So m(1) = 7.
Similarly, m(2) = 6, m(3) = 6 and m(4) = 4. So the answer is (7 ⊕ 1) + (6 ⊕ 2) + (6 ⊕ 3) + (4 ⊕ 4) = 15.
Page 11 of 19
The 2023 ICPC Asia Jinan Regional Contest
2023/12/03
Problem I. Strange Sorting
We present an extremely simple sorting
algorithm. It may look like it is obviously
wrong, but we prove that it is in fact correct.
a
aStanley P. Y. Fung. Is this the simplest
(and most surprising) sorting algorithm ever?
arXiv:2110.01111
After learning the strange sorting algorithm in the problem Paimon Sorting of The 2021 ICPC Asia
Nanjing Regional Contest, Little Cyan Fish comes up with the following task.
Given a sequence a1, a2, · · · , an which is a permutation of n, your task is to sort the permutation in
ascending order by applying the following operation for at most (cid:98) n
2 (cid:99) times: Choose two indices l and r
satisfying 1 ≤ l < r ≤ n and al > ar, and then sort al, al+1, · · · , ar in ascending order.
Recall that a permutation of n is a sequence of length n, in which each integer from 1 to n (both inclusive)
appears exactly once. Also recall that (cid:98)x(cid:99) indicates the largest integer less than or equal to x.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains an integer n (1 ≤ n ≤ 100) indicating the length of the permutation.
The second line contains n distinct integers a1, a2, · · · , an (1 ≤ ai ≤ n) indicating the given permutation.
It’s guaranteed that the sum of n of all test cases will not exceed 104.
Output
For each test case, ﬁrst output one line containing one integer k (0 ≤ k ≤ (cid:98) n
2 (cid:99)) indicating the number of
operations you’re going to use. Then output k lines, where the i-th line contains two integers li and ri
separated by a space, indicating the two indices you choose for the i-th operation.
It can be proven that the answer always exists. If there are multiple valid answers, you can output any of
them.
Example
3
6
2 3 4 6 5 1
5
1 2 3 4 5
3
2 3 1
Note
standard input
standard output
2
3 6
1 3
0
1
1 3
For the ﬁrst sample test case, after the 1-st operation the permutation becomes {2, 3, 1, 4, 5, 6}, and after
the 2-nd operation the permutation becomes {1, 2, 3, 4, 5, 6}, which is in ascending order.
Page 12 of 19
The 2023 ICPC Asia Jinan Regional Contest
2023/12/03
Problem J. Computational Intelligence
Given two straight line segments on a two-dimensional Cartesian plane, you need to pick a point uniformly
at random on each of them and calculate the expected Euclidean distance between the two picked points.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T (1 ≤ T ≤ 105) indicating
the number of test cases. For each test case:
The ﬁrst line contains four integers x1, y1, x2 and y2 (−103 ≤ x1, y1, x2, y2 ≤ 103) indicating that the two
endpoints of the ﬁrst segment are (x1, y1) and (x2, y2).
The second line contains four integers x3, y3, x4 and y4 (−103 ≤ x3, y3, x4, y4 ≤ 103) indicating that the
two endpoints of the second segment are (x3, y3) and (x4, y4).
It is guaranteed that the two segments both have positive lengths.
Output
For each test case, output one line containing one number indicating the expected distance between the
two randomly picked points.
Your answer will be considered correct if its absolute or relative error does not exceed 10−9. Formally
speaking, suppose that your output is a and the jury’s answer is b, your output is accepted if and only if
max(1,|b|) ≤ 10−9.
|a−b|
standard input
standard output
0.333333333333333333
0.765195716464212691
1.076635732895178009
Example
3
0 0 1 0
0 0 1 0
0 0 1 0
0 0 0 1
0 0 1 0
0 1 1 1
Note
Thanks to “Computational Intelligence”, we can know that:
For the ﬁrst sample case, the expected distance is
(cid:90) 1
(cid:90) 1
0
0
|x0 − x1| dx0 dx1 =
1
3
≈ 0.333333333333333333;
For the second sample case, the expected distance is
(cid:90) 1
(cid:90) 1
0
0
(cid:112)
x2 + y2 dx dy =
√
2 + ln(1 +
√
2)
3
≈ 0.765195716464212691;
For the third sample case, the expected distance is
(cid:90) 1
(cid:90) 1
0
0
(cid:112)
(x0 − x1)2 + 1 dx0 dx1 =
√
2 −
√
2)
2 + 3 ln(1 +
3
≈ 1.076635732895178009.
Page 13 of 19
The 2023 ICPC Asia Jinan Regional Contest
2023/12/03
Problem K. Rainbow Subarray
TEN is an exciting push-your-luck and auction board game. Players may push their luck to draw more
cards and use currency to buy additional cards in their attempt to build the longest number sequence in
each color. Here let’s consider a related problem to the game.
Photo by @freethemeeple on Instagram
Given a sequence a1, a2, · · · , an of length n, we say its continuous subarray al, al+1, al+2, · · · , ar is a
rainbow subarray if ai+1 − ai = 1 for all l ≤ i < r. Speciﬁcally, a subarray of length 1 is always a rainbow
subarray.
You can perform at most k operations. Each operation allows you to increase or decrease an element
in the sequence by one. Calculate the maximum possible length of the longest rainbow subarray after
performing the operations.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains two integers n and k (1 ≤ n ≤ 5 × 105, 0 ≤ k ≤ 1015) indicating the length of the
sequence and the maximum number of operations you can perform.
The second line contains n integers a1, a2, · · · , an (1 ≤ ai ≤ 109) indicating the sequence.
It’s guaranteed that the sum of n of all test cases will not exceed 5 × 105.
Output
For each test case output one line containing one integer indicating the maximum possible length of the
longest rainbow subarray after performing at most k operations.
Page 14 of 19
The 2023 ICPC Asia Jinan Regional Contest
2023/12/03
Example
standard input
standard output
4
3
5
1
1
5
7 5
7 2 5 5 4 11 7
6 0
100 3 4 5 99 100
5 6
1 1 1 1 1
5 50
100 200 300 400 500
1 100
3
Note
For the ﬁrst sample test case, we can perform 4 operations and change the sequence to {7, 3, 4, 5, 6, 11, 7}.
The longest rainbow subarray is {3, 4, 5, 6}, so the answer is 4.
For the second sample test case, we cannot perform any operation. The longest rainbow subarray is
{3, 4, 5}, so the answer is 3.
For the third sample test case, we can perform 6 operations and change the sequence to {−1, 0, 1, 2, 3}.
The whole sequence is a rainbow subarray, so the answer is 5.
Page 15 of 19
The 2023 ICPC Asia Jinan Regional Contest
2023/12/03
Problem L. Ticket to Ride
Please note the UNUSUAL MEMORY LIMIT of this problem.
Ticket to Ride is a railway-themed German-style board game. In the game, players collect and play train
cards to build railroads across the map. Points are earned based on the length of the built routes, and
whether the player can connect distant cities which are determined by drawing ticket cards.
Photo by @garyjames on BoardGameGeek
Consider a one-dimensional version of the game. There are (n + 1) cities arranged in a row, numbered
from 0 to n from left to right. For each 1 ≤ i ≤ n, you can connect city (i − 1) and city i by placing a
railroad between them.
There are m ticket cards which reward the player for connecting cities. The i-th card can be represented
by three integers li, ri and vi, indicating that if city li and ri are connected through railroads (that is, for
all li < j ≤ ri, there is a railroad placed between city (j − 1) and j), you will gain vi points.
For each 1 ≤ k ≤ n, calculate the maximum points you can gain if you place exactly k railroads. If you
fail to gain any reward then you get 0 points.
Input
There are multiple test cases. The ﬁrst line of the input contains an integer T indicating the number of
test cases. For each test case:
The ﬁrst line contains two integers n and m (1 ≤ n, m ≤ 104) indicating the maximum number of railroads
you can place and the number of ticket cards for rewarding.
For the following m lines, the i-th line contains three integers li, ri and vi (0 ≤ li < ri ≤ n, 1 ≤ vi ≤ 109)
indicating that if city li and ri are connected through railroads, you will gain vi points.
It’s guaranteed that neither the sum of n nor the sum of m of all test cases will exceed 104.
Output
For each test case output one line containing n integers separated by a space, where the i-th integer
indicates the maximum points you can gain if you place exactly i railroads.
Please, DO NOT output extra spaces at the end of each line, or your solution may be considered incorrect!
Page 16 of 19
The 2023 ICPC Asia Jinan Regional Contest
2023/12/03
standard input
standard output
2 3 5 6
0 100 100
Example
2
4 3
0 2 3
3 4 2
0 3 1
3 1
1 3 100
Note
Let (i − 1, i) be a railroad between city (i − 1) and i. For the ﬁrst sample test case:
• If you place 1 railroad, you can place (3, 4), then get the second reward. The answer is 2.
• If you place 2 railroads, you can place (0, 1) and (1, 2), then get the ﬁrst reward. The answer is 3.
• If you place 3 railroads, you can place (0, 1), (1, 2) and (3, 4), then get the ﬁrst and the second
reward. The answer is 3 + 2 = 5.
• If you place all 4 railroads you can get all rewards. The answer is 3 + 2 + 1 = 6.
Page 17 of 19
The 2023 ICPC Asia Jinan Regional Contest
2023/12/03
Problem M. Almost Convex
This is a story about Kevin, a friend of Little Cyan Fish.
Kevin is the chief judge of the International Convex Polygon Championship (ICPC). He proposed a
geometry task for the contest. However, since he is inexperienced in computational geometry, he couldn’t
generate a correct convex polygon for the tests of the task.
Kevin was very saddened by this. His good friend, Little Cyan Fish, consoled him by saying, “Although
the data you generated is not a convex polygon, you can call it an almost-convex polygon!”
Given a set of points S (containing at least 3 points) in a two-dimensional plane, where no two points
coincide and no three points are collinear. Little Cyan Fish calls a polygon P an almost-convex polygon,
if and only if:
• The polygon P is simple, i.e., its vertices are distinct and no two edges of the polygon intersect or
touch, except that consecutive edges touch at their common vertex.
• The vertices of the polygon belong to S, and all points in S are either inside or on the boundary of
the polygon.
Let U be the set consisting of all almost-convex polygons. It can be shown that U is a ﬁnite set and is not
empty. Therefore, there exists a polygon R such that |R| is the minimum among all polygons in U (|R| is
the number of vertices of polygon R).
Kevin and Little Cyan Fish want you to calculate the number of polygons Q ∈ U such that |Q| ≤ |R| + 1.
Input
There is only one test case in each test ﬁle.
The ﬁrst line contains an integer n (3 ≤ n ≤ 2 × 103) indicating the number of points in set S.
For the following n lines, the i-th line contains two integers xi and yi (−106 ≤ xi, yi ≤ 106) indicating a
point (xi, yi) in set S.
It is guaranteed that no two points in S coincide and no three points are collinear.
Output
Output one line containing one integer indicating the number of polygons Q.
Page 18 of 19
The 2023 ICPC Asia Jinan Regional Contest
2023/12/03
Examples
standard input
standard output
7
1 4
4 0
2 3
3 1
3 5
0 0
2 4
5
4 0
0 0
2 1
3 3
3 1
3
0 0
3 0
0 3
Note
9
5
1
For the ﬁrst sample test case, |R| = 4. All polygons Q are shown below.
For the second sample test case, |R| = 3. All polygons Q are shown below.
Page 19 of 19
