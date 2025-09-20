The 2nd Universal Cup
Stage 14: Southeastern Europe
December 16-17, 2023
This problem set should contain 13 problems on 17 numbered pages.
Based on
International Collegiate Programming Contest (ICPC)
Southeastern Europe Regional Contest (SEERC)
1
UniCupThe 2nd Universal Cup
Stage 14: Southeastern Europe, Dec 16-17, 2023
Problem A. AND-OR closure
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
256 megabytes
Given a set A of n non-negative integers, we deﬁne its AND-OR closure as the B with smallest size
such that:
• A ⊆ B
• If x, y ∈ B, then (x AND y) ∈ B
• If x, y ∈ B, then (x OR y) ∈ B
Find the size of the AND-OR closure of A.
Here AND denotes the bitwise AND operation, and OR denotes the bitwise OR operation.
Input
The ﬁrst line of the input contains a single integer n (1 ≤ n ≤ 2 · 105) — the size of the set A.
The second line contains n distinct integers a1, a2, . . . , an (0 ≤ ai < 240) — which represent the elements
of A.
Output
Print the size of the AND-OR closure of A.
Examples
4
0 1 3 5
5
0 1 2 3 4
Note
standard input
standard output
5
8
In the ﬁrst sample, the AND-OR closure of A is {0, 1, 3, 5, 7}.
In the second sample, the AND-OR closure of A is {0, 1, 2, 3, 4, 5, 6, 7}.
Page 2 of 17
UniCupThe 2nd Universal Cup
Stage 14: Southeastern Europe, Dec 16-17, 2023
Problem B. Build Permutation
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
256 megabytes
Given an integer array a of length n, ﬁnd a permutation π of {1, 2, . . . , n} such that ai + aπi = aj + aπj
for all i, j ∈ {1, 2, . . . , n} or report none such permutation exists.
Input
The ﬁrst line of input contains a single integer n (1 ≤ n ≤ 2 · 105) — the length of the array.
The second line of input contains n integers a1, a2, . . ., an (0 ≤ ai ≤ 109) — elements of the array.
Output
If no such permutation exists, print −1.
Otherwise, on the ﬁrst line print π1, π2, . . . , πn. If several such permutations exist, you can output any of
them.
Examples
5
4 2 5 1 3
3
2 2 3
Note
standard input
standard output
2 1 4 3 5
-1
In the ﬁrst sample, we have:
• a1 + aπ1 = a1 + a2 = 4 + 2 = 6
• a2 + aπ2 = a2 + a1 = 2 + 4 = 6
• a3 + aπ3 = a3 + a4 = 5 + 1 = 6
• a4 + aπ4 = a4 + a3 = 1 + 5 = 6
• a5 + aπ5 = a5 + a5 = 3 + 3 = 6
In the second sample, no such permutation exists.
Page 3 of 17
UniCupThe 2nd Universal Cup
Stage 14: Southeastern Europe, Dec 16-17, 2023
Problem C. Christmas Sky
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
2 seconds
256 megabytes
This Christmas you are going to pay a visit to your beloved grandparents. You begin to remind yourself
of the beautiful memories you have with them as a child. In particular, you remember that you and your
grandfather used to look at the sky every Christmas night, gazing at the bright stars, and taking photos
of them.
You want to give your grandpa a special greeting card for Christmas this year, in honor of your memories
together. You took a photo of last night’s sky, where n bright stars (described by points in the 2D plane)
can be seen. However, in the meantime, you found a very similar old photo taken some years ago, having
m bright stars. While deciding for a message for your grandpa, you begin to think: how actually similar
is the sky in this photo to the one on the old photo?
You try to move the new photo around (without rotating it), trying to make it overlap the most with the
old photo. The photos overlap the most when the maximum distance (in Euclidean norm) between one
of the m stars in the old photo and one of the n stars in the new photo is as small as possible.
Write a program that computes the minimum such distance, as well as how you should translate the new
photo in order to obtain this distance.
Input
The ﬁrst line of the input contains a single integer n (1 ≤ n ≤ 1000) — the number of stars in the new
photo.
Then i-th of the next n lines contains two integers xi, yi (1 ≤ xi, yi ≤ 106), describing the star with
coordinates (xi, yi) on the new photo.
The next line of the input contains a single integer m (1 ≤ m ≤ 1000) — the number of stars in the old
photo.
Then m lines follow, describing each star in the old photo in an identical manner.
All n stars in the ﬁrst photo are at distinct locations. All m stars in the second photo are also at distinct
locations.
Output
Output three numbers: d, tx, and ty, separated by space, representing the minimum distance required,
as well as how much the new photo should be translated in order to obtain this minimum distance. The
answer would be considered correct if your answer d, as well as the distance given by the translation
vector (tx, ty) are within absolute or relative error of at most 10−7 to the real answer.
Page 4 of 17
UniCupThe 2nd Universal Cup
Stage 14: Southeastern Europe, Dec 16-17, 2023
standard input
standard output
4.03112887415 -3 -1.5
0 -1 8
Examples
3
1 5
2 4
6 8
2
1 3
1 6
1
5 1
1
4 9
Note
In the ﬁrst sample test, after translating the new photo by the vector t = (−3, −1.5), we obtain the new
stars at coordinates (−2, 3.5), (−1, 2.5) and (3, 6.5). The maximum distance in this case is
16.25, given
by the distance between the second star in the new photo and the second star in the old photo. It can be
proved that no smaller distance may be achieved.
√
Page 5 of 17
UniCupThe 2nd Universal Cup
Stage 14: Southeastern Europe, Dec 16-17, 2023
Problem D. Distinct Game
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
2 seconds
256 megabytes
Given two arrays a1, a2, . . . , an and b1, b2, . . . , bm such that n + m = 2k. All values of both arrays are from
1 to k. Every value from 1 to k appears exactly twice in arrays, both occurrences could be either in the
same array or in diﬀerent ones.
Two players play a game. In each move, the player can take the last element of either array. The game
ends when all elements are taken. The second player wins if all his elements are distinct, otherwise, the
ﬁrst player wins. Determine which player has a winning strategy.
Input
The ﬁrst line contains a single integer t (1 ≤ t ≤ 105) — the number of test cases. The description of test
cases follows.
The ﬁrst line of each test case contains two integers n and m (1 ≤ n, m ≤ 5 · 105) — the length of the
arrays.
The second line of each test case contains n integers a1, a2, . . . , an (1 ≤ ai ≤ n+m
ﬁrst array.
2
) — elements of the
The second line of each test case contains m integers b1, b2, . . . , bm (1 ≤ bi ≤ n+m
second array.
2
) — elements of the
Each value from 1 to n+m
2
appears exactly twice in the arrays.
It is guaranteed that the sum of n + m over all test cases does not exceed 106.
Output
For each test case, print 1 if the ﬁrst player wins and 2 otherwise.
standard input
standard output
2
1
2
2
Example
4
1 3
1
1 2 2
3 3
1 2 3
2 3 1
2 4
3 1
2 3 1 2
2 2
1 2
1 2
Page 6 of 17
UniCupThe 2nd Universal Cup
Stage 14: Southeastern Europe, Dec 16-17, 2023
Problem E. Eliminate Tree
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
256 megabytes
You are given a tree on n nodes. You can perform the following operations:
• Add a new vertex to the tree and connect it to exactly one already existing node
• Take an edge (u, v) with deg(u) = 1 and deg(v) ≤ 2 and remove both of these vertices, as well as
all edges connected to them, from the tree
What is the smallest number of operations you need to perform to remove all the vertices from the tree?
Input
The ﬁrst line of input contains n (1 ≤ n ≤ 2 · 105) — the number of nodes of the tree.
The i-th of the next n − 1 lines contains two integers ui and vi (1 ≤ ui, vi ≤ n, ui (cid:54)= vi), denoting an edge
between nodes ui, vi. It is guaranteed that these edges form a tree.
Output
Output a single integer — the smallest number of operations you need to perform to remove all the
vertices from the tree.
standard input
standard output
4
2
Examples
5
1 2
2 3
3 4
3 5
4
1 2
2 3
3 4
Note
In the ﬁrst sample, you can do the following sequence of operations:
• Take edge (1, 2), and remove vertices 1 and 2.
• Add vertex 6, connect it to vertex 5.
• Take edge (4, 3), and remove vertices 4 and 3.
• Take edge (5, 6), and remove vertices 5 and 6.
Page 7 of 17
UniCupThe 2nd Universal Cup
Stage 14: Southeastern Europe, Dec 16-17, 2023
Problem F. Fast XORting
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
256 megabytes
You are given an integer n which is a power of two and a permutation a1, a2, . . . , an of 0, 1, . . . , n − 1. In
one operation you can do one of the following:
• Swap two adjacent elements. That is, choose any 1 ≤ i ≤ n − 1, and swap ai, ai+1
• Choose any integer 0 ≤ x ≤ n − 1, and replace ai with ai XOR x for every 1 ≤ i ≤ n (notice that
the array remains a permutation)
What is the minimal number of operations needed to sort the permutation?
Here XOR denotes the bitwise XOR operation.
Input
The ﬁrst line of the input contains a single integer n (1 ≤ n ≤ 218, n is a power of two) — the length of
the permutation.
The second line contains n integers a1, a2, . . . , an which form a permutation of 0, 1, . . ., n − 1.
Output
Output a single integer — the smallest number of operations needed to sort this permutation.
Examples
standard input
standard output
8
0 1 3 2 5 4 7 6
8
2 0 1 3 4 5 6 7
Note
2
2
In the ﬁrst sample, we can sort the permutation with two operations as follows:
1. Swap a1, a2. The permutation becomes [1, 0, 3, 2, 5, 4, 7, 6].
2. Choose x = 1, and XOR all elements with 1. It will become [0, 1, 2, 3, 4, 5, 6, 7].
In the second sample, we can sort the permutation with two operations as follows:
1. Swap a1, a2. The permutation becomes [0, 2, 1, 3, 4, 5, 6, 7].
2. Swap a2, a3. It will become [0, 1, 2, 3, 4, 5, 6, 7].
Page 8 of 17
UniCupThe 2nd Universal Cup
Stage 14: Southeastern Europe, Dec 16-17, 2023
Problem G. Graph Race
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
2 seconds
256 megabytes
You are given an unweighted undirected connected graph with n vertices and m edges. Each vertex u has
two integers, au and bu assigned to it. For each vertex v such that there exists an edge between 1 and v
ﬁnd:
maxu(cid:54)=v{au − bu · dist(u, v)}
where dist(u, v) denotes the distance between u and v.
Input
The ﬁrst line of the standard input contains two integers n and m (2 ≤ n ≤ 3 · 105, 1 ≤ m ≤ 3 · 105),
respectively denoting the number of vertices of a graph and the number of its edges.
The following n lines contain two integers each au and bu (0 ≤ au, bu ≤ 109).
The following m lines contain two integers each u and v (1 ≤ u (cid:54)= v ≤ n), representing the edges of the
graph. It is guaranteed that the graph doesn’t contain multiple edges.
Output
In ascending order with respect to v such that there is an edge between 1 and v, print the value
maxu(cid:54)=v{au − bu · dist(u, v)}.
standard input
standard output
3
3
60
Example
5 4
0 0
1 1
1 1
5 1
100 40
4 1
1 2
1 3
4 5
Page 9 of 17
UniCupThe 2nd Universal Cup
Stage 14: Southeastern Europe, Dec 16-17, 2023
Problem H. High Towers
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
2 seconds
256 megabytes
You are given n towers in a row. The height of the i-th tower is hi.
Towers can communicate with each other if one of them is higher than all the towers between
them. More formally, towers i and j (i < j) can communicate with each other if and only if
max(hi, hj) > maxk∈[i+1,j−1]hk. Note that adjacent towers always can communicate with each other.
For each tower, we know the value ai — with how many other towers can i-th tower communicate. Find
any possible sequence of heights hi, 1 ≤ i ≤ n.
It’s guaranteed that in all provided tests there exists at least one possible sequence of heights. If there are
multiple possible answers output any of them.
Input
The ﬁrst line contains a single integer n (2 ≤ n ≤ 5 · 105) — the number of towers.
The second line contains n integers a1, a2, . . . , an (0 ≤ ai ≤ n − 1) — the number of towers that can
communicate with i-th tower.
Output
In a single line output n integers hi (1 ≤ hi ≤ 109).
It’s guaranteed that in all provided tests at least one possible sequence of hi exists. If there are multiple
possible answers output any of them.
Examples
6
3 3 4 2 5 1
4
3 3 3 3
Note
standard input
standard output
7 5 7 1 10 4
3 2 1 4
In the ﬁrst sample, for h = [7, 5, 7, 1, 10, 4]:
• Tower 1 can communicate with towers 2, 3, 5
• Tower 2 can communicate with towers 1, 3, 5
• Tower 3 can communicate with towers 1, 2, 4, 5
• Tower 4 can communicate with towers 3, 5
• Tower 5 can communicate with towers 1, 2, 3, 4, 6
• Tower 6 can communicate with tower 5
Page 10 of 17
UniCupThe 2nd Universal Cup
Stage 14: Southeastern Europe, Dec 16-17, 2023
Problem I. Impossible Numbers
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
5 seconds
256 megabytes
You have received a calendar cube for your birthday! Fascinated by the fact that each day of the month
could be constructed by using the two cubes in a speciﬁc orientation, you got an idea. You ordered n
cubes online. Each cube has some digit written on each of its six faces. Digits may repeat within a cube.
Two number cubes forming the number 25.
Your curious mind begins to wonder: what are the k smallest numbers that cannot be obtained by using
some of the n cubes in a speciﬁc orientation? Numbers must not contain leading zeros. Note that you can
choose to not use some cube if you don’t want to.
Input
The ﬁrst line of the input contains two integers n and k (1 ≤ n ≤ 100, 1 ≤ k ≤ 105).
Each of the following n lines contains exactly six numbers between 0 and 9 inclusively, representing the
digits written on each of the six faces of the cubes.
Output
Output the smallest k positive numbers that cannot be obtained using the cubes, separated by space.
The numbers must not contain leading zeros, and must be sorted in increasing order.
standard input
standard output
33 34 35
3 7 8 9 10 11 12 13 14 15
33 66 99 133 166 199 233 266 299 303
Examples
2 3
1 8 7 0 6 2
1 2 5 4 9 3
1 10
1 5 2 2 6 4
4 10
1 5 7 1 2 4
0 1 5 8 9 4
3 5 2 2 7 8
6 1 7 0 2 2
Page 11 of 17
UniCupThe 2nd Universal Cup
Stage 14: Southeastern Europe, Dec 16-17, 2023
Problem J. Jackpot
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
256 megabytes
You are given an integer array a of 2n integers. In one operation, you can do the following:
• Choose any two adjacent elements in the array, let’s say, ai and ai+1. Then, delete them, and add
|ai − ai+1| to your score.
Note that the indices are recalculated after the operation.
You are going to perform this operation n times, deleting all the elements in the end. What is the largest
score you can get?
Input
The ﬁrst line contains a single integer t (1 ≤ t ≤ 105) — the number of test cases. The description of test
cases follows.
The ﬁrst line of each test case contains a single integer n (1 ≤ n ≤ 2 · 105).
The second line of each test case contains 2n integers a1, a2, . . . , a2n (0 ≤ ai ≤ 109) — elements of the
array.
It is guaranteed that the sum of n over all test cases does not exceed 2 · 105.
Output
For each test case, output a single integer — the largest possible score you can get after performing the
operation n times.
standard input
standard output
0
27
9
Example
3
2
42 42 42 42
1
42 69
3
1 2 3 4 5 6
Note
In the ﬁrst test case, we can choose the ﬁrst two elements, and delete them, getting score of 0, and then
choose the remaining two elements, delete them, getting score of 0 again.
In the second test case, the only possible operation is to choose both elements and to get score of
|42 − 69| = 27.
In the third test case, we can do the following sequence of operations:
1. Choose elements 3, 4. Delete them, and get a score of 1. The array will become [1, 2, 5, 6].
2. Choose elements 2, 5. Delete them, and get a score of 3. The array will become [1, 6].
3. Choose elements 1, 6. Delete them, and get score of 5. The total score is 1 + 3 + 5 = 9.
Page 12 of 17
UniCupThe 2nd Universal Cup
Stage 14: Southeastern Europe, Dec 16-17, 2023
Problem K. K Subsequences
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
256 megabytes
For an array b, deﬁne f (b) as the maximum sum on a subsegment of this array. For example,
f ([−1, −1, −1]) = 0, f ([−1, 1, 1, 1, −1]) = 3.
You are given an array a of length n, containing only 1s and −1s. Partition it into k subsequences
a1, a2, . . . , ak such that max1≤i≤kf (ai) is the minimum possible. If there are many solutions, output any.
Input
The ﬁrst line contains a single integer t (1 ≤ t ≤ 105) — the number of test cases. The description of test
cases follows.
The ﬁrst line of each test case contains two integers n and k (1 ≤ k ≤ n ≤ 2 · 105) — the length of the
array and the number of subsequences.
The second line of each test case contains n integers a1, a2, . . . , an (ai = ±1) — elements of the array.
It is guaranteed that the sum of n over all test cases does not exceed 2 · 105.
Output
For each test case, output n integers b1, b2, . . . , bn (1 ≤ bi ≤ k). Here bi means that element ai belongs to
the bi-th subsequence.
Note that subsequences are allowed to be empty: it’s allowed for some number ≤ k to not appear in b.
standard output
1 1 1
1 1 2 2
1 1 2 2 3 3 3
1 2 1 2 1 2 1 2 3 3
1 2 3 4 1 2 3 4 1 2 3 4
Example
standard input
5
3 2
1 -1 1
4 2
-1 1 1 -1
7 3
1 1 1 1 1 1 1
10 3
1 1 1 1 -1 -1 1 1 1 1
12 4
1 1 1 1 -1 -1 -1 -1 1 1 1 1
Note
In the ﬁrst test case, we can put all elements into a single subsequence [1, −1, 1], with max subsegment
sum 1 (the max subsegment sum for the remaining, empty subsequence is 0).
In the second test case, we can split elements into two subsequences [−1, 1], [1, −1], both with max
subsegment sum 1.
In the third test case, we can split elements into three subsequences [1, 1], [1, 1], [1, 1, 1], with max
subsegment sums 2, 2, 3 correspondingly.
In the fourth test case, we can split elements into three subsequences [1, 1, −1, 1], [1, 1, −1, 1], [1, 1], all
with max subsegment sum 2.
In the ﬁfth test case, we can split elements into four subsequences [1, −1, 1], [1, −1, 1], [1, −1, 1], [1, −1, 1],
Page 13 of 17
UniCupThe 2nd Universal Cup
Stage 14: Southeastern Europe, Dec 16-17, 2023
all with max subsegment sum 1.
Page 14 of 17
UniCupThe 2nd Universal Cup
Stage 14: Southeastern Europe, Dec 16-17, 2023
Problem L. LIS on Grid
standard input
standard output
1 second
256 megabytes
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
You are given a grid with n rows and m columns. n rows are numbered from 1 to n from top to bottom,
and m columns are numbered from 1 to m from left to right. Let’s denote the cell at the intersection of
the i-th row and the j-th column by (i, j).
You have to color some of these cells in black. More precisely, in i-th column you should color exactly ai
cells in black.
After you color cells of your choice, your penalty will be calculated as the length of the longest increasing
subsequence of black cells. More precisely, it will be equal to the largest k, for which there exists a sequence
of cells (r1, c1), (r2, c2), . . . , (rk, ck), such that:
• 1 ≤ r1 < r2 < . . . < rk ≤ n
• 1 ≤ c1 < c2 < . . . < ck ≤ m
• All cells (ri, ci) are black
Find the smallest possible penalty you can get.
Input
The ﬁrst line contains a single integer t (1 ≤ t ≤ 105) — the number of test cases. The description of test
cases follows.
The ﬁrst line of each test case contains two integers n, m (1 ≤ n, m ≤ 2 · 105, m · n ≤ 2 · 105) — the
numbers of rows and columns correspondingly.
The second line of each test case contains m integers a1, a2, . . . , am (1 ≤ ai ≤ n), indicating that you have
to color exactly ai cells in column i.
It is guaranteed that the sum of m · n over all test cases does not exceed 2 · 105.
Output
For each test case, in the ﬁrst line output a single integer — the smallest penalty you can achieve.
In the next n lines, output n strings. i-th string should have length m and consist only of characters .
and #. If j-th character of i-th string is #, cell (i, j) is colored black, otherwise it’s colored white.
Page 15 of 17
UniCupExample
4
2 4
1 1 1 1
3 3
3 3 3
4 4
4 3 2 1
4 5
2 3 4 3 2
The 2nd Universal Cup
Stage 14: Southeastern Europe, Dec 16-17, 2023
standard input
standard output
1
....
####
3
###
###
###
2
###.
#...
####
##..
2
..###
.####
####.
###..
Page 16 of 17
UniCupThe 2nd Universal Cup
Stage 14: Southeastern Europe, Dec 16-17, 2023
Problem M. Max Minus Min
Input ﬁle:
Output ﬁle:
Time limit:
Memory limit:
standard input
standard output
1 second
256 megabytes
You are given array a of n integers. You can perform the following operation at most once:
• Choose any integers 1 ≤ l ≤ r ≤ n, and any integer x. Then, for each l ≤ i ≤ r, replace ai with
ai + x.
Find the smallest possible value of max(a1, a2, . . . , an) − min(a1, a2, . . . , an) you can get after performing
this operation at most once.
Input
The ﬁrst line contains a single integer t (1 ≤ t ≤ 105) — the number of test cases. The description of test
cases follows.
The ﬁrst line of each test case contains a single integer n (1 ≤ n ≤ 2 · 105) — the length of the array.
The second line of each test case contains n integers a1, a2, . . . , an (0 ≤ ai ≤ 109) — elements of the array.
It is guaranteed that the sum of n over all test cases does not exceed 2 · 105.
Output
For each test case,
max(a1, a2, . . . , an) − min(a1, a2, . . . , an) you can get after performing this operation at most once.
in the ﬁrst line output a single integer — the smallest possible value of
Example
standard input
standard output
0
0
99
2
4
3
42 42 42
4
1 2 2 1
5
1 100 1 100 1
6
1 2 3 4 5 6
Note
In the ﬁrst test case, you don’t need to make any operations, since max − min = 0 already.
In the second test case, you can choose x = −1, and segment a[2 : 3]. The array will become [1, 1, 1, 1],
with max − min = 0.
In the third test case, max − min initially is 99. Unfortunately, it’s not possible to decrease this value
with a single operation.
In the fourth test case, max − min initially is 5, but we can choose x = 3 and segment a[1 : 3]. The array
will become [4, 5, 6, 4, 5, 6], with max − min = 2.
Page 17 of 17
UniCup