ICPC SouthWestern Europe
Regional Contest 2018
Paris, 2 December 2018
Judges and Problem Setters
• Mehdi Bouaziz (Facebook)
• Christoph Dürr (CNRS, LIP6)
• Jean-Christophe Filliâtre (CNRS, LRI)
• Louis Jachiet (CNRS, CRIStAL)
• Jacques-Henri Jourdan (CNRS, LRI)
• Vincent Jugé
• Silviu Maniu (Université Paris-Sud)
• Raphaël Marinier (Google)
• Carine Pivoteau
(Université Paris-Est Marne-la-Vallée)
• Pierre Senellart (École normale supérieure),
chief judge
(Université Paris-Est Marne-la-Vallée)
• Samuel Tardieu (Télécom ParisTech)
This problem set consists of 11 problems, on 24 pages.
This work is licensed under
Creative Commons “Attribution-
ShareAlike 4.0 International” license, except for the ICPC logo, for which
all rights are reserved.
Page intentionally left blank
2
A: City of Lights
Time limit: 1 second
Paris has been called “ville lumière” (city of lights) since the 17th century. It earned this nickname in
part because of the many city lights illuminating famous sites such as monuments, statues, churches,
or fountains.
Those public lights in Paris are numbered from 1 to N and are all on by default. A group of hackers
has gained the capability to toggle groups of lights. Every time the hackers use their program, they
cause a number i (that they cannot control) to be sent to the system controlling the city lights. The
lights numbered i, 2i, 3i, and so on (up to N) then change state instantly: lights that were on go off,
and lights that were off go on.
During the night, the hackers use their programs k times. What is the greatest number of lights that
are simultaneously off at the same time?
Input
The input comprises several lines, each consisting of a single integer:
• The ﬁrst line contains the number N of lights.
• The second line contains the number k of uses hackers’s program.
• The next k lines contain a number i sent to the system controlling the lights.
Limits
• 1 (cid:54) N (cid:54) 1 000 000;
• 1 (cid:54) k (cid:54) 100;
• 1 (cid:54) i (cid:54) N.
Output
The output should consist of a single line, whose content is an integer, the greatest number of lights
that are simultaneously off at the same time.
3
Sample Input
10
4
6
2
1
3
Sample Output
6
Sample Explanation
We start with a group of 10 lights which are all on.
1
2
3
4
5
6
7
8
9
10 ← 0 light is off
The hackers send the number 6: light 6 is toggled.
1
2
3
4
5
6
7
8
9
10 ← 1 light is off
They then send the number 2: lights 2, 4, 6, 8, and 10 are toggled.
1
2
3
4
5
6
7
8
The number 1 is then sent: all lights are toggled.
1
2
3
4
5
6
7
8
9
9
10 ← 4 lights are off
10 ← 6 lights are off
They end up sending the number 3: lights 3, 6, and 9 are toggled.
1
2
3
4
5
6
7
8
9
10 ← 3 lights are off
The maximum number of lights off at the same time was 6.
4
B: Blurred Pictures
Time limit: 2 seconds
Damon loves to take photos of the places he visits during his travels, to put them into frames. All
of his photos are in a square format of N x N pixels. He brought back beautiful pictures of the many
monuments in Paris, such as the Eiffel Tower or the Louvre, but unfortunately, when he got back home,
he realized that all his pictures were blurred on the edges. Looking closely, Damon realizes that he can
easily distinguish the blurred pixels from the “good” (i.e., non-blurred) ones and that, luckily, all the
non-blurred pixels are connected in such a way that any horizontal or vertical line drawn between
two non-blurred pixels goes only through non-blurred pixels. In order to get the best from his failed
pictures, he decides to cut out the biggest possible picture without any blurred pixel from each of his
photos. And since his frames are all squares, for aesthetic reasons, the cut-out pictures have to be
squares too. Damon does not want his pictures to be tilted so he wants the sides of the cut-outs to be
parallel to the sides of the original picture.
Important Note
• In the input picture, each row and each column has at least one non-blurred pixel.
• In any two consecutive lines, there are at least two non-blurred pixels in the same column.
Input
The input comprises several lines, each consisting of integers separated with single spaces:
• The ﬁrst line contains the length N, in pixels, of the input photo;
• Each of the next N lines contains two integers ai and bi, the indices of the ﬁrst (ai) and the last
(bi) non-blurred pixel on the i-th line.
Limits
• 0 < N (cid:54) 100 000;
(cid:54) bi < N.
• 0 (cid:54) ai
5
Output
The output should consist of a single line, whose content is an integer, the length of the largest square
composed of non-blurred pixels inside the picture.
Sample Input 1
3
1 1
0 2
1 1
Sample Output 1
1
Sample Input 2
8
2 4
2 4
1 4
0 7
0 3
1 2
1 2
1 1
Sample Output 2
3
6
C: Crosswords
Time limit: 2 seconds
In order to attract more tourists in Paris, Anne wants to organize a huge sound and light show at
night on the facades of the Louvre palace. The facades are showing windows on several levels, and
the windows are also vertically aligned. So Anne has the idea of displaying giant letters through the
windows, one per window, so that it forms words both horizontally and vertically.
On a given facade, windows are organized on a rectangular grid with N rows and M columns. Anne
has gathered a list of A of N-letter words and a list of size B of M-letter words. She is wondering how
many ways there are to display simultaneously N words of length M horizontally and M words of
length N vertically on that grid.
Input
The input consists of the following:
• The ﬁrst line contains two integers N and A separated with a single space.
• The second line contains two integers M and B separated with a single space.
• The next A lines contains N-letter words, one per line.
• The next B lines contains M-letter words, one per line.
Limits
The input satisﬁes 2 (cid:54) N, M (cid:54) 4 and 1 (cid:54) A × B (cid:54) 1 008 016.
Words are taken from the English dictionary. Each of the two lists contains no repetition. Words
consist of lowercase letters between ‘a’ (ASCII code 97) and ‘z’ (ASCII code 122).
Words from the ﬁrst list will be displayed vertically, from top to bottom. Words from the second list
will be displayed horizontally, from left to right. The same word can be used several times to build a
grid, i.e., in several columns (resp., rows) if it belongs to the ﬁrst (resp., second) list of words.
When N = M, it is not allowed to use words from the ﬁrst list horizontally (unless they appear in
the second list as well), or words from the second list vertically (unless they appear in the ﬁrst list as
well).
Output
The output should consist of a single line, whose content is an integer, the total number of distinct
word grids.
7
Sample Input 1
3 4
4 5
war
are
yes
sat
says
area
test
ways
rest
Sample Output 1
2
Sample Explanation 1
The solutions are:
Sample Input 2
3 7
3 7
ran
age
now
its
the
set
ago
ran
age
now
its
the
set
ago
s
a
t
a y
e
r
s
e
s
a
t
w a y
e
r
a
s
e
r
s
a
t
Sample Output 2
2
Sample Explanation 2
The solutions are:
8
i
s
t
t h e
t
e
s
n
a
r
o
g
a
n o w
D: Monument Tour
Time limit: 1 second
A tour operator proposes itineraries consisting of visits of N monuments and museums in Paris,
modeled as a grid. The way the tour operates is the following: The bus enters the city from the west
(on any street) and traverses the city, taking a left or a right turn to visit monuments when needed,
returning to the same eastbound road it used to enter the city, and so on until it exits the city via the
east.
A tour in a 6 × 5 grid city might look like the ﬁgure above. On the ﬁgure, the bus enters the city at
coordinate (0, 2) (we consider (0, 0) to be the northwest corner of the city), ﬁrst visits the monument
at (1, 2) (already on the main road), takes a left turn and visits the monument at (1, 0), returns to the
main road and moves east, takes a right turn and visits the monument at (2, 4), returns to the main
road, visits the monument at (4, 2) (again on the main road), and then exits the city at coordinate (5, 2).
The bus operator counts that the traversal of one block costs 1 unit of gas. For the example above,
the cost is thus 5 + 2 × 2 + 2 × 2 = 13 units of gas.
Your task is to help the tour operator choose which eastbound road the bus should travel through,
so that the cost of the tour is minimized while visiting all N monuments.
Important Notes
• The bus operator is not allowed to return to a different, parallel, eastbound road; they have to
use the same road as the one by which they entered the city.
• More than one monument can be present at the same coordinate.
Input
The input comprises several lines, each consisting of integers separated with single spaces:
• The ﬁrst line contains the number X of northbound streets and the number Y of eastbound
streets.
• The second line contains the number N of monuments the tour needs to visit.
• The next N lines each contain the coordinates xi and yi of each monument.
9
Limits
• 1 (cid:54) X, Y (cid:54) 100 000;
• 1 (cid:54) N (cid:54) 100 000;
• 0 (cid:54) xi < X, 0 (cid:54) yi < Y.
Output
The output should consist of a single line, whose content is an integer, representing the minimal cost
of a tour.
Sample Input 1
6 5
4
1 0
1 2
2 4
4 2
Sample Output 1
13
Sample Input 2
5 7
9
0 0
0 2
0 3
2 2
2 3
3 2
4 3
4 4
4 6
Sample Output 2
20
10
E: Rounding
Time limit: 2 seconds
You decided to stay an extra day in Paris visiting favorite places of Parisians around Télécom
ParisTech. You want to collect information about these favorite places, but asking people to ﬁll in
surveys is less fun than coding. For this reason, you asked the Parisian Agency for Really Imprecise
Surveys to do it for you. You sent them a list of the P places you were interested in.
After surveying exactly 10 000 persons and asking them their favorite place (among these P places),
the agency has just sent you the results. All persons surveyed answered the question. Unfortunately,
the agency rounded the percentage results to the nearest integer, using the following formula: result =
(cid:4)original\_value + 1
(cid:5) . In particular, decimal values of .50 are rounded up.
But since 10 000 persons were surveyed, you should have been able to get percentage values precise
to the second decimal. What a loss of precision! You want to know the range in which each original
result could be.
2
Input
The input comprises several lines:
• The ﬁrst line consists of an integer P.
• Each of the following P lines consists of the name of a place followed by an integer i, separated
with a single space.
Limits
• 1 (cid:54) P (cid:54) 10 000;
• the name of a place is a string of between 1 and 20 characters among Latin alphabet letters
(‘A’ to ‘Z’ and ‘a’ to ‘z’) and the underscore character (‘\_’);
• no two names are the same;
• 0 (cid:54) i (cid:54) 100.
Output
If the results given by the agency are not consistent, print a single line with the word IMPOSSIBLE.
Otherwise the output should consist of P lines, each of them should consist of the name of a place
followed by a single space and two numbers, the smallest and the largest percentage values that place
could have had in the original results, as ﬂoating-point numbers with two decimals separated with a
11
single space (each number must have at least one digit before the decimal point, even if it is 0, and
exactly 2 decimals, even if the trailing ones are 0). The places must be in the same order as in the
input.
Sample Input 1
4
Catacombes 32
Cite\_Universitaire 22
Arenes\_de\_Lutece 26
Observatoire 19
Sample Output 1
Catacombes 31.53 32.49
Cite\_Universitaire 21.53 22.49
Arenes\_de\_Lutece 25.53 26.49
Observatoire 18.53 19.49
Sample Input 2
7
Aqueduc\_Medicis 11
Parc\_Montsouris 40
Place\_Denfert 10
Hopital\_Sainte\_Anne 4
Butte\_aux\_cailles 20
Cite\_florale 12
Prison\_de\_la\_Sante 0
Sample Output 2
Aqueduc\_Medicis 11.06 11.49
Parc\_Montsouris 40.06 40.49
Place\_Denfert 10.06 10.49
Hopital\_Sainte\_Anne 4.06 4.49
Butte\_aux\_cailles 20.06 20.49
Cite\_florale 12.06 12.49
Prison\_de\_la\_Sante 0.06 0.49
Sample Input 3
2
Catacombes 50
Arenes\_de\_Lutece 49
Sample Output 3
IMPOSSIBLE
12
F: Paris by Night
Time limit: 15 seconds
During her trip to Paris for SWERC, Morgane graded every monument she visited. On this last
night of the week, she plans to go in some hot-air balloon and take two 180° panoramic photographs
of the city, thereby getting a perfect 360° view. She would like both photographs to be approximately
as nice as each other.
Hence, she will proceed as follows. She chooses two monuments, that we will call the boundary
monuments, and asks the balloon pilot to go between these monuments. From there, she takes two
180◦ pictures: each picture shows one side of Paris, both sides being delimited by the two boundary
monuments. Each picture receives a grade, which is the sum of the grades of the monuments that it
shows, including the boundary monuments on both pictures. Finally, if the pictures have grades A
and B, the goal of Morgane is to minimize the difference between A and B (in absolute value).
The visibility from the balloon is such that all monuments can be seen in either of the two pho-
tographs.
You must assist Morgane in choosing appropriate boundary monuments. In order to do this, you
are given a list of the monuments. For every monument visited by Morgane, this list contains a line
which indicates the Cartesian coordinates of the monument location, along with the monument’s
grade. You should give the minimal possible difference, among all pairs of pictures that Morgane may
take, between the grades of the two pictures.
Important Note
Morgane was so precise at locating every monument that no three monuments are on a same straight
line.
Input
The input comprises several lines, each consisting of integers separated with single spaces:
• the ﬁrst line contains the number N of monuments;
• each of the N next lines contains three integers associated with each monument: the X coordinate,
the Y coordinate and the grade G of the monument represented on that line.
Limits
• 2 (cid:54) N (cid:54) 4 000;
• 0 (cid:54) X, Y (cid:54) 1 000 000 000 and 1 (cid:54) G (cid:54) 1 000 000 000.
Output
The output should consist of a single line, whose content is an integer, the minimal difference (in
absolute value) between the grades of a pair of photographs that Morgane may take.
13
Sample Input
8
0 0 10
1 1 2
2 1 3
3 2 7
2 3 8
5 2 5
1 5 12
4 5 14
Sample Output
2
14
G: Strings
Time limit: 2 seconds
Gustave is an artist. His last project is to wrap the Eiffel Tower with a very long strip of fabric on
which messages from people from all over the world are written. Obviously, the strip has to be very,
very long and Gustave came up with the following way of building it. He starts with a string on which
all the messages are written. Then he repeatedly builds other strings, either by concatenating copies of
two strings, or by making a copy of a section of consecutive characters from another string.
Once Gustave is happy with the ﬁnal string he gets, he contacts a company to have the string printed
on a strip of fabric. Being meticulous, Gustave does not want the company to make a single mistake.
He thus computes a checksum out of his string and has the company do the same computation as a
veriﬁcation.
Input
The input consists of the following lines:
• The ﬁrst line contains an integer N.
• The next line contains a string S(0) of lowercase alphabetic characters between ‘a’ and ‘z’.
• The next N − 1 lines contain instructions to build strings S(1), ..., S(N − 1). The instruction to
build string S(i) is either:
– “SUB x lo hi” with x, lo, hi integers such that 0 (cid:54) x < i and 0 (cid:54) lo (cid:54) hi (cid:54) length(S(x)),
or
– “APP x y” with x, y integers such that 0 (cid:54) x, y < i.
Instruction “SUB x lo hi” means that S(i) is formed using (a copy of) characters of S(x) from
index lo (inclusive) to hi (exclusive). Characters are numbered starting from 0.
Instruction “APP x y” means that S(i) is formed by concatenating copies of strings S(x) and S(y)
in that order, i.e., with S(x) coming ﬁrst then S(y).
15
Limits
• 1 (cid:54) N (cid:54) 2 500;
• 1 (cid:54) length(S(0)) (cid:54) 1 000;
• the length of any string S(i) will never exceed 263 − 1.
Output
The output should consist of a single line, whose content is an integer, the sum of all ASCII codes of
the characters of the ﬁnal string S(N − 1), modulo 1 000 000 007.
Sample Input
3
foobar
SUB 0 0 3
APP 1 1
Sample Output
648
16
H: Travel Guide
Time limit: 6 seconds
Paris counts many hotels. Some are very close to the Orly airport, which is very useful to spend a
night before an early ﬂight. Some are very close to the Notre-Dame cathedral which allows tourists to
walk around the “Île Saint-Louis” at dawn and enjoy the banks of the Seine. Finally, some are closer to
the Disneyland Paris resort which is the most visited tourist attraction. Travelers who come to Paris
usually want to stay near these three main Points Of Interest (POIs): Orly, Notre-Dame, and Disneyland.
You are employed by a travel agency and your manager Anna wants to prepare a list of hotels to
include in her new travel guide. Her guide contains one entry per station of the metropolitan network.
Anna notices that some stations do not have a convenient location with respect to the distance to the
three POIs and therefore her guide should not contain a hotel section for such “useless” stations.
Anna considers that a station is useless when another station is closer to all the POIs. Formally a
station A is useless when there exists another station B such that B is at least as close to the three POIs
as A is and B is strictly closer than A to at least one of those POIs. A station is useful if it is not useless.
Anna asks you how many stations in her guide will have a hotel section. To compute this list you
are given the plan of the metropolitan network. The plan of the metropolitan network is an undirected
weighted graph. In this graph, each node corresponds to a station (note that each POI is also a station);
each edge links two stations and takes a certain time to be traversed in either direction. This graph is
connected and the distance between any two stations is the lowest total time of a path between the
two nodes.
Input
The input comprises several lines, each consisting of integers separated with single spaces:
• The ﬁrst line consists of the number N of nodes and the number E of edges.
• Each of the following E lines describes an edge with three integers A, B, and W:
– A and B are the endpoints of the edge (numbered from 0 to N − 1);
– W is the weight of the edge.
In the graph:
• Orly corresponds to the station 0;
• Notre-Dame corresponds to the station 1;
• Disneyland corresponds to the station 2.
Limits
• 4 (cid:54) N (cid:54) 100 000;
• E (cid:54) 500 000;
• 1 (cid:54) w (cid:54) 100.
17
Output
The output should consist of a single line, whose content is an integer, the number of useful stations.
Sample Input 1
5 4
0 3 1
1 3 1
2 3 1
4 3 1
Sample Output 1
4
Sample Explanation 1
This graph is depicted on the right with Gare du Nord as node 3 and
La Défense as node 4.
In this graph, four stations are useful: Orly,
Disneyland, Notre-Dame and Gare du Nord. The stations corresponding
to Orly, Disneyland, Notre-Dame are the closest stations to themselves.
All stations have a POI at distance 2 except for Gare du Nord, which
is at distance 1 to all POIs. Finally, La Défense is useless because it is
at distance 2 from all POIs. For instance, Orly is as close as La Défense
to Notre-Dame and Disneyland but strictly closer to Orly and thus Orly
witnesses that the station La Défense is useless.
Sample Input 2
5 6
0 3 1
1 3 1
2 3 1
4 3 1
0 1 1
0 2 1
Sample Output 2
3
Sample Explanation 2
In this graph (depicted on the right), three stations are useful: Orly,
Disneyland, and Notre-Dame. The stations corresponding to Orly, Disney-
land, Notre-Dame are the closest stations to themselves. All stations have
a POI at distance 2 except for Gare du Nord, which is at distance 1 to all
POIs, and Orly which is at distance 1 to all POIs but at distance of 0 to
itself. Therefore Gare du Nord is useless.
18
Notre-DameGare du Nord 1 La Défense 1 Disneyland 1 Orly 1 Notre-DameGare du Nord 1 La Défense 1 Disneyland 1 Orly 1 1 1 I: Mason’s Mark
Time limit: 4 seconds
A mason’s mark is a symbol often found on dressed stones in buildings and other public structures.
As Peter walks with his camera through Paris, he notices these marks on the wall of the Tour Jean-
Sans-Peur. Every stone has one of the marks A, B or C, which are quite visible. He makes a black and
white photo and observes :
• The picture shows stones, and every stone contains exactly one mark.
• All marks have one of the following shape with x and y being arbitrary strictly positive integers,
and possibly different for each mark. Note that marks are surrounded by white pixels, and that
marks cannot be rotated.
• The picture contains some noise, which are black pixels surrounded by 8 white pixels.
• There are 3 kinds of black pixels, corresponding respectively to the noise, the mason’s marks,
and the region around the stones.
• Every white pixel belongs to the surface of a stone and some of them also belong to the interior
of a mark.
• The white pixels belonging to the surface of the same stone but not belonging to the interior
of the mark are all connected with respect to vertical and horizontal adjacency. However the
19
xyxxyxy11x11xyx11xyx11surface of a stone may be non-convex.
• The black pixels of the region around the stones are connected with respect to vertical, horizontal,
diagonal, and anti-diagonal adjacency, which means that you can go from any black pixel of the
region around the stones to any other such pixel by moving from one pixel to one of its eight
adjacent pixels. All pixels of the border of the picture are black and belong to this region.
You are given a rectangular matrix representing a picture made by Peter. The ‘#’ character represents
a black pixel and the ‘.’ character a white pixel. You should count how many stones are on the picture
with the respective letters A, B, and C.
Input
The ﬁrst line contains two integers W and H. The next H lines each contain a string of length W. The
strings are composed of ‘.’ and ‘#’.
Limits
• 7 (cid:54) W (cid:54) 1 000;
• 9 (cid:54) H (cid:54) 1 000.
Output
The output should consist of a single line, whose content is three integers A, B, and C separated with
single spaces, indicating the number of stones with the respective marks A, B, and C.
Sample Input
26 15
##########################
##........######......#..#
#...###....#####..#......#
#...#.#....####.........##
#...###.....##....#####..#
#...#.#.....#.....#####..#
#...###.....#.....##.##..#
#........#..#.#...#####..#
#..###......#.....#####..#
#..#........#...#.##.##..#
#..#........#.....##.##..#
#..#...#.#..#...#.##.##..#
#..###......#............#
###....#....##....##.....#
##########################
Sample Output
1 1 0
Sample Explanation
There are black pixels forming a letter C. These pixels however belong to the region around the stones
and do not form a mark, since they are not surrounded by white pixels.
20
J: Mona Lisa
Time limit: 2 seconds
The Louvre museum hosts one of the most famous paintings ever made: Mona Lisa, painted by
Leonardo da Vinci in the 16th century.
The painting is enclosed in a rock-solid glass chamber that can only be opened with 4 secret codes
that need to be entered on 4 different keypads. The head of the museum thinks that this system is
unbreakable, and your task is to prove her wrong.
To help you, a friend reverse-engineered the system. When a code (represented by a positive
integer C) is entered on a keypad, the keypad sends the C-th value produced by a random number
generator to a central computer. The central computer only considers the N least signiﬁcant bits of the
4 pseudo-random values it receives from the 4 keypads. It computes their bitwise XOR (exclusive or),
and opens the glass chamber if the result is 0. The pseudo-random number generator is described at
the end of the problem statement.
Another friend found the pseudo-random seeds used by each keypad. With all this information,
you think than you can retrieve the 4 secret codes unlocking Mona Lisa.
Input
The input comprises two lines, each consisting of integers separated with single spaces:
• The ﬁrst line contains the integer N.
• The second line contains the four integer seeds.
Limits
• 1 (cid:54) N (cid:54) 50;
• each seed is between 0 and 264 − 1.
Output
The output should consist of a single line, whose content is 4 integers, the 4 secret codes, separated
with single spaces. Each code must be less than 100 000 000. It is guaranteed that at least one solution
will exist. Multiple solutions may exist, in which case they will all be accepted.
Pseudo-Random Generator
The pseudo-random generator is described next in each programming language. You can expect that
this pseudo-random generator is not biased in any way.
21
C/C++
typedef unsigned long long uint64;
uint64 state[2] = { seed, seed ^ 0x7263d9bd8409f526 };
uint64 xoroshiro128plus(uint64 s[2]) {
uint64 s0 = s[0];
uint64 s1 = s[1];
uint64 result = s0 + s1;
s1 ^= s0;
s[0] = ((s0 << 55) | (s0 >> 9)) ^ s1 ^ (s1 << 14);
s[1] = (s1 << 36) | (s1 >> 28);
return result;
}
The i-th value of the pseudo-random sequence is the result of the i-th application of xoroshiro128plus
on ‘state’.
Java
long[] state = { seed, seed ^ 0x7263d9bd8409f526L };
long xoroshiro128plus(long[] s) {
long s0 = s[0];
long s1 = s[1];
long result = s0 + s1;
s1 ^= s0;
s[0] = ((s0 << 55) | (s0 >>> 9)) ^ s1 ^ (s1 << 14);
s[1] = (s1 << 36) | (s1 >>> 28);
return result;
}
The i-th value of the pseudo-random sequence is the result of the i-th application of xoroshiro128plus
on ‘state’.
Python 2 / Python 3
state = [seed, seed ^ 0x7263d9bd8409f526]
def xoroshiro128plus(s):
s0, s1 = s
result = (s0 + s1) % 2\*\*64
s1 ^= s0;
new\_state = [(((s0 << 55) | (s0 >> 9)) ^ s1 ^ (s1 << 14)) % 2\*\*64,
((s1 << 36) | (s1 >> 28)) % 2\*\*64]
return result, new\_state
The following loop yields the pseudo-random sequence starting from its ﬁrst value:
while True:
result, state = xoroshiro128plus(state)
yield result
Sample Input
50
3641603982383516983 445363681616962640 868196408185819179 1980241222855773941
Sample Output
287 17609 122886 59914
22
K: Dishonest Driver
Time limit: 6 seconds
When you arrived at Charles de Gaulle airport, you naively accepted a ride to Paris by an unautho-
rized driver who offered you “competitive prices”. The end result was a disaster: not only was the
price extremely high, but the driver made the trip much longer than necessary in order to justify that
price.
You noticed the scam because you were traveling several times by the same place: indeed, you have
such a good memory that you can remember very well the path you followed, including each of the
loops that your scammer forced you to take.
Now, you are at the police station to ﬁll a complaint against this driver and an ofﬁcer asks you to tell
your story. She even asks you to give all the details of the path you took. Because you do not want to
lose yet another couple of hours in doing so, you decide to give a compressed version of it.
Suppose you remember you traveled through places A, B, C, D, A, B, C, D. In this case, you prefer
telling the ofﬁcer “I followed twice the path ABCD”, rather than “I followed the path ABCDABCD”. Given
that your path repeated the same sequence of places, this will signiﬁcantly shorten your statement,
without missing any detail.
More precisely, you have to write a program that takes as input the list of places you traveled
through, and which returns the size of the shortest compressed form of this path. Such a compressed
path can either be:
• a single place through which you traveled, called an “atomic path”;
• the concatenation of two compressed paths;
• the repetition of a compressed path, i.e., (C)n, meaning that you traveled through the path
described by C, n times in a row.
The size of a compressed path is deﬁned as the number of atomic paths it contains.
Input
The input consists of two lines:
• The ﬁrst line contains one integer, N, the length of the path.
• The second line contains the path, described as a string of size N. Each location is described by
an alphanumeric character: either a digit (from ‘0’ to ‘9’), a lowercase letter (from ‘a’ to ‘z’) or an
uppercase letter (from ‘A’ to ‘Z’).
Limits
0 < N (cid:54) 700
23
Output
The output should consist of a single line, whose content is an integer, the size of the shortest com-
pressed path.
Sample Input 1
22
aaabaaabccdaaabaaabccd
Sample Output 1
4
Sample Explanation 1
The shortest compressed form of the path is (((a)3b)2(c)2d)2. The atomic paths it contains are a, b, c
and d. Hence, it has size 4.
Sample Input 2
4
aaba
Sample Output 2
3
Sample Explanation 2
The shortest compressed form of the path is (a)2ba. The atomic paths it contains are a, b, and a. Hence,
it has size 3.
24
