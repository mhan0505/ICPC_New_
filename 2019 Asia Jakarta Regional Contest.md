Problem A
Copying Homework
Danang and Darto are classmates. They are given homework to create a permutation of N integers from
1 to N . Danang has completed the homework and created a permutation A of N integers. Darto wants to
copy Danang’s homework, but Danang asks Darto to change it up a bit so it does not look obvious that Darto
copied.
The diﬀerence of two permutations of N integers A and B, denoted by dif f (A, B), is the sum of the absolute
diﬀerence of Ai and Bi for all i. In other words, dif f (A, B) = ΣN
i=1|Ai − Bi|. Darto would like to create a
permutation of N integers that maximizes its diﬀerence with A. Formally, he wants to ﬁnd a permutation of
N integers Bmax such that dif f (A, Bmax) ≥ dif f (A, B(cid:48)) for all permutation of N integers B(cid:48).
Darto needs your help! Since the teacher giving the homework is lenient, any permutation of N integers B
is considered diﬀerent with A if the diﬀerence of A and B is at least N . Therefore, you are allowed to return
any permutation of N integers B such that dif f (A, B) ≥ N .
Of course, you can still return Bmax if you want, since it can be proven that dif f (A, Bmax) ≥ N for any
permutation A and N > 1. This also proves that there exists a solution for any permutation of N integers A.
If there is more than one valid solution, you can output any of them.
Input
Input begins with a line containing an integer: N (2 ≤ N ≤ 100 000) representing the size of Danang’s
permutation. The next line contains N integers: Ai (1 ≤ Ai ≤ N ) representing Danang’s permutation. It is
guaranteed that all elements in A are distinct.
Output
Output in a line N integers (each separated by a single space) representing the permutation of N integers
B such that dif f (A, B) ≥ N . As a reminder, all elements in the permutation must be between 1 to N and
distinct.
Sample Input #1
4
1 3 2 4
Sample Output #1
4 2 3 1
Explanation for the sample input/output #1
With A = [1, 3, 2, 4] and B = [4, 2, 3, 1], dif f (A, B) = |1 − 4| + |3 − 2| + |2 − 3| + |4 − 1| = 3 + 1 + 1 + 3 = 8.
Since 8 ≥ 4, [4, 2, 3, 1] is one of the valid output for this sample.
The 2019 ICPC Asia Jakarta Regional Contest
Problem A. Copying Homework
Sample Input #2
2
2 1
Sample Output #2
1 2
The 2019 ICPC Asia Jakarta Regional Contest
Problem A. Copying Homework
Problem B
Cleaning Robots
The new ICPC town has N junctions (numbered from 1 to N ) which are connected by N − 1 roads.
It is
possible from one junction to go to any other junctions by going through one or more roads. To make sure
all the junctions are well-maintained, the government environment agency is planning to deploy their newest
advanced cleaning robots. In addition to its cleaning ability, each robot is also equipped with a movement
ability such that it can move from one junction to any other junctions connected by roads. However, as
you might have guessed, such robots are not cheap. Therefore, the agency is considering the following
deployment plan.
Let Tk be the set of junctions which should be cleaned by the kth robot (also known as, the robot’s task),
and |Tk| ≥ 1 be the number of junctions in Tk. The junctions in Tk form a path, i.e. there exists a sequence
of v1, v2, . . . , v|Tk| where vi ∈ Tk and vi (cid:54)= vj for all i (cid:54)= j such that each adjacent junction in this sequence
is connected by a road. The union of T for all robots is equal to the set of all junctions in ICPC town. On the
other hand, no two robots share a common junction, i.e. Ti ∩ Tj = ∅ if i (cid:54)= j.
To avoid complaints from citizens for an ineﬃcient operation, the deployment plan should be irreducible; in
other words, there should be no two robots, i and j, such that Ti ∪ Tj forms a (longer) path. Note that the
agency does not care whether the number of robots being used is minimized as long as all the tasks are
irreducible.
Your task in this problem is to count the number of feasible deployment plan given the town’s layout. A plan
is feasible if and only if it satisﬁes all the above-mentioned requirements.
For example, let N = 6 and the roads are {(1, 3), (2, 3), (3, 4), (4, 5), (4, 6)}. There are 5 feasible deployment
plans as shown in the following ﬁgure.
• The ﬁrst plan uses 2 robots (labeled as A and B in the ﬁgure) to clean {1, 2, 3} and {4, 5, 6}.
• The second plan uses 3 robots (labeled as A, B, and C in the ﬁgure) to clean {1, 3, 4, 6}, {2}, and {5}.
• The third plan uses 3 robots to clean {1, 3, 4, 5}, {2}, and {6}.
• The fourth plan uses 3 robots to clean {1}, {2, 3, 4, 6}, and {5}.
• The ﬁfth plan uses 3 robots to clean {1}, {2, 3, 4, 5}, and {6}.
The 2019 ICPC Asia Jakarta Regional Contest
Problem B. Cleaning Robots
No other plans are feasible in this case. For example, the plan {{1, 3}, {2}, {4, 5, 6}} is not feasible as the
task {1, 3} and {2} can be combined into a longer path {1, 3, 2}. The plan {{1, 2, 3, 4}, {5}, {6}} is also not
feasible as {1, 2, 3, 4} is not a path.
Input
Input begins with a line containing an integer: N (1 ≤ N ≤ 100 000) representing the number of junctions.
The next N − 1 lines each contains two integers: ui vi (1 ≤ ui < vi ≤ N ) representing a road connecting
junction ui and junction vi. It is guaranteed that it is possible from one junction to go to any other junctions
by going through one or more roads.
Output
Output in a line an integer representing the number of feasible deployment plans. As this output can be
large, you need to modulo the output by 1 000 000 007.
Sample Input #1
6
1 3
2 3
3 4
4 5
4 6
Sample Output #1
5
Explanation for the sample input/output #1
This is the example from the problem description.
Sample Input #2
5
1 2
2 3
2 4
4 5
Sample Output #2
3
The 2019 ICPC Asia Jakarta Regional Contest
Problem B. Cleaning Robots
Problem C
Even Path
Pathﬁnding is a task of ﬁnding a route between two points. It often appears in many problems. For example,
in a GPS navigation software where a driver can query for a suggested route, or in a robot motion planning
where it should ﬁnd a valid sequence of movements to do some tasks, or in a simple maze solver where it
should ﬁnd a valid path from one point to another point. This problem is related to solving a maze.
The maze considered in this problem is in the form of a matrix of integers A of N × N . The value of each
cell is generated from a given array R and C of N integers each. Speciﬁcally, the value on the ith row and
jth column, cell (i, j), is equal to Ri + Cj. Note that all indexes in this problem are from 1 to N .
A path in this maze is deﬁned as a sequence of cells (r1, c1), (r2, c2), . . . , (rk, ck) such that |ri − ri+1| + |ci −
ci+1| = 1 for all 1 ≤ i < k. In other words, each adjacent cell diﬀers only by 1 row or only by 1 column. An
even path in this maze is deﬁned as a path in which all the cells in the path contain only even numbers.
Given a tuple (cid:104)ra, ca, rb, cb(cid:105) as a query, your task is to determine whether there exists an even path from cell
(ra, ca) to cell (rb, cb). To simplify the problem, it is guaranteed that both cell (ra, ca) and cell (rb, cb) contain
even numbers.
For example, let N = 5, R = {6, 2, 7, 8, 3}, and C = {3, 4, 8, 5, 1}. The following ﬁgure depicts the matrix A
of 5 × 5 which is generated from the given array R and C.
+ 3
4
8
5
6
2
7
8
3
9
5
10 14 11
6
10
7
10 11 15 12
11 12 16 13
6
7
11
8
1
7
3
8
9
4
Let us consider several queries:
• (cid:104)2, 2, 1, 3(cid:105): There is an even path from cell (2, 2) to cell (1, 3), e.g., (2, 2), (2, 3), (1, 3). Of course,
(2, 2), (1, 2), (1, 3) is also a valid even path.
• (cid:104)4, 2, 4, 3(cid:105): There is an even path from cell (4, 2) to cell (4, 3), namely (4, 2), (4, 3).
• (cid:104)5, 1, 3, 4(cid:105): There is no even path from cell (5, 1) to cell (3, 4). Observe that the only two neighboring
cells of (5, 1) are cell (5, 2) and cell (4, 1), and both of them contain odd numbers (7 and 11, respec-
tively), thus, there cannot be any even path originating from cell (5, 1).
The 2019 ICPC Asia Jakarta Regional Contest
Problem C. Even Path
Input
Input begins with a line containing two integers: N Q (2 ≤ N ≤ 100 000; 1 ≤ Q ≤ 100 000) representing the
size of the maze and the number of queries, respectively. The next line contains N integers: Ri (0 ≤ Ri ≤
106) representing the array R. The next line contains N integers: Ci (0 ≤ Ci ≤ 106) representing the array
C. The next Q lines each contains four integers: ra ca rb cb (1 ≤ ra, ca, rb, cb ≤ N ) representing a query of
(cid:104)ra, ca, rb, cb(cid:105). It is guaranteed that (ra, ca) and (rb, cb) are two diﬀerent cells in the maze and both of them
contain even numbers.
Output
For each query in the same order as input, output in a line a string “YES” (without quotes) or “NO” (without
quotes) whether there exists an even path from cell (ra, ca) to cell (rb, cb).
Sample Input #1
5 3
6 2 7 8 3
3 4 8 5 1
2 2 1 3
4 2 4 3
5 1 3 4
Sample Output #1
YES
YES
NO
Explanation for the sample input/output #1
This is the example from the problem description.
Sample Input #2
3 2
30 40 49
15 20 25
2 2 3 3
1 2 2 2
Sample Output #2
NO
YES
The 2019 ICPC Asia Jakarta Regional Contest
Problem C. Even Path
Problem D
Find String in a Grid
You have a grid G containing R rows (numbered from 1 to R, top to bottom) and C columns (numbered from
1 to C, left to right) of uppercase characters. The character in the rth row and the cth column is denoted by
Gr,c. You also have Q strings containing uppercase characters. For each of the string, you want to ﬁnd the
number of occurrences of the string in the grid.
An occurrence of string S in the grid is counted if S can be constructed by starting at one of the cells in the
grid, going right 0 or more times, and then going down 0 or more times. Two occurrences are diﬀerent if the
set of cells used to construct the string is diﬀerent. Formally, for each string S, you would like to count the
number of tuples (cid:104)r, c, ∆r, ∆c(cid:105) such that:
• 1 ≤ r ≤ R and r ≤ r + ∆r ≤ R
• 1 ≤ c ≤ C and c ≤ c + ∆c ≤ C
• S = Gr,cGr,c+1 . . . Gr,c+∆cGr+1,c+∆c . . . Gr+∆r,c+∆c
Input
Input begins with a line containing three integers: R C Q (1 ≤ R, C ≤ 500; 1 ≤ Q ≤ 200 000) representing
the size of the grid and the number of strings, respectively. The next R lines each contains C uppercase
characters representing the grid. The cth character on the rth line is Gr,c. The next Q lines each contains
a string S containing uppercase characters. The length of this string is a positive integer not more than
200 000. The sum of the length of all Q strings combined is not more than 200 000.
Output
For each query in the same order as input, output in a line an integer representing the number of occurrences
of the string in the grid.
Sample Input #1
3 3 5
ABC
BCD
DAB
ABC
BC
BD
AC
A
The 2019 ICPC Asia Jakarta Regional Contest
Problem D. Find String in a Grid
Sample Output #1
2
3
1
0
2
Explanation for the sample input/output #1
• There are 2 occurrences of “ABC”, represented by the tuples (cid:104)1, 1, 1, 1(cid:105) and (cid:104)1, 1, 0, 2(cid:105).
• There are 3 occurrences of “BC”, represented by the tuples (cid:104)1, 2, 0, 1(cid:105), (cid:104)1, 2, 1, 0(cid:105), and (cid:104)2, 1, 0, 1(cid:105).
• There is 1 occurrence of “BD”, represented by the tuple (cid:104)2, 1, 1, 0(cid:105).
• There is no occurrence of “AC”.
• There are 2 occurrences of “A”, represented by the tuples (cid:104)1, 1, 0, 0(cid:105) and (cid:104)3, 2, 0, 0(cid:105).
Sample Input #2
2 3 3
AAA
AAA
A
AAA
AAAAA
Sample Output #2
6
4
0
The 2019 ICPC Asia Jakarta Regional Contest
Problem D. Find String in a Grid
Problem E
Songwriter
Andi is a mathematician, a computer scientist, and a songwriter. After spending so much time writing songs,
he ﬁnally writes a catchy melody that he thought as his best creation. However, the singer who will sing the
song/melody has a unique vocal range, thus, an adjustment may be needed.
A melody is deﬁned as a sequence of N notes which are represented by integers. Let A be the original
melody written by Andi. Andi needs to adjust A into a new melody B such that for every i where 1 ≤ i < N :
• If Ai < Ai+1, then Bi < Bi+1.
• If Ai = Ai+1, then Bi = Bi+1.
• If Ai > Ai+1, then Bi > Bi+1.
• |Bi − Bi+1| ≤ K, i.e. the diﬀerence between two successive notes is no larger than K.
Moreover, the singer also requires that all notes are within her vocal range, i.e. L ≤ Bi ≤ R for all 1 ≤ i ≤ N .
Help Andi to determine whether such B exists, and ﬁnd the lexicographically smallest B if it exists. A melody
X is lexicographically smaller than melody Y if and only if there exists j (1 ≤ j ≤ N ) such that Xi = Yi for
all i < j and Xj < Yj.
For example, consider a melody A = {1, 3, 5, 6, 7, 8, 9, 10, 3, 7, 8, 9, 10, 11, 12, 12} as shown in the following
ﬁgure. The diagonal arrow up in the ﬁgure implies that Ai < Ai+1, the straight right arrow implies that
Ai = Ai+1, and the diagonal arrow down implies that Ai > Ai+1.
Supposed we want to make a new melody with L = 1, R = 8, and K = 6. The new melody B =
{1, 2, 3, 4, 5, 6, 7, 8, 2, 3, 4, 5, 6, 7, 8, 8} as shown in the ﬁgure satisﬁes all the requirements, and it is the lexico-
graphically smallest possible.
The 2019 ICPC Asia Jakarta Regional Contest
Problem E. Songwriter
Input
Input begins with a line containing four integers: N L R K (1 ≤ N ≤ 100 000; 1 ≤ L ≤ R ≤ 109; 1 ≤ K ≤ 109)
representing the number of notes in the melody, the vocal range (L and R), and the maximum diﬀerence
between two successive notes in the new melody, respectively. The next line contains N integers: Ai
(1 ≤ Ai ≤ 109) representing the original melody.
Output
Output in a line N integers (each separated by a single space) representing the lexicographically smallest
melody satisfying all the requirements, or output -1 if there is no melody satisfying all the requirements.
Note that it might be possible that the lexicographically smallest melody which satisﬁes all the requirements
to be the same as the original melody.
Sample Input #1
16 1 8 6
1 3 5 6 7 8 9 10 3 7 8 9 10 11 12 12
Sample Output #1
1 2 3 4 5 6 7 8 2 3 4 5 6 7 8 8
Explanation for the sample input/output #1
This is the example from the problem description.
Sample Input #2
16 1 8 6
1 3 5 6 7 8 9 10 3 7 8 9 10 11 12 13
Sample Output #2
-1
Sample Input #3
16 1 10 10
1 3 5 6 7 8 9 10 3 7 8 9 1 11 12 13
Sample Output #3
1 2 3 4 5 6 7 8 1 2 3 4 1 2 3 4
The 2019 ICPC Asia Jakarta Regional Contest
Problem E. Songwriter
Problem F
Regular Forestation
A forestation is an act of planting a bunch of trees to grow a forest, usually to replace a forest that had been
cut down. Strangely enough, graph theorists have another idea on how to make a forest, i.e. by cutting
down a tree!
A tree is a graph of N nodes connected by N − 1 edges. Let u be a node in a tree U which degree is at
least 2 (i.e. directly connected to at least 2 other nodes in U ). If we remove u from U , then we will get two or
more disconnected (smaller) trees, or also known as forest by graph theorists. In this problem, we are going
to investigate a special forestation of a tree done by graph theorists.
Let V (S) be the set of nodes in a tree S and V (T ) be the set of nodes in a tree T . Tree S and tree T are
identical if there exists a bijection f : V (S) → V (T ) such that for all pairs of nodes (si, sj) in V (S), si and
sj is connected by an edge in S if and only if node f (si) and f (sj) is connected by an edge in T . Note that
f (s) = t implies node s in S corresponds to node t in T .
We call a node u in a tree U as a good cutting point if and only if the removal of u from U causes two or
more disconnected trees, and all those disconnected trees are pairwise identical.
Given a tree U , your task is to determine whether there exists a good cutting point in U . If there is such a
node, then you should output the maximum number of disconnected trees that can be obtained by removing
exactly one good cutting point.
For example, consider the following tree of 13 nodes.
There is exactly one good cutting point in this tree, i.e. node 4. Observe that by removing node 4, we will
get three identical trees (in this case, line graphs), i.e. {5, 1, 7, 13}, {8, 2, 11, 6}, and {3, 12, 9, 10}, which are
denoted by A, B, and C respectively in the ﬁgure.
• The bijection function between A and B: f (5) = 8, f (1) = 2, f (7) = 11, and f (13) = 6.
• The bijection function between A and C: f (5) = 3, f (1) = 12, f (7) = 9, and f (13) = 10.
• The bijection function between B and C: f (8) = 3, f (2) = 12, f (11) = 9, and f (6) = 10.
Of course, there exists other bijection functions for those trees.
The 2019 ICPC Asia Jakarta Regional Contest
Problem F. Regular Forestation
Input
Input begins with a line containting an integer: N (3 ≤ N ≤ 4000) representing the number of nodes in the
given tree. The next N − 1 lines each contains two integers: ai bi (1 ≤ ai < bi ≤ N ) representing an edge
(ai, bi) in the given tree. It is guaranteed that any two nodes in the given tree are connected to each other
by a sequence of edges.
Output
Output in a line an integer representing the maximum number of disconnected trees that can be obtained
by removing exactly one good cutting point, or output -1 if there is no such good cutting point.
Sample Input #1
13
1 5
1 7
2 4
2 8
2 11
3 12
4 7
4 12
6 11
7 13
9 10
9 12
Sample Output #1
3
Explanation for the sample input/output #1
This is the example from the problem description.
Sample Input #2
6
1 2
1 3
2 4
3 5
3 6
Sample Output #2
-1
The 2019 ICPC Asia Jakarta Regional Contest
Problem F. Regular Forestation
Problem G
Performance Review
Randall is a software engineer at a company with N employees. Every year, the company re-evaluates its
employees. At the end of every year, the company replaces its several worst-performing employees and
replaces with the same number of new employees, so that the company keeps having N employees. Each
person has a constant performance and can be represented by an integer (higher integer means better
performance), and no two people have the same performance.
The performance of the initial employees are represented by an array of integers A = [A1, A2, . . . , AN ] where
Ai is the performance of the ith employee. Randall is employee 1, so his performance is A1. We will consider
the ﬁrst M years. At the end of the ith year, the company replaces its Ri worst-performing employees and
replaces with Ri new employees. The performance of these new employees are represented by an array of
integers Bi = [(Bi)1, (Bi)2, . . . , (Bi)Ri] where (Bi)j is the performance of the jth new employee.
He will consider Q scenarios. On the ith scenario, he will change the value of (BXi)Yi to Zi. For each
scenario, Randall is wondering whether he will still be in the company after M years. Note that the changes
in each scenario are kept for the subsequent scenarios.
Input
Input begins with a line containing three integers: N M Q (2 ≤ N ≤ 100 000; 1 ≤ M, Q ≤ 100 000) rep-
resenting the number of employees, the number of years to be considered, and the number of scenarios,
respectively. The next line contains N integers: Ai (0 ≤ Ai ≤ 109) representing the performance of the initial
employees. The next M lines each contains several integers: Ri (Bi)1, (Bi)2, · · · , (Bi)Ri (1 ≤ Ri < N ;
0 ≤ (Bi)j ≤ 109) representing the number of employees replaced and the performance of the new employ-
ees, respectively. It is guaranteed that the sum of Ri does not exceed 106. The next Q lines each contains
three integers: Xi Yi Zi (1 ≤ Xi ≤ M ; 1 ≤ Yi ≤ R(Xi); 0 ≤ Zi ≤ 109) representing a scenario.
It is
guaranteed that all integers in all Ai, (Bi)j, and Zi (combined together) are distinct.
Output
For each scenario in the same order as input, output in a line an integer 0 if Randall will not be in the company
after M years, or 1 if Randall will still be in the company after M years.
Sample Input #1
5 3 3
50 40 30 20 10
4 1 2 3 100
1 4
2 6 7
1 3 300
2 1 400
2 1 5
The 2019 ICPC Asia Jakarta Regional Contest
Problem G. Performance Review
Sample Output #1
1
0
1
Explanation for the sample input/output #1
Randall performance is represented by 50. For the ﬁrst scenario, the value of (B1)3 is updated to 300, causes
the following:
• Initially, the performance of the employees is [50, 40, 30, 20, 10].
• At the end of the ﬁrst year, 4 worst-performing employees are replaced by employees with performance
[300, 100, 2, 1]. Therefore, the performance of the employees is [300, 100, 50, 2, 1].
• At the end of the second year, the performance of the employees is [300, 100, 50, 4, 2].
• At the end of the third year, the performance of the employees is [300, 100, 50, 7, 6].
Therefore, Randall will still be in the company after 3 years.
For the second scenario, the value of (B2)1 is updated to 400, causes the following:
• Initially, the performance of the employees is [50, 40, 30, 20, 10].
• At the end of the ﬁrst year, the performance of the employees is [300, 100, 50, 2, 1]. Recall that the
change in the ﬁrst scenario is kept for this scenario as well.
• At the end of the second year, the performance of the employees is [400, 300, 100, 50, 2].
• At the end of the third year, the performance of the employees is [400, 300, 100, 7, 6].
Therefore, Randall will not be in the company after 3 years.
The 2019 ICPC Asia Jakarta Regional Contest
Problem G. Performance Review
Problem H
Twin Buildings
As you might already know, space has always been a problem in ICPC Jakarta. To cope with this, ICPC
Jakarta is planning to build two new buildings. These buildings should have a shape of a rectangle of the
same size. Now, their problem is to ﬁnd land to build the buildings.
There are N lands available for sale. The ith land has a rectangular shape of size Li × Wi. For a good feng
shui, the building’s side should be parallel to the land’s sides.
One way is to build the two buildings on two diﬀerent lands, one on each land (not necessarily with the same
orientation). A building of size A × B can be build on the ith land if and only if at least one of the following
is satisﬁed:
• A ≤ Li and B ≤ Wi, or
• A ≤ Wi and B ≤ Li.
Alternatively, it is also possible to build two buildings of A × B on the ith land with the same orientation.
Formally, it is possible to build two buildings of A × B on the ith land if and only if at least one of the following
is satisﬁed:
• A × 2 ≤ Li and B ≤ Wi, or
• A × 2 ≤ Wi and B ≤ Li, or
• A ≤ Li and B × 2 ≤ Wi, or
• A ≤ Wi and B × 2 ≤ Li.
Your task in this problem is to help ICPC Jakarta to ﬁgure out the largest possible buildings they can build
given N available lands. Note that ICPC Jakarta has to build two buildings of A × B; output the largest
possible for A × B.
Input
Input begins with a line containing an integer: N (1 ≤ N ≤ 100 000) representing the number of available
lands. The next N lines each contains two integers: Li Wi (1 ≤ Li, Wi ≤ 109) representing the size of the
land.
Output
Output in a line a number representing the largest building that ICPC Jakarta can build with exactly one
decimal point (see sample input/output for clarity).
The 2019 ICPC Asia Jakarta Regional Contest
Problem H. Twin Buildings
Sample Input #1
2
5 5
3 4
Sample Output #1
12.5
Explanation for the sample input/output #1
Two buildings of 2.5 × 5 can be built both on the ﬁrst land.
Sample Input #2
2
2 5
4 3
Sample Output #2
8.0
Explanation for the sample input/output #2
Two buildings of 2 × 4 can be built each on the ﬁrst and second lands.
Sample Input #3
3
10 1
9 8
7 6
Sample Output #3
42.0
Explanation for the sample input/output #3
Two buildings of 7 × 6 can be built each on the second and third lands.
The 2019 ICPC Asia Jakarta Regional Contest
Problem H. Twin Buildings
Problem I
Mission Possible
Allen, a government secret service, has been assigned to inﬁltrate a maﬁa secret base to uncover crucial
information regarding the maﬁa’s operations.
The secret base is a rectangular bounded by (xL, yL), (xL, yR), (xR, yL), and (xR, yR) in a Cartesian coor-
dinate system where xL < xR and yL < yR. There are N sensors placed inside the secret base. The ith
sensor is located at (xi, yi) and has an eﬀective sensing radius of ri which can detect any person who is
strictly within the radius of ri from (xi, yi). In other words, the ith sensor can detect a person at location
(xa, ya) if and only if the Euclidean distance of (xi, yi) and (xa, ya) is strictly less than ri. It is also known
that the Euclidean distance of any two sensors i and j is strictly larger than ri + rj. Note that the Euclidean
distance of two points, (xa, ya) and (xb, yb), is (cid:112)|xa − xb|2 + |ya − yb|2.
Allen begins his inﬁltration mission at location (xs, ys), and his target is located at (xt, yt). Allen has the
power to run extremely fast in a straight line while he needs to spend extra time to change his running
trajectory (to adjust his footing). Although he is a fast runner, he still needs to make sure that none of the
sensors detect him while he is running, i.e. there is no point in his running trajectory which is strictly within
a sensor eﬀective sensing radius.
Let P = {(xp1, yp1 ), . . . , (xp|P |, yp|P |)} be the set of locations where Allen changes his running trajectory, thus,
Allen’s running trajectory with P is (xs, ys) → (xp1, yp1) → · · · → (xp|P | , yp|P | ) → (xt, yt) where (xa, ya) →
(xb, yb) implies that Allen is running from (xa, ya) to (xb, yb) in a straight line. The set P is feasible if and
only if with P , Allen is not detected by any sensor and is not running out of the secret base (although, Allen
is allowed to run along the secret base perimeter). Note that xp and yp, (xp, yp) ∈ P , are not necessarily
integers; they can be real numbers.
Your task in this problem is to ﬁnd any one feasible P which contains no more than 1000 points.
Input
Input begins with a line containing ﬁve integers: N xL yL xR yR (0 ≤ N ≤ 50; 0 ≤ xL < xR ≤ 1000;
0 ≤ yL < yR ≤ 1000) representing the number of sensors and the secret base (xL, yL, xR, yR), respectively.
The next line contains two integers: xs ys (xL < xs < xR; yL < ys < yR) representing Allen’s initial
location. The next line contains two integers: xt yt (xL < xt < xR; yL < yt < yR) representing Allen’s target
location. It is guaranteed that xs (cid:54)= xt or ys (cid:54)= yt. The next N lines each contains three integers: xi yi ri
(xL < xi − ri < xi + ri < xR; yL < yi − ri < yi + ri < yR; 1 ≤ ri ≤ 1000) representing a sensor at location
(xi, yi) with an eﬀective sensing radius of ri. It is guaranteed that the Euclidean distance of any two sensors
i and j is larger than ri + rj. It is also guaranteed that the Euclidean distance of (xs, ys) and (xt, yt) to any
sensor i is larger than ri.
Output
Output in a line an integer representing the size of a feasible P . The next |P | lines each contains two real
numbers (separated by a single space); the jth line contains xj yj representing the jth point in P . You may
output any feasible P with no more than 1000 points.
The 2019 ICPC Asia Jakarta Regional Contest
Problem I. Mission Possible
Due to the nature of the output (ﬂoating point), let us deﬁne an epsilon (cid:15) to be 10−6 to verify the output.
Consider Q1 = (xs, ys), Qj+1 = Pj for all 1 ≤ j ≤ |P |, and Q|P |+2 = (xt, yt). Then, P is considered correct
if and only if P contains no more than 1000 points and all of the following are satisﬁed:
• xL − (cid:15) ≤ xpk ≤ xR + (cid:15) and yL − (cid:15) ≤ ypk ≤ yR + (cid:15) for all 1 ≤ k ≤ |P | (Allen is not running out of the
secret base).
• For all 1 ≤ k < |Q|, let Sk be the line segment connecting Qk and Qk+1 (Allen is running in straight line).
For all 1 ≤ i ≤ N , let (xk,i, yk,i) be the point along Sk that is the closest to the ith sensor’s location,
(xi, yi). Let dk,i be the Euclidean distance between (xk,i, yk,i) and (xi, yi). Then, the constraint ri ≤
dk,i + (cid:15) should be satisﬁed (Allen is not detected by any sensor).
• All points in Q are distinct. Two points, (xa, ya) and (xb, yb), are considered distinct if and only if
|xa − xb| > (cid:15) or |ya − yb| > (cid:15).
Sample Input #1
3 2 2 50 26
4 14
48 14
15 13 7
36 16 6
46 18 3
Sample Output #1
2
13.25 23.1234567
36.591003 7.1
Explanation for the sample input/output #1
Sample Input #2
1 0 0 1000 1000
100 501
900 501
500 251 250
Sample Output #2
0
The ﬁgure above shows the P from the sample output. Note that there exists a feasible P with only one
point in this sample, although you are not required to ﬁnd such P .
The 2019 ICPC Asia Jakarta Regional Contest
Problem I. Mission Possible
Problem J
Tiling Terrace
Talia has just bought an abandoned house in the outskirt of Jakarta. The house has a nice and long yard
which can be represented as a one-dimensional grid containing 1 × N cells. To beautify the house, Talia is
going to build a terrace on the yard by tiling the cells. Each cell on the yard contains either soil (represented
by the character ‘.’) or rock (represented by the character ‘#’), and there are at most 50 cells containing
rocks.
Being a superstitious person, Talia wants to tile the terrace with mystical tiles that have the power to repel
ghosts. There are three types of mystical tiles:
• Type-1: Covers 1 × 1 cell and can only be placed on a soil cell (“.”).
• Type-2: Covers 1 × 2 cells and can only be placed on two consecutive soil cells (“..”).
• Type-3: Covers 1 × 3 cells and can only be placed on consecutive soil-rock-soil cells (“.#.”).
Each tile of Type-1, Type-2, and Type-3 has the power to repel G1, G2, and G3 ghosts per day, respectively.
There are also some mystical rules which must be followed for the power to be eﬀective:
• There should be no overlapping tiles, i.e. each cell is covered by at most one tile.
• There should be at most K tiles of Type-1, while there are no limitations for tiles of Type-2 and Type-3.
Talia is scared of ghosts, thus, the terrace (which is tiled by mystical tiles) should be able to repel as many
ghosts as possible. Help Talia to ﬁnd the maximum number of ghosts that can be repelled per day by the
terrace. Note that Talia does not need to tile all the cells on the yard as long as the number of ghosts that
can be repelled by the terrace is maximum.
Input
Input begins with a line containing ﬁve integers: N K G1 G2 G3 (1 ≤ N ≤ 100 000; 0 ≤ K ≤ N ; 0 ≤
G1, G2, G3 ≤ 1000) representing the number of cells, the maximum number of tiles of Type-1, the number
of ghosts repelled per day by a tile of Type-1, the number of ghosts repelled per day by a tile of Type-2,
and the number of ghosts repelled by a tile of Type-3, respectively. The next line contains a string of N
characters representing the yard. Each character in the string is either ‘.’ which represents a soil cell or ‘#’
which represents a rock cell. There are at most 50 rock cells.
Output
Output in a line an integer representing the maximum number of ghosts that can be repelled per day.
Sample Input #1
6 4 10 25 40
..#...
The 2019 ICPC Asia Jakarta Regional Contest
Problem J. Tiling Terrace
Sample Output #1
75
Explanation for the sample input/output #1
Let “A” be a tile of Type-1, “BB” be a tile of Type-2, and “CCC” be a tile of Type-3. The tiling “ACCCBB” in this
case produces the maximum number of ghosts that can be repelled, i.e. 10 + 40 + 25 = 75
Sample Input #2
6 4 10 100 40
..#...
Sample Output #2
210
Explanation for the sample input/output #2
This sample input has the same yard with the previous sample input, but each tile of Type-2 can repel
more ghosts per day. The tiling “BB#BBA” or “BB#ABB” produces the maximum number of ghosts that can be
repelled, i.e. 100 + 100 + 10 = 210. Observe that the third cell is left untiled.
Sample Input #3
7 2 30 10 100
..#...#
Sample Output #3
160
Explanation for the sample input/output #3
The tiling “ACCCA.#”, “ACCC.A#”, or “.CCCAA#” produces the maximum number of ghosts that can be repelled,
i.e. 30 + 100 + 30 = 160. Observe that there is no way to tile the last cell.
The 2019 ICPC Asia Jakarta Regional Contest
Problem J. Tiling Terrace
Problem K
Addition Robot
Adding two numbers several times is a time-consuming task, so you want to build a robot. The robot should
have a string S = S1S2 . . . SN of N characters on its memory that represents addition instructions. Each
character of the string, Si, is either ‘A’ or ‘B’.
You want to be able to give Q commands to the robot, each command is either of the following types:
• 1 L R. The robot should toggle all the characters of Si where L ≤ i ≤ R. Toggling a character means
changing it to ‘A’ if it was previously ‘B’, or changing it to ‘B’ if it was previously ‘A’.
• 2 L R A B. The robot should call f (L, R, A, B) and return two integers as deﬁned in the following
pseudocode:
function f (L, R, A, B):
FOR i from L to R
if S[i] = ’A ’
A = A + B
else
B = A + B
return (A, B )
You want to implement the robot’s expected behavior.
Input
Input begins with a line containing two integers: N Q (1 ≤ N, Q ≤ 100 000) representing the number of
characters in the robot’s memory and the number of commands, respectively. The next line contains a
string S containing N characters (each either ‘A’ or ‘B’) representing the initial string in the robot’s memory.
The next Q lines each contains a command of the following types.
• 1 L R (1 ≤ L ≤ R ≤ N )
• 2 L R A B (1 ≤ L ≤ R ≤ N ; 0 ≤ A, B ≤ 109)
There is at least one command of the second type.
Output
For each command of the second type in the same order as input, output in a line two integers (separated
by a single space), the value of A and B returned by f (L, R, A, B), respectively. As this output can be large,
you need to modulo the output by 1 000 000 007.
The 2019 ICPC Asia Jakarta Regional Contest
Problem K. Addition Robot
Sample Input #1
5 3
ABAAA
2 1 5 1 1
1 3 5
2 2 5 0 1000000000
Sample Output #1
11 3
0 1000000000
Explanation for the sample input/output #1
For the ﬁrst command, calling f (L, R, A, B) causes the following:
• Initially, A = 1 and B = 1.
• At the end of i = 1, A = 2 and B = 1.
• At the end of i = 2, A = 2 and B = 3.
• At the end of i = 3, A = 5 and B = 3.
• At the end of i = 4, A = 8 and B = 3.
• At the end of i = 5, A = 11 and B = 3.
Therefore, f (L, R, A, B) will return (11, 3).
For the second command, string S will be updated to “ABBBB”.
For the third command, the value of A will always be 0 and the value of B will always be 1 000 000 000.
Therefore, f (L, R, A, B) will return (0, 1 000 000 000).
The 2019 ICPC Asia Jakarta Regional Contest
Problem K. Addition Robot
Problem L
Road Construction
There are N cities in the country of Numbata, numbered from 1 to N . Currently, there is no road connecting
them. Therefore, each of these N cities proposes a road candidate to be constructed.
City i likes to connect with city Ai, so city i proposes to add a direct bidirectional road connecting city i and
city Ai. It is guaranteed that no two cities like to connect with each other. In other words, there is no pair
of integers i and j where Ai = j and Aj = i. It is also guaranteed that any pair of cities are connected by
a sequence of road proposals. In other words, if all proposed roads are constructed, then any pair of cities
are connected by a sequence of constructed road.
City i also prefers the road to be constructed using a speciﬁc material. Each material can be represented by
an integer (for example, 0 for asphalt, 1 for wood, etc.). The material that can be used for the road connecting
city i and city Ai is represented by an array Bi containing Mi integers: [(Bi)1, (Bi)2, . . . , (Bi)Mi]. This means
that the road connecting city i and city Ai can be constructed with either of the material in Bi.
There are K workers to construct the roads. Each worker is only familiar with one material, thus can only
construct a road with a speciﬁc material. In particular, the ith worker can only construct a road with material
Ci. Each worker can only construct at most one road. You want to assign each worker to construct a road
such that any pair of cities are connected by a sequence of constructed road.
Input
Input begins with a line containing two integers: N K (3 ≤ N ≤ 2000; 1 ≤ K ≤ 2000) representing the
number of cities and the number of workers, respectively. The next N lines each contains several integers:
Ai Mi (Bi)1, (Bi)2, · · · , (Bi)Mi (1 ≤ Ai ≤ N ; Ai (cid:54)= i; 1 ≤ Mi ≤ 10 000; 0 ≤ (Bi)1 < (Bi)2 < · · · < (Bi)Mi ≤
109) representing the bidirectional road that city i likes to construct. It is guaranteed that the sum of Mi does
not exceed 10 000. It is also guaranteed that no two cities like to connect with each other and any pair of
cities are connected by a sequence of road proposals. The next line contains K integers: Ci (0 ≤ Ci ≤ 109)
representing the material that is familiarized by the workers.
Output
If it is not possible to assign each worker to construct a road such that any pair of cities are connected by a
sequence of constructed road, simply output -1 in a line. Otherwise, for each worker in the same order as
input, output in a line two integers (separated by a single space): u and v in any order. This means that the
worker constructs a direct bidirectional road connecting city u and v. If the worker does not construct any
road, output “0 0” (without quotes) instead. Each pair of cities can only be assigned to at most one worker.
You may output any assignment as long as any pair of cities are connected by a sequence of constructed
road.
The 2019 ICPC Asia Jakarta Regional Contest
Problem L. Road Construction
Sample Input #1
4 5
2 2 1 2
3 2 2 3
4 2 3 4
2 2 4 5
1 2 3 4 5
Sample Output #1
1 2
2 3
3 4
0 0
4 2
Explanation for the sample input/output #1
We can assign the workers to construct the following roads:
• The ﬁrst worker constructs a road connecting city 1 and city 2.
• The second worker constructs a road connecting city 2 and city 3.
• The third worker constructs a road connecting city 3 and city 4.
• The fourth worker does not construct any road.
• The ﬁfth worker constructs a road connecting city 4 and city 2.
Therefore, any pair of cities are now connected by a sequence of constructed road.
Sample Input #2
4 5
2 2 10 20
3 2 2 3
4 2 3 4
2 2 4 5
1 2 3 4 5
Sample Output #2
-1
Explanation for the sample input/output #2
There is no worker that can construct a road connecting city 1, thus city 1 is certainly isolated.
The 2019 ICPC Asia Jakarta Regional Contest
Problem L. Road Construction
