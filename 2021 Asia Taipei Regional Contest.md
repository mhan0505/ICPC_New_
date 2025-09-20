2021 ICPC Asia Taipei Regional
Problem A
Ice Cream
Time limit: 1 second
Memory limit: 1024 megabytes
Problem Description
To celebrate the 3rd anniversary of the Ice Cream Professional Company (ICPC), the company
has an anniversary sale activity. The activity’s name is “Buy 𝑋 units and Get 𝑌 units free”.
The contents of the activity is as below. First, you will be asking to draw a lottery ticket of
𝑋 units and a lottery ticket of 𝑌 units, and then you can enjoy the discount of buy 𝑋 units
and get 𝑌 units free. It means for every 𝑋 units of ice cream you bought, you will get 𝑌 units
free ice cream. The price of every unit of the ice cream is 3 dollars, and you want to buy some
units of ice cream. Please write a program to calculate the minimum price of your order.
Input Format
The ﬁrst line contains an integer 𝑇 , which represents the number of test cases. Each test case
contains a single line with 3 integers 𝑋, 𝑌 , 𝑁 , which represents the lottery tickets of 𝑋, 𝑌 ,
and you want to obtain at least 𝑁 ice cream. Any two consecutive integers are separated by
exactly one space.
Output Format
For each test case outputs an integer, which represents the minimum price of your order.
Technical Specification
∙ 1 ≤ 𝑇 ≤ 15
∙ 1 ≤ 𝑋, 𝑌 ≤ 1, 000
∙ 1 ≤ 𝑁 ≤ 15, 000
Sample Input 1
1
1 1 3
Sample Input 2
2
4 7 22
4 8 22
Sample Output 1
6
Sample Output 2
24
24
1
2021 ICPC Asia Taipei Regional
Almost blank page
2
2021 ICPC Asia Taipei Regional
Problem B
Maximum Sub-Reverse Matching
Time limit: 3 seconds
Memory limit: 1024 megabytes
Problem Description
Consider two strings of the same length, for example, 𝑠1 = "happycoding" and 𝑠2 = "onedocument".
Comparison 𝑠1 and 𝑠2 character by character, they get 2 matches, such as
happycoding
onedocument
00000100010
2 is obtained by reversing the substring from the 4𝑡ℎ character to the 8𝑡ℎ character
Suppose that 𝑠′
of 𝑠2, i.e.,
2 = "onemucodent". Then, 𝑠1 and 𝑠′
𝑠′
2 will get 4 matches, such as
happycoding
onemucodent
00000111010
Given a pair of two strings of the same length, say 𝑠1 and 𝑠2, your task is to reverse a substring
of 𝑠2 so that the resulting number of characters matched by position can be maximized.
Input Format
The ﬁrst line contains an integer 𝑇 , which represents the number of test cases. Each test case
below contains three lines. For each test case, the ﬁrst line is an integer 𝑛 ≤ 1, 000, which
represents the length of the next two lines of strings, and the next two lines are two lowercase
strings of length 𝑛, called 𝑠1 and 𝑠2 respectively.
Output Format
Each test case outputs four integers 𝑚1,2, 𝑚1,2\*, 𝑎, 𝑏, separated by a space. The ﬁrst integer
𝑚1,2 is the number of characters that 𝑠1 and 𝑠2 match by position. The second integer 𝑚1,2\* is
the maximum possible number of matches by matching 𝑠1 and the substring reversed version
of 𝑠2. 𝑎 ≤ 𝑏 are the indexes of 𝑠2, starting from 1. By reversing the substring indexed from 𝑎
to 𝑏 in 𝑠2, the maximum number of matches will be obtained. If there are multiple solutions,
output the one with the smallest value of 𝑏 − 𝑎. If multiple solutions are still obtained, the one
with the minimum value of 𝑎 is output.
Technical Specification
∙ 1 ≤ 𝑇 ≤ 50.
∙ 1 ≤ 𝑛 ≤ 1, 000
∙ All string characters are lowercase letters.
3
2021 ICPC Asia Taipei Regional
Sample Output 1
2 4 4 8
2 5 2 7
0 0 1 1
0 1 1 4
1 1 1 1
Sample Input 1
5
11
happycoding
onedocument
8
abbbcccd
xcbcbybd
3
cat
dog
4
abcd
xyza
3
dog
pop
4
2021 ICPC Asia Taipei Regional
Problem C
Community Service
Time limit: 3 seconds
Memory limit: 1024 megabytes
Problem Description
ICPC (International-Competition Partner Community) is an emerging community. The people
who live there are very young, competitive and willing to serve the community. The residents of
ICPC live on a straight-line street. One can use integers to locate or address speciﬁc points on
the line. The point addresses in the line are numbered from 0 to 𝑛−1, where 1 ≤ 𝑛 ≤ 1, 000, 000.
Many young people have moved to ICPC one after another. Everyone who newly moves into
the community must provide a one-time community service at certain time. According to the
place of residence, each newcomer can choose a set of interesting points covered by an integer
range, say [𝑎, 𝑏](0 ≤ 𝑎 ≤ 𝑏 < 𝑛) to provide such a one-time service. When the community center
requests a service on a set of points covered by an integer range, say [𝑐, 𝑑](0 ≤ 𝑐 ≤ 𝑑 < 𝑛),
the newest newcomer whose interesting-point set overlays with that set, i.e., has a non-empty
intersection, should provide the service. Once the newcomer has provided the service, there is
no need to provide service any more.
In this problem, you are given the number of points, say 𝑛, on ICPC street, and a sequence
of events that occur consecutively over time. There are two types of events, called newcomer
events and service-request events, deﬁned below:
Newcomer event
1 𝑛𝑎𝑚𝑒 𝑎 𝑏
where 𝑛𝑎𝑚𝑒 is a string (without space) representing the newcomer’s name, 𝑎 and 𝑏 are
integers such that 0 ≤ 𝑎 ≤ 𝑏 < 𝑛. Any points between 𝑎 and 𝑏 (included) are interesting
points of this newcomer to provide the one-time service.
Service-request events
2 𝑐 𝑑
where 𝑐 and 𝑑 are integers such that 0 ≤ 𝑐 ≤ 𝑑 < 𝑛. This event represents that ICPC
community center issues a service request in the area which includes all points between 𝑐
and 𝑑 (included).
Write a program to process the events described above. When receiving a service-request event,
output a single line which reports the name of newest newcomer who provides the service. If it
is unavailable (because residents who meet the preference condition all have provided services
before, or no one interest to provide services in the designated area), output a line of string
"> <" (without quotation mark).
Figure 1 gives an schematic explanation for the sample input/output. On diﬀerent time ticks,
display the corresponding events that occurred. The shallow-gray bar with name attached
5
shows the newcomer’s interesting area, and the dark-gray bar shows the service request area.
2021 ICPC Asia Taipei Regional
Input Format
The ﬁrst line includes two integer 𝑛(1 ≤ 𝑛 ≤ 1, 000, 000) and 1 ≤ 𝑒 ≤ 200, 000, where 𝑛 denotes
the number of points that the community line has, and 𝑒denotes the number of events to be
processed in sequel. The next 𝑒 lines describes events that occur in sequence over time. The
format of the event description is speciﬁed in the problem statement.
Output Format
For each service event, output a line describing the name of the resident who provided the
corresponding service. If not available, output a line of string "> <" (without quotation mark).
Please note that diﬀerent residents may have the same name, but this in fact has nothing to
do with problem solving.
Technical Specification
∙ 1 ≤ 𝑛 ≤ 1, 000, 000
∙ 1 ≤ 𝑒 ≤ 200, 000
∙ 0 ≤ 𝑎 ≤ 𝑏 < 𝑛
∙ 0 ≤ 𝑐 ≤ 𝑑 < 𝑛
∙ All newcomers’ names are composed of alphabets without any spaces, and each length
does not exceed 16.
Figure 1: Schematic explanation of sample input and output
6
2021 ICPC Asia Taipei Regional
Sample Output 1
Sara
Peter
>\_ <
Jessica
>\_ <
Olivia
Sample Input 1
12 10
1 Jessica 5 10
1 Sara 4 7
1 Peter 7 9
2 3 5
2 3 7
1 Olivia 4 6
2 1 3
2 8 8
2 8 9
2 3 11
7
2021 ICPC Asia Taipei Regional
Almost blank page
8
2021 ICPC Asia Taipei Regional
Problem D
Largest Remainder
Time limit: 1 second
Memory limit: 1024 megabytes
Problem Description
Given a list of 𝐷 digits and an integer 𝐾, we consider all diﬀerent ways to permute these digits
into a 𝐷-digit decimal number. The target of this problem is to ﬁnd a permutation 𝑋, such
that when 𝑋 is divided by 𝐾, the remainder (between 0 and 𝐾 − 1) is the largest among
all other permutations. If there are more than one possible permutation, output the largest
permutation.
For instance, suppose that we have 𝐷 = 3 digits, and they are respectively 1, 2, 3.
1. If 𝐾 = 1, then we see that every permutation will give a remainder 0 when divided by 𝐾,
and 321 is thus the desired answer, as it is the largest permutation among all.
2. If 𝐾 = 10, then both 123 and 213 will give a remainder 3 when divided by 𝐾, and this is
the largest possible remainder in this case. Consequently, the desired output is 213 since
it is a larger permutation.
3. If 𝐾 = 100, then the largest remainder we can get is 32, when the permutation is 132.
Input Format
The ﬁrst line of the input contains a positive integer 𝐷 followed by a positive integer 𝐾. Then,
the next line contains 𝐷 digits, each digit 𝑑 has value 1 ≤ 𝑑 ≤ 9 and is separated from the next
one by a space.
Output Format
Output the largest permutation that gives the largest remainder in a single line.
Technical Specification
∙ 1 ≤ 𝐷 ≤ 16
∙ 1 ≤ 𝐾 ≤ 200
∙ 1 ≤ 𝑑 ≤ 9
Sample Input 1
3 1
1 2 3
Sample Input 2
3 10
1 2 3
Sample Output 1
321
Sample Output 2
213
9
Sample Input 3
3 100
1 2 3
2021 ICPC Asia Taipei Regional
Sample Output 3
132
10
2021 ICPC Asia Taipei Regional
Problem E
Composition with Large Red Plane, Yellow, Black, Gray,
and Blue
Time limit: 1 second
Memory limit: 1024 megabytes
Problem Description
Mona is a mosaic designer. Recently many customers ask her to build rectangle frames with
indicated size to embed photos with instructed layouts. The frames contain borders with 1
pixel thick, and 1 pixel gaps between embedded photos. These photos could be resized with
preserved width-height ratios. And they must have integer widths and heights after being
resized.
And she needs your help to give her a program to check if each customer’s request could be
fulﬁlled.
Input Format
The ﬁrst line will be 2 positive integers 𝑊 and 𝐻 indicating the width and height of the
requested frame.
The following lines will describe the layout. The description composed by H-blocks, V-blocks
and photos, each occupies a rectangle region.
An H-block describes a region separated horizontally into one or more subregions. The ﬁrst
line of the H-block description will be a positive integer 𝑆, which means this region will be
split into 𝑆 subregions. Each subregion will be a V-block or a photo. And the followings are
descriptions for subregions.
A V-block describes a region separated vertically into one or more subregions. The ﬁrst line of
the V-block description will be a positive integer 𝑆, which means this region will be split into 𝑆
subregions. Each subregion will be an H-blocks or a photo. And the followings are descriptions
for subregions.
A photo description describes a region which occupied by a photo. The ﬁrst line of the descrip-
tion is a 0 to make this description distinguishable from descriptions of H-blocks and V-blocks.
The second line has 2 positive integers 𝑤 and ℎ indicating the width and the height of the given
photo.
The whole layout is an H-block or a photo, distinguished by the ﬁrst number.
Output Format
If the request could be fulﬁlled. Print a preview of the frame.
The preview should have 𝐻 lines and 𝑊 columns in each line. For each character, print a blank
space ‘ ’ for embedded photos, and print an asterisk ‘\*’ for borders or photo gaps.
11
If the request couldn’t be fulﬁlled. Print a line with message ‘Impossible’.
2021 ICPC Asia Taipei Regional
Technical Specification
∙ 1 ≤ 𝑊, 𝐻 ≤ 1000, the width and the height of the frame.
∙ 1 ≤ 𝑤, ℎ ≤ 1000, the width and the height of each photo.
∙ 𝑁 ≤ 2000, the total number of H-blocks, V-blocks and photos.
Sample Input 1
11 7
2
2
0
3 1
0
2 2
0
1 1
Sample Output 1
\*\*\*\*\*\*\*\*\*\*\*
\*
\*
\*
\*
\*\*\*\*\*
\*
\*
\*
\*
\*
\*
\*
\*
\*
\*\*\*\*\*\*\*\*\*\*\*
Sample Input 2
11 7
2
2
0
3 1
0
2 2
0
1 2
Sample Output 2
Impossible
12
2021 ICPC Asia Taipei Regional
Sample Input 3
34 19
2
2
3
0
7 1
0
11 1
0
9 1
2
3
0
3 3
0
3 5
0
3 5
2
2
0
15 7
2
0
9 3
2
0
4 3
0
4 3
2
2
0
7 3
0
7 3
3
2
0
7 1
13
2021 ICPC Asia Taipei Regional
0
9 1
2
2
0
7 1
0
7 1
0
9 3
0
17 1
2
0
2 11
0
2 5
\*
\*
Sample Output 3
\*\*\*\*\*\* \* \*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*
\*
\*
\*
\*
\*\*\*\*\*\*\*\* \*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* \*\*\*\*
\*
\*
\*
\*
\*
\*
\*
\*
\*
\*
\*
\*
\*
\*
\*
\*
\*\*\*\*\*\*\*\*\*\*\*
\*\*\*\*\*
\*
\*
\*
\*
\*
\*
\*
\*
\*
\*
\*
\*
\*
\*
\*
\*
\*
\*
\*
\*\* \*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*
\*
\*
\*
\*
\*
\*
\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*
\*\*\*\*\*
\*
\*
\*
\*
\*
\*
\*
\*
\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*
\*
\*
\*
\*
\*
\*
\*
\*
\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*
\*
\*
\*
\*
\*
\*
\*
\*\*\*\*\*\* \* \*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*
\*
14
2021 ICPC Asia Taipei Regional
Problem F
What a Colorful Wall
Time limit: 3 seconds
Memory limit: 1024 megabytes
Problem Description
In a lovely park, where you can see trees of green and red roses under skies of blue and clouds of
white, there is a wall public for everybody to put up posters. The color of a poster is indicated
by a number. If a new poster to put up overlaps with older ones, the overlapping area will be
covered by the new one. Given 𝑛 posters with their coordinates and color, please help to put
up them on the wall in the given order and ﬁgure out the number of distinct colors that can be
seen on the resultant wall. At the beginning, the wall is blank. All the posters are rectangles
and cannot be rotated.
For example, the ﬁgure shows three posters being put up on the wall in the following order.
1. A light gray poster with a left-top and a right-bottom coordinates of (1, 6) and (3, 3),
respectively. The color is numbered 1.
2. A dark gray poster with a left-top and a right-bottom coordinates of (3, 4) and (6, 1),
respectively. The color is numbered 2.
3. A light gray poster with a left-top and a right-bottom coordinates of (2, 5) and (5, 2),
respectively. The color is numbered 1.
7
6
5
4
3
2
1
0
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
10
On the resultant wall, two colors, i.e. light gray and dark gray, are visible.
Input Format
Each test case begins with a line showing an integer 𝑛 denoting the number of posters. Each
of the following 𝑛 lines speciﬁes a poster by ﬁve integers, 𝑥1, 𝑦1, 𝑥2, 𝑦2, and 𝑐, where (𝑥1, 𝑦1)
15
2021 ICPC Asia Taipei Regional
denotes the coordinate of the left-top corner of the poster, (𝑥2, 𝑦2) denotes the coordinate of
the right-bottom corner of the poster, and 𝑐 is the color of the poster. Please help to put up
these 𝑛 posters on the wall in their given order.
Output Format
For each case, print a single integer that is the number of distinct colors visible on the resultant
wall.
Technical Specification
∙ 1 ≤ 𝑛 ≤ 4000
∙ 0 ≤ 𝑥1 < 𝑥2 < 228, 0 ≤ 𝑦2 < 𝑦1 < 228, 1 ≤ 𝑐 ≤ 𝑛, for every poster
Sample Input 1
3
1 6 3 3 1
3 4 6 1 2
2 5 5 2 1
Sample Input 2
3
2 3 3 2 3
1 4 4 1 1
5 4 6 3 2
Sample Input 3
3
0 1 2 0 1
0 1 1 0 2
2 1 3 0 2
Sample Output 1
2
Sample Output 2
2
Sample Output 3
2
16
2021 ICPC Asia Taipei Regional
Problem G
The Treasure of the Sierra Jade
Time limit: 1 second
Memory limit: 1024 megabytes
Problem Description
Congratulations! You are so lucky to ﬁnd the treasure of the Sierra Jade. Now, your last
mission is to transport the treasure down the mountain to the river, where a boat will pick you
up. The heavy treasure is shipped on a cart, and you cannot push the cart uphill. Your danger
comes from the patrol of the Sierra Jade. The patrol consists of a group of guards, and each
of them has a patrol route to traverse the mountain every turn. Your mission fails if you meet
any guard at the same location. Given the map of the Sierra Jade and the patrol routes, please
ﬁgure out the minimum number of turns to transport the treasures to any part of the river.
Input Format
The ﬁrst line of the input is an integer 𝑁 denoting the number of test cases. Each case begins
with a line of two integers 𝑛 and 𝑚 specifying the width and the height of the map of the
Sierra Jade. The altitude of each grid in the map is given in the following 𝑚 lines for a total of
𝑛 × 𝑚 integers. That is, the 𝑥th number in the 𝑦th line denotes the altitude of the grid (𝑥 − 1,
𝑦 − 1). A grid with the altitude of 0 is a part of the river. The river may not be connected,
and reaching any grid with the altitude of 0 is considered success. Then, your initial location,
the grid where the treasure is found, is given in two integers 𝑥𝑠 and 𝑦𝑠. Of course, the grid
(𝑥𝑠, 𝑦𝑠) is not a part of the river. The last part of the input is for the guards. An integer 𝑔
denotes the number of guards. Each 𝑖th line in the 𝑔 lines speciﬁes the patrol route of the 𝑖th
guard. The ﬁrst number 𝑘𝑖 indicates the number of locations in the route, and the following 𝑘𝑖
grids are given in 2𝑘𝑖 integers as 𝑥𝑖,1, 𝑦𝑖,1, 𝑥𝑖,2, 𝑦𝑖,2, ..., 𝑥𝑖,𝑘𝑖, 𝑦𝑖,𝑘𝑖. The guard traverses these grids
every turn in order, and then returns to the ﬁrst grid to start again. As the guards known for
their agility, the patrol route may consist of non-adjacent grids. Fortunately, the guards do not
patrol the river and will never be located on the grid (𝑥𝑠, 𝑦𝑠) because of their respect for the
treasure.
At the beginning, all guards are at their own ﬁrst location, and you are at your initial location
as well. You and the patrol take turns when moving. In each turn, you move ﬁrst. You can
stay at the same grid or push the cart to one of the four adjacent grids if the grid with an
altitude less than or equal to your current grid. The rest of the turn is for the guards to move
to the next location in their patrol route. Your mission fails if you are caught by the guard in
two situations:
1. You move to a grid where at least one guard is located.
2. You move to or stay at a grid that at least one guard will immediately move to in the
same turn.
17
2021 ICPC Asia Taipei Regional
The following ﬁgure illustrates the ﬁrst case in the sample input as an example. Your location
is marked by the letter Y, and the guard is marked by the letter G. In the ﬁrst turn, your only
choice is to stay at (0, 0) since both adjacent grids are infeasible to move to. That is, the
altitude of (1, 0) is greater than that of (0, 0), and (0, 1) is occupied by the only guard. In
the second turn, you move to (0, 1). In the third turn, you reach (0, 2), where is a part of the
river, with the success of the mission.
2
Y
2
G
0
0
𝑡 = 0
2
Y
G
1
0
0
𝑡 = 1
2
1
G
Y
0
0
𝑡 = 2
2
1
2
G
Y
0
𝑡 = 3
Output Format
The output contains 𝑁 lines for the 𝑁 test cases. For each case, output a single line containing
an integer that is the minimum number of turns for you to transport the treasure downhill to
any location of the river. Output -1 if it is impossible to ship the treasure to the river.
Technical Specification
∙ 1 ≤ 𝑁 ≤ 10
∙ 0 < 𝑛, 𝑚 ≤ 40
∙ 0 ≤ 𝑔 ≤ 10
∙ 0 < 𝑘𝑖 ≤ 8
∙ All x-coordinates are integers in the range of 0 and 𝑛 − 1, all y-coordinates are integers
in the range of 0 and 𝑚 − 1, and all altitudes are integers in the range of 0 and 220.
18
Sample Input 1
5
2 3
1 2
1 2
0 0
0 0
1
3 0 1 1 1 1 1
2 3
1 2
1 2
0 0
0 0
1
2 0 1 1 1
2 3
1 2
1 2
0 0
1 0
0
2 3
1 2
1 2
0 0
1 0
2
1 0 1
1 1 1
3 3
1 2 1
1 1 1
0 2 0
1 0
1
3 0 1 1 1 2 1
2021 ICPC Asia Taipei Regional
Sample Output 1
3
-1
2
-1
3
19
2021 ICPC Asia Taipei Regional
Almost blank page
20
2021 ICPC Asia Taipei Regional
Problem H
A Big Project
Time limit: 1 second
Memory limit: 1024 megabytes
Problem Description
The ICPC company is running a big project. The project manager, Peter, divides this big
project into 𝑛 subprojects and asks his colleagues to join. Peter ﬁnds 2𝑛 colleagues who are
interested in the project, and he wants to have all of them in. For each subproject, Peter
decides to have a team of two people. Some of the colleagues have never collaborated with each
other before, and Peter would like to encourage collaborations through this project. However,
𝑟 of the 𝑛 subprojects are very essential so Peter expects that the two team members of an
essential subproject have experience on collaboration.
Given “a list of collaborations”, i.e. a list of pairs of the 2𝑛 colleagues who have collaborated
before, please ﬁnd the number 𝑘 minimizing |𝑘−𝑟| such that the 2𝑛 colleagues can be partitioned
into 𝑛 2-sets with exactly 𝑘 of which appeared in the list of collaborations. You also have to
give the 𝑛 teams.
Input Format
For each test case, the ﬁrst line contains three integers 𝑛, 𝑚, and 𝑟, where 𝑛 is the number
of subprojects, 𝑚 is the number of pairs in the list of collaborations, and 𝑟 is the number of
essential subprojects. The 2𝑛 colleagues who join the project are numbered from 1 to 2𝑛. Each
of the following 𝑚 lines contains two integers 𝑥 and 𝑦, indicating that 𝑥 and 𝑦 have collaborated
before. Consecutive integers in a line are separated by a space.
Output Format
For each test case, the output consists of 𝑛 + 1 lines. The ﬁrst line is the integer 𝑘. Each of
the following 𝑛 lines contains two integers 𝑥 and 𝑦. In exactly 𝑘 of the 𝑛 lines, either “𝑥 𝑦” or
“𝑦 𝑥” has to be in the list of collaborations. For the remaining 𝑛 − 𝑘 lines, neither “𝑥 𝑦” nor
“𝑦 𝑥” appears in the list of collaborations.
Technical Specification
∙ 0 ≤ 𝑟 ≤ 𝑛 ≤ 450
)︀
∙ 0 ≤ 𝑚 ≤ (︀2𝑛
2
21
2021 ICPC Asia Taipei Regional
Sample Output 1
2
5 2
3 6
1 4
Sample Input 1
3 5 2
1 2
6 3
4 3
2 5
5 4
22
2021 ICPC Asia Taipei Regional
Problem I
Seesaw
Time limit: 1 second
Memory limit: 1024 megabytes
Problem Description
There is a seesaw in a playground. On each side of the seesaw, there are 𝑆 seats, where the
seats are located at distance exactly 1, 2, . . . , 𝑆 units from the center. When a seat at distance
𝑑 units from the center is occupied by someone with weight 𝑤, a torque of magnitude 𝑤 × 𝑑
will appear on the corresponding side of the seesaw. The seesaw is balanced when the total
torque on both sides have the same magnitude.
Initially, all the seats on the seesaw are occupied with kids with positive integral weights.
Furthermore, on the left side of the seesaw, all kids have odd weights, while on the right side
of the seesaw, all kids have even weights. Unfortunately, the seesaw is not balanced. Someone
suggests to exchange the kids around, so as to see if the seesaw can be balanced. However, kids
with weight more than 2 are unwilling to move, so that they will never change their seats. Your
task is to determine if it is possible to make the seesaw balanced, and if so, what the minimum
number of exchanges is.
For example, suppose 𝑆 = 3, the kids on the left side all have weight 1, and the kids on the
right side all have weight 2. Then, it is possible to make 1 exchange, by exchanging the kids at
distance 3 on both sides, so that the total torque of the left side becomes 1×1+1×2+2×3 = 9,
and the total torque of the right side becomes 2 × 1 + 2 × 2 + 1 × 3 = 9, and the seesaw is
balanced.
For another example, suppose 𝑆 = 3, the kids on the left side all have weight 1, and the kids
on the right side of the seesaw have weights 4, 2, 2, at distance 1, 2, 3 units, respectively. Then,
it is possible to make 2 exchanges, ﬁrst by exchanging the kids at distance 2 on both sides, and
then by exchanging the kid at distance 1 on the left with the kid at distance 3 on the right, so
that the total torque on the left side becomes 2 × 1 + 2 × 2 + 1 × 3 = 9, and the total torque of
the right side becomes 4 × 1 + 1 × 2 + 1 × 3 = 9, and the seesaw is balanced. In contrast, we
see that it is impossible to balance the seesaw with just 1 exchange, so the minimum number
of exchanges in this example is 2.
Input Format
The ﬁrst line of the input is a positive integer 𝑇 denoting the number of test cases. Each test
case begins with a positive integer 𝑆, denoting the number of seats on each side of the seesaw.
Then, the next line contains 𝑆 odd integers, which are the weights of the kids on the left side of
the seesaw, listed from the one with distance 1 unit to the one with distance 𝑆 units from the
center, respectively. After that will be a line containing 𝑆 even integers, which are the weights
of the kids on the right side of the seesaw, listed from the one with distance 1 unit to the one
23
2021 ICPC Asia Taipei Regional
with distance 𝑆 units from the center, respectively.
Output Format
For each of the test cases, if the seesaw can be balanced, output the minimum number of
exchanges needed; otherwise, output -1. Each output is on a single line.
Technical Specification
∙ 1 ≤ 𝑇 ≤ 5
∙ 1 ≤ 𝑆 ≤ 100
∙ 1 ≤ 𝑤 ≤ 50000; 𝑤 is an integer
Sample Input 1
4
3
1 1 3
2 2 2
3
1 1 1
2 2 2
3
1 1 1
4 2 2
3
3 3 3
2 2 2
Sample Output 1
0
1
2
-1
24
2021 ICPC Asia Taipei Regional
Problem J
Transportation Network
Time limit: 3 seconds
Memory limit: 1024 megabytes
Problem Description
A retail company owns many convenience stores and a central warehouse in a city. Commodities
In addition, convenience
are transported from the central warehouse to convenience stores.
stores provide a service that customers can send packages from a convenience store to another.
A logistics team of this company aim at redesigning their transportation network in the city.
The original transportation network can be modeled by a simple, undirected, and complete
graph 𝐺 = (𝑉, 𝐸, 𝑤), in which 𝑉 = {0, 1, 2, . . . , 𝑛 − 1} is the vertex set, 𝐸 = {{𝑥, 𝑦} | 𝑥, 𝑦 ∈ 𝑉
and 𝑥 ̸= 𝑦} is the edge set, and 𝑤 : 𝐸 → {1, 2} is a weight function. Vertex 0 represents the
central warehouse and vertices 1, 2, . . . , 𝑛 − 1 represent 𝑛 − 1 convenience stores. All the edges
in 𝐸 represent the transportation links between all the pairs of vertices in 𝑉 . The weight of
each edge represents the cost to establish the corresponding transportation link.
For ease of management, 𝑉 − {0} is partitioned into two disjoint sets, denoted by 𝑆 and 𝑈 ,
in which 𝑆 contains the convenience stores located at the main streets, and 𝑈 contains the
convenience stores located at some alleys. That is, except for vertex 0, every vertex in 𝑉
belongs to either set 𝑆 or set 𝑈 . Moreover, the weights of edges in 𝐺 are deﬁned as follows.
∙ For vertex 0
– 𝑤({0, 𝑠}) = 1 if 𝑠 ∈ 𝑆.
– 𝑤({0, 𝑢}) = 2 if 𝑢 ∈ 𝑈 .
∙ For 𝑠 ∈ 𝑆
– 𝑤({𝑠, 𝑠′}) = 2 if 𝑠′ ∈ 𝑆 and 𝑠 ̸= 𝑠′.
– 𝑤({𝑠, 𝑢}) = 1 if 𝑢 ∈ 𝑈 .
∙ For 𝑢 ∈ 𝑈
– 𝑤({𝑢, 𝑢′}) = 2 if 𝑢′ ∈ 𝑈 and 𝑢 ̸= 𝑢′.
A rooted tree is a tree with one speciﬁed vertex 𝑟 chosen as the root. For each vertex 𝑣, there is
a unique path 𝑃 (𝑣) from 𝑣 to the root 𝑟. The parent of 𝑣 is its neighbor on 𝑃 (𝑣); its childern
are its other neighbors. For a non-root vertex 𝑣 in a rooted tree 𝑇 , the depth of 𝑣 is the number
of edges in the path from 𝑣 to the root. The depth of a rooted tree 𝑇 is the maximum depth
among all the vertices in 𝑇 . To achive the goal of eﬃcient transportation, the logistics team
members devote their eﬀort to connect the central warehouse and all the convenience stores to
form a special depth-2 spanning tree 𝑇 such that the following coditions hold:
25
2021 ICPC Asia Taipei Regional
1. The root of 𝑇 is vertex 0.
2. The depth of 𝑇 is at most 2.
3. 𝑇 contains all the vertices in the original transportation network.
4. The root (i.e., vertex 0) is adjacent to exact 𝑝 vertices called hubs, and each of the
remaining vertices is adjacent to exactly one hub.
For any two vertices 𝑢 and 𝑣 in a rooted tree 𝑇 , let 𝑤𝑇 (𝑢, 𝑣) denote the weight between 𝑢
and 𝑣 in 𝑇 (i.e., the sum of the weight of edges in the path between 𝑢 and 𝑣 in 𝑇 ). Deﬁne
𝑊 (𝑇 ) = ∑︀
𝑣∈𝑉 𝑤𝑇 (𝑢, 𝑣) to be the routing cost of 𝑇 . The logistics team aims to construct
a transportation network 𝑇 with the minimum of routing cost. For convenience, we call such
a depth-2 spanning tree with the minimum routing cost as critical transportation network.
Figure 2 illustrates a toy example of the problem.
∑︀
𝑢∈𝑉
Figure 2: An example of the problem with 𝑛 = 4 and 𝑝 = 1. The original transportation
network 𝐺 is shown on the left hand side, where gray vertex represents vertex 0, white vertex
belongs to 𝑆, and black vertices belong to 𝑈 . The critical transportation network is shown on
the right hand side.
Given the original transportation network 𝐺 and a positive integer 𝑝, your task is to write
a computer program for computing the minimum routing cost of the critical transportation
network.
Input Format
The ﬁrst line of the input ﬁle contains an integer 𝐿 (𝐿 ≤ 16) that indicates the number of
test cases as follows. For each test case, the ﬁrst line contains three integers (separated by
whitespaces) representing 𝑛, |𝑆|, and 𝑝. Then it is immediately followed by a single line, which
contains |𝑆| integers (separated by whitespaces) that represent the vertices belonging to the
set 𝑆, where 𝑠 ∈ 𝑆 and 1 ≤ 𝑠 ≤ 𝑛 − 1. It guarantees the sum of |𝑆| in all testcases are at most
300, 000.
Output Format
The output contains one line for each test case. Each line contains one positive integer repre-
senting the routing cost of the critical transportation network.
26
2021 ICPC Asia Taipei Regional
Technical Specification
∙ 3 ≤ 𝑛 ≤ 1, 000, 000 for each test case.
∙ |𝑆| + |𝑈 | ≥ 𝑝.
∙ 1 ≤ |𝑆| ≤ 𝑝 ≤ 𝑛 − 1.
Sample Input 1
2
4 1 1
1
6 2 3
1 4
Sample Output 1
18
68
27
2021 ICPC Asia Taipei Regional
Almost blank page
28
2021 ICPC Asia Taipei Regional
Problem K
Insertion Array
Time limit: 3 seconds
Memory limit: 1024 megabytes
Problem Description
You are given two strings 𝑎 and 𝑏. Let 𝑙𝑒𝑛𝑎 be the length of 𝑎 and 𝑙𝑒𝑛𝑏 be the length of 𝑏.
There are 𝑙𝑒𝑛𝑏 + 1 ways to insert the string 𝑎 into the string 𝑏. Let 𝑆[𝑖] be the string generated
by inserting 𝑎 into the position in front of the 𝑖-th chacter(0-based) of 𝑏. And let 𝑆[𝑙𝑒𝑛𝑏] is just
generated by place 𝑎 after 𝑏. We call these strings as “inserted strings”. For example, when
𝑎 = “bb”, 𝑏 = “abc”, there are four insrted strings. They are 𝑆[0] = “bbabc”, 𝑆[1] = 𝑆[2] =
“abbbc”, 𝑆[3] = “abcbb”.
The “insertion array” 𝐼𝑛𝑠 of 𝑏 with respect to 𝑎 is a 0-based array of size 𝑙𝑒𝑛𝑏 + 1, which
contains a permutation of integers from 0 to 𝑙𝑒𝑛𝑏. 𝐼𝑛𝑠 describes the lexicographical order of
“inserted strings”. More formally, the array 𝐼𝑛𝑠 satisﬁes following property:
𝑖 < 𝑗 ⇔ [𝑆[𝐼𝑛𝑠[𝑖]] < 𝑆[𝐼𝑛𝑠[𝑗]] ∨ (𝑆[𝐼𝑛𝑠[𝑖]] = 𝑆[𝐼𝑛𝑠[𝑗]] ∧ 𝐼𝑛𝑠[𝑖] > 𝐼𝑛𝑠[𝑗])
In above formula, strings are compared by lexicographical order.
Now your task is calculating the “insertion array” 𝐼𝑛𝑠 of 𝑏 with respect to 𝑎. In order to avoid
large output ﬁle, just output the value of
𝑙𝑒𝑛𝑏∑︀
𝑖=0
(𝐼𝑛𝑠[𝑖] × 1234567𝑖) modulo (109 + 7).
Input Format
The ﬁrst line of the input is an integer 𝑇 denoting the number of test cases. Each test case
is in two lines, the ﬁrst line contains a non-empty string 𝑎 and the second line contains the
non-empty string 𝑏.
Output Format
For each test case, output an integer between 0 and 1, 000, 000, 006 inclusive, representing the
value of
𝑙𝑒𝑛𝑏∑︀
𝑖=0
(𝐼𝑛𝑠[𝑖] × 1234567𝑖) modulo (109 + 7).
Technical Specification
∙ 1 ≤ 𝑇 ≤ 4 × 104
∙ the sum of 𝑙𝑒𝑛𝑎 won’t exceed 2 × 106
∙ the sum of 𝑙𝑒𝑛𝑏 won’t exceed 2 × 106
∙ 𝑎 and 𝑏 are consisting of only lower case Latin letters
29
2021 ICPC Asia Taipei Regional
Sample Output 1
468235032
667196656
Sample Input 1
2
bb
abc
abaa
abab
30
2021 ICPC Asia Taipei Regional
Problem L
Leadfoot
Time limit: 1 second
Memory limit: 1024 megabytes
Problem Description
Car parking can be one of the toughest challenges when acquiring a driver’s license for many
people. The International Car Parking Competition (ICPC) is held every year for car parking
specialists around the world to join. The rules of ICPC are as follows:
∙ People who participate in ICPC are called Drivers.
∙ All Drivers keep track of their own number of Wins and Losses.
∙ All Drivers start with 0 Wins and 0 Losses initially.
∙ Two Drivers with the same number of Wins and Losses compete in a match.
∙ After a match, one Driver has the number of Wins increased by one while the other has
the number of Losses increased by one.
∙ A Driver stops competing others when reaching 𝑛 Wins or 𝑚 Losses.
∙ Drivers ﬁnish with 0 Wins and 𝑚 Losses are rewarded Leadfoot badges.
As the ICPC organizer, it is important for you to make sure all Drivers ﬁnish their tournament.
That is, you have to invite a speciﬁc number of Drivers so that everyone either ends with 𝑛 Wins
or 𝑚 Losses after multiple matches. To minimize the cost, you want to invite as few Drivers as
possible. Given 𝑛 and 𝑚, determine how many Leadfoot badges you have to prepare.
Input Format
The ﬁrst line contains a single integer 𝑘 indicating the number of competitions you are holding.
Each of the following lines contains two space separated integers 𝑛𝑖 and 𝑚𝑖 indicating the
termination conditions for each competition.
Output Format
For each competition output a single integer, the number of Leadfoot badges you have to
prepare modulo 1000000007.
Technical Specification
∙ 1 ≤ 𝑘 ≤ 105
∙ 1 ≤ 𝑛𝑖, 𝑚𝑖 ≤ 105
31
Sample Input 1
5
1 1
2 2
4 6
6 4
12 3
2021 ICPC Asia Taipei Regional
Sample Output 1
1
1
4
16
1024
32
2021 ICPC Asia Taipei Regional
Problem M
Escaping the Foggy Forest
Time limit: 1 second
Memory limit: 1024 megabytes
Problem Description
Nobi is walking in a foggy forest. He tries to locate himself using a map. The forest is divided
using vertical and horizontal lines into 𝑚 × 𝑛 regions so the map is represented by an 𝑚 by 𝑛
matrix, with rows indexed from 0 to 𝑚 − 1 and columns indexed from 0 to 𝑛 − 1. Each entry of
the matrix corresponds to a region of the forest, where the entry with row index 𝑟 and column
index 𝑐 is denoted by 𝑀 (𝑟, 𝑐). Each entry is either 1 or 0. A 1 indicates that there are very
tall trees in the region, and a 0 indicates that the region contains only bushes. It is known that
the outside of the forest is surrounded by bushes, which means that regions not speciﬁed in the
map are treated as 0s.
Nobi wants to know which region he might be in. Because the fog is heavy, Nobi can only
observe the region he stays in, the region in the front, and the region on the right
side. However, he does not know which direction he faces to. Please help Nobi to ﬁnd the
possible regions he is in, assuming that there are only four directions, “N”, “E”, “S”, and “W”.
For example, below is a 2 by 3 matrix.
Nobi observes that there are tall trees in the regions he stays in and in front of him (cor-
responding to matrix entries of 1), and the region on the right side of him has only bushes
(corresponding to a matrix entry of 0). It is possible that Nobi is in the region corresponding
to entry 𝑀 (0, 0) because 𝑀 (0, 0) = 1, and when he faces to the direction “E”, the entry in
front of him, 𝑀 (0, 1), is 1; the entry on the right side of him, 𝑀 (1, 0), is 0. The other possible
region is 𝑀 (0, 1) because 𝑀 (0, 1) = 1 and when he faces to “W”, the entries in the front is
𝑀 (0, 0) = 1; the entry on the right side is outside the map, which is treated as 0.
Input Format
The ﬁrst line of a test case contains two integers 𝑚 and 𝑛, which are the numbers of rows and
columns of the matrix, respectively. The rows of the matrix are indexed from 0 to 𝑚 − 1, and
columns are indexed from 0 to 𝑛 − 1. The following 𝑚 lines are the content of the map. Each of
33
110001 N↑ E→ S↓ W←row 0row 1column 0column 22021 ICPC Asia Taipei Regional
the 𝑚 lines contains 𝑛 integers. The last line contains three integers 𝑠, 𝑓 , and 𝑟. The number
𝑠, 𝑓 , and 𝑟 indicate what Nobi observes in the regions he stays in, in front of him, and on the
right side of him, respectively.
Output Format
Each line of the output contains two integers, which are the possible row and column indices
of the region Nobi is in, respectively. It is guaranteed that Nobi is in the forest. If there
are more than one possible regions, output the regions with smaller row index ﬁrst; for regions
with the same row index, output the one with smaller column index ﬁrst.
Technical Specification
∙ 1 ≤ 𝑚, 𝑛 ≤ 100
∙ Each entry is either 0 or 1.
∙ 𝑠, 𝑓, 𝑟 ∈ {0, 1}
Sample Input 1
2 3
1 1 0
0 0 1
1 1 0
Sample Output 1
0 0
0 1
34
