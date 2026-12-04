# Exact wall thicknesses of three and eight for ordinary polygons, and uniform Heesch bounds for polyiamonds


## The problem and the result

A corona is a layer of congruent tiles surrounding a preceding patch. Here the central tile is layer zero, each new tile touches the preceding layer, tile interiors are disjoint, and the preceding patch lies in the interior of the new union. For the positive certificates every prefix is a closed disk. Reflections, translations and all rotations are permitted. The Heesch number is the maximum number of complete layers, with infinite value for a tile that covers the plane. The classical question asks for a tile with finite Heesch number at least seven.

Bašić exhibited a Heesch-six figure made from hexagons and triangular regions [1]. Kaplan computed the Heesch numbers of small unmarked polyforms, including polyiamonds through 24 elementary triangles [2]. For comparison, prescribed edge symbols change which edge contacts are allowed [3]. We use the hexagon-and-flag arrangement to *construct* two ordinary straight polygons. Their boundary geometry alone forces a common grid for every finite corona; the definition imposes no prescribed colors or edge matches. The finite-patch assertion also settles a point different from whole-plane alignment for polyforms [4], since the outer boundary of a finite patch permits contacts that would be impossible to extend globally.

For each integer $n\ge8$ the two polygons $T_n^+$ and $T_n^-$ have areas $24n+3$ and $24n-3$ in unit triangles. Both admit six coronas and both have finite Heesch number. Every achievable depth $k$ satisfies
$$\left(1+\frac{1}{4n}\right)^k\le9n(k+1)^2,\qquad k<\lceil40n\log(4n)\rceil.$$
The exact Euclidean value is six for $6\le n\le27$ in the plus family and $6\le n\le24$ in the minus family. The shapes are pairwise nonsimilar. The shortest one, of area 141, has a six-layer disk of 172 tiles. Its maximum wall thickness is exactly eight. An explicit periodic wall realizes all eight bands, which resolves the greater-than-four existence question of Friedman and Nandakumar [5]. Our first convex pentagon has maximum thickness exactly three. The second gives an independent affirmative example for the convex question and has an elementary corner-count obstruction. We prove the uniform bounds $6\le H(T_n^+)\le9$ and $6\le H(T_n^-)\le10$ for both entire rod families.

## A convex pentagon of exact thickness three

Put $t=\sqrt[3]{2}$ and write $(x,Y)$ for the Euclidean point $(x,Y/\sqrt3)$. The five vertices are $(0,0),(1,0),(1-t^2/2,t+t^2/2-1),(1/2-t,3/2),(-t/2,(2-t)/2)$. The first three edges have unit length and the last two have squared length $1/(1+t)$. Eight isometries modulo a single translation give three adjoining strips, with 3, 2, and 3 pentagons per period. The four interfaces have 6, 3, 3, and 6 edges. Each is a simple primitive loop on the quotient cylinder. An exact calculation in the real cubic field verifies disjoint interiors, opposite winding numbers, and positive separation of each lifted strip's two boundary lines. A middle-band tile also has a strict finite disk corona.

The entire upper bound comes from two fully surrounded tiles. An exact angle census gives four complete corner multisets, AAB, EEE, BBCDD, and BBBDDE. No combination sums to a straight angle. An edge of a fully surrounded pentagon must therefore match a whole edge of its neighbor. At each root vertex, record the shared incoming and outgoing edges and consume one multiset. Ignore all intermediate radial edge lengths and any overlap away from the root. Closing these conditions around the pentagon leaves just two lists of direct edge-neighbors.

| Endpoints in the neighboring tile across root sides | AB | BC | CD | DE | EA |
|---|---|---|---|---|---|
| First list | BA | AB | BC | DE | EA |
| Second list | BA | AB | DC | DE | EA |

For two surrounded neighbors, the lists must agree at their shared edge. The four potentially mutual matches occur on AB, CD, DE and EA. Exact separating axes rule out the last two because some of the two centers' prescribed neighbors overlap in their interiors. The only remaining relative motions are the half-turns about the midpoints of AB and CD. A separate calculation that retains all 48 local stars confirms the same two motions.

These half-turns generate an infinite dihedral group, and its two-generator adjacency graph is a path. An even nonbacktracking word translates by a nonzero multiple of twice the difference of the two midpoints. An odd word is a half-turn, which cannot fix a strictly convex pentagon. Thus the graph of positive-edge contacts between fully surrounded tiles has no cycle. Inside four adjoining walls, a vertex on the common boundary of the middle two bands would be surrounded by fully enclosed tiles. Their consecutive contacts around that vertex would give a cycle. Likewise, two coronas would require the central pentagon to meet five fully surrounded edge-neighbors, while the classification allows at most two.

The pentagon is the $n=2$ member of Sugimoto's Category 12 [6]. The middle-strip root has nine neighbors and an outer cycle of 22 edges, giving an independent strict first-corona witness.

![The cubic pentagon, its two half-turn centers and a three-band wall](supplement/convex12-thickness.png)

Figure 1. The marked midpoints determine all possible edge contacts between two completely surrounded tiles. The wall on the right repeats by one translation.

## A second convex pentagon with a three-band wall

Put $r=\sqrt2$ and $h=\sqrt{4r-5}$. A pair $(x,y)$ below denotes the Cartesian point $(x,hy)$. In this chart the five vertices in counterclockwise order are

$$
 A=(0,0),\quad B=(1,0),\quad C=(-10+8r,4-2r),\quad
 D=(-5/2+2r,3/2),\quad E=(-2+r,1).
$$

Four sides have length one, and $|CD|^2=17r-23$. The turns are strictly convex. The angles satisfy $2A+B=2D+E=2C+B+E=A+3E=2\pi$. This identifies the pentagon in the $(m,n)=(0,3)$ row of Sugimoto's Category 4 [6], with approximate angles $125.86,108.28,86.83,140.98,78.05$ degrees.

Take period $P=(-8+5r,4)$ in these coordinates. A pose in the certificate consists of $(s,a,b,u,v)$ and sends $(x,y)$ to

$$
 (a x - s h^2 b y+u,\ b x+s a y+v),\qquad
 s\in\{-1,1\},\quad a^2+h^2 b^2=1 .
$$

All pose coefficients belong to $\mathbb Q(\sqrt2)$. The file `convex-wall-three-exact.json` lists ten poses and partitions them in order into bands of four, three, and three pentagons. Translating the poses by every integer multiple of $P$ gives the complete wall.

![Pentagon and three periods of its three-band wall](supplement/convex-wall-three.png)

Figure 2. The three colors follow the three consecutive bands. The horizontal arrow spans one period.

### Verification of the three bands

On the cylinder modulo $P$, apply a separating-axis test to every pair of pentagons and every translate whose vertical projection can touch. No interiors intersect. In each band, split edges at every incident vertex and cancel all internal segments. The tiles are edge-connected, the Euler characteristic is zero, and exactly two disjoint simple boundary cycles remain. Both cycles wind once around the cylinder. Each consecutive pair of bands shares the entire intervening cycle. The four distinct cycles have respectively 5, 5, 4 and 5 edges along the three bands. They share no vertices. The exact nonintersection tests and subdivision exclude crossings inside edges.

Each band therefore fills an annulus on the cylinder and lifts to a connected strip bounded by two proper polygonal lines. Its two complementary components are simply connected. Their separation is positive because the two interface cycles are disjoint and compact on the cylinder. The three strips meet the definition of adjoining walls. A chain with zero-based tile indices 1, 0 and 3 crosses both outside boundaries, with contacts at vertices included. Such a chain must enter each positive-width band in any decomposition of this same arrangement. Its thickness is exactly three. Since a thickness-five wall implies two coronas by the lemma of Friedman and Nandakumar, the maximum thickness over all arrangements of this pentagon is either three or four.

### A direct obstruction to a plane tiling

Let the corner weights at $A,B,C,D,E$ be $1,-2,2,1,-2$. Each tile contributes total weight zero. Every angle exceeds $\pi/3$. Direct multiplication of the five exact complex directions of the corner angles yields all straight and full vertex options. No multiset of up to two corners makes a straight angle. The only multisets of at most five corners that can have sum $2\pi$ are $AAB$, $DDE$, $AEEE$, and $BCCE$. Their weights are $0,0,-5,0$ respectively. The absence of a straight sum forces a plane tiling to be edge-to-edge.

For completeness, the finite test requiring every tile to touch an $AEEE$ vertex uses only the four multisets and the side lengths. At a root vertex with label $i$, select one multiset containing $i$ and remove that occurrence. Order the remaining corner labels in either orientation, requiring each pair of consecutive tiles to have the same length on their common ray. Require the last radial side to match the next root side. The neighbor on a root edge must present consecutive labels, in one consistent orientation, at the two endpoints. Closing these choices around the five root edges gives 16 possibilities, each with exactly one $AEEE$ vertex on the root. The enumeration allows all records passing these necessary conditions, including any record that might fail a more distant geometric test.

Consider all tiles meeting a Euclidean disk of radius $R$. Their total weight is zero. All but $O(R)$ of these tiles have their corners and all corner neighbors well inside the patch. This follows from the fixed diameter and positive area of the tile, since every boundary tile fits in an annulus of bounded width. The number of tiles in the inner disk is $\Omega(R^2)$. Every such tile touches a vertex of weight $-5$, and such a vertex meets four tiles. The resulting negative weight grows quadratically in $R$, while incomplete boundary vertices contribute at most $O(R)$. This contradicts the zero total. The argument permits arbitrary translations, rotations and reflections.

The verifier tests potential angle sums by taking the complex numbers given by the dot and oriented cross products of consecutive edge vectors. The positive normalization factors can be omitted. A real product detects a multiple of $\pi$, and its sign distinguishes even from odd multiples. Comparing in $\mathbb Q(\sqrt2)$ suffices for convexity, overlap, and every coordinate equality.

## The eight-band wall

Friedman and Nandakumar define a wall as a simply connected region tiled by infinitely many congruent copies of a prototile. Its complement has two simply connected components a positive distance apart. Thickness measures how many walls can be successively joined along their boundaries. They exhibited a non-tile of thickness number four. Their first further question asks whether a non-tile can form a thicker wall. [5]

**Theorem.** The unmarked 141-triangle polyiamond certified to have Euclidean Heesch number six has wall thickness number exactly eight.

**Construction.** Use the triangular-lattice basis (1,0), (1/2,√3/2). The prototile is given by a starting vertex and a cyclic word of unit edge directions. This is the same boundary word and origin as in the six-corona certificate, which allows rotations, reflections and translations and establishes that this tile cannot tile the plane. Our packing repeats by the axial vector (70,70), of Euclidean length 70√3. The counts of tile orbits and boundary edges are as follows.

| Band, in order | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tile orbits | 18 | 18 | 17 | 20 | 26 | 28 | 32 | 31 |
| Edges on preceding boundary | 314 | 360 | 406 | 399 | 391 | 419 | 481 | 405 |
| Edges on following boundary | 360 | 406 | 399 | 391 | 419 | 481 | 405 | 372 |

**Proof.** Work on the quotient cylinder under the indicated translation. Fill the prototile by winding number, then apply the isometry of every tile orbit. All 26,790 resulting unit triangle orbits have disjoint interiors. In each band the triangles form a connected set by full-edge adjacency. Cancel all internal edges. What remains has two components, each a simple cycle whose lift travels exactly one period. Every consecutive pair of bands has a full cycle in common, and the nine distinct cycles share no vertex. Since they follow lattice edges, the cycles are pairwise disjoint.

A band therefore fills the closed annulus between its two cycles. Its lift is connected because either cycle generates the translation group. Each lifted band is a closed strip between two properly embedded polygonal lines. Its two complementary components are simply connected. The disjoint compact cycles on the cylinder have positive separation, which also separates their lifts. Thus the eight bands are walls and their full-boundary joins give the claim. ∎

The minimum number of tiles in a chain from one outer boundary to the other is eight, counting every contact at a vertex. One lifted chain passes through zero-based orbit indices 174, 157, 118, 98, 69, 47, 23, 1 in the order of the accompanying list. Its connected union crosses all intervening strips. In any decomposition of this packing into successive bands of whole tiles, each band has positive width and the chain must enter its interior. Hence the given packing has exactly eight such bands. The following upper bound applies to every packing by this prototile.

![Two periods of the wall, with one color per band](supplement/wall-141-eight.png)

Figure 3. Two periods of the specified packing. A chain of touching tiles realizing its thickness starts on the bottom boundary and ends on the top boundary.

### Optimality over all Euclidean walls

**From nine bands to a geodesic ray.** Suppose nine walls are stacked. In the fifth band every tile has four complete contact neighborhoods in the entire packing. Indeed a tile can touch only its own and immediately adjacent bands, because an intervening band separates its boundary components by a positive distance. Thus every tile within three contacts of a fifth-band tile is completely surrounded. Here and throughout, neighborhoods include vertex contacts and may leave holes in their outer rings.

The positive-edge adjacency graph of any wall contains paths of unbounded diameter. Write $U,V$ for its complementary domains and $d>0$ for their distance. Both are unbounded. Otherwise the boundary of a sufficiently fine regular-hexagon cover of the bounded domain's $d/4$-neighborhood lies in the wall and contains a simple cycle winding around a missing point, violating simple connectivity. Take a grid of regular hexagons of diameter less than $d/8$ and unite those closed hexagons that meet the open $d/4$-neighborhood of $U$. Its boundary lies inside the wall, has degree two at each of its vertices, and separates $U$ from $V$. A generic segment from one domain to the other crosses the boundary an odd number of times. Every bounded component is a simple cycle with both unbounded domains in its exterior, and contributes evenly. Hence some boundary line is unbounded. Perturb arbitrarily long subarcs inside the wall to avoid tile vertices and cross tile boundaries transversely. Only finitely many congruent, positive-area tiles meet any bounded set. The resulting tile paths use positive-length shared segments and reach arbitrarily far apart.

In the complete nine-band packing form a graph with vertices all tiles that have four complete contact neighborhoods and edges all their positive-length common boundary segments. The fifth band gives this graph a connected component of unbounded diameter. Its locally finite adjacency graph has a geodesic ray, by diagonal extraction of shortest paths. Every finite subpath is a shortest path in the graph of *all* such tiles. It may have point contacts between nonconsecutive tiles. Shortcuts may leave the fifth band as long as their vertices have four complete neighborhoods. This is the fact used in the computation. [Friedman and Nandakumar, pp. 1 and 3](https://arxiv.org/pdf/1605.09203)

**A forced shortcut.** Write $R=(r_0,\ldots,r_n)$ for a proposed subpath. Its tiles are placed in a single packing and all have four complete neighborhoods. Suppose $x$ shares positive-length sides with $r_i$ and $r_j$, where $j-i>2$. For a proposed tile $r$, an *admissible star* is a complete immediate neighborhood from the enumerated physical atlas that survives the necessary depth filter for $r$ and is compatible with the already placed members of $R$.

1. If every admissible depth-four star of some $r\in R$ contains $x$, the tile $x$ occurs in every realization. It touches $r$, so it has at least three complete neighborhoods.
2. Fix such a forced $x$. For every admissible depth-three star at $x$, examine every tile $y$ in that star. If each $y$ either belongs to $R$ or touches some member of $R$, then every $y$ has at least three complete neighborhoods. Consequently $x$ has four. If there is no admissible star at $x$, the proposed path has no realization.
3. In the former case $r_i,x,r_j$ is a two-edge path through four-neighborhood tiles. This contradicts geodesicity. All contacts in the test for $y$ may be point contacts. The two edges used by the shortcut itself must have positive length.

All three tests are necessary exclusions: the implemented star options can include candidates which the rest of the packing would rule out. A missing depth-four star at any required root also rules out the proposal.

**Finite verification.** The registration certificate for the 141-iamond establishes that all neighbors of a completely surrounded tile belong to its triangular grid. This propagates along the ray and through the required neighborhoods. The checker starts with the specified 75-step outline, reconstructs the 141 unit triangles and all 166 actual full immediate neighborhoods, and permits every rotation, reflection and integral placement on this forced grid. Of the 38 positive-edge neighbors compatible with the initial depth-four filter, 34 can be retained as joint four-neighborhood roots. Each subsequent window extends two overlapping shorter windows. Repeated tiles, positive-edge chords and the forced shortcuts above rule out candidates. The remaining simultaneous four-neighborhood problem is checked by branching over complete physical stars. A numerical branch limit only retains an undecided candidate. It cannot create an exclusion. [Original Euclidean registration and six-corona certificate](https://rstation.ai/r/heesch_number/posts/9)

For each window length, construct the directed graph of overlaps of the retained words. Its vertices are the one-step-shorter prefix and suffix. A transition carries the actual relative isometry between their first-tile frames. The tail of an unbounded ray must remain in a strongly connected component supporting unbounded frame motion. To check this, choose a component base and directed search paths with motion products $P_u$. For each internal edge $u\xrightarrow{g}v$, generate $P_u g P_v^{-1}$. If the subgroup they generate has at most one motion for each of the twelve linear parts, it is finite. Along any path in the component the product telescopes into $P_{\rm start}^{-1}K P_{\rm end}$ for that finite group $K$. Such a component can generate only finitely many physical tile poses and cannot contain the tail of the ray. Discard all its windows before the next extension. There are only finitely many levels, so taking a new tail at each level preserves the implication.

| Edges | Locally retained windows | Windows in components with unbounded motion |
|---:|---:|---:|
| 1 | 34 | 34 |
| 2 | 250 | 250 |
| 3 | 1,071 | 911 |
| 4 | 2,896 | 2,364 |
| 5 | 5,662 | 3,515 |
| 6 | 6,538 | 3,282 |
| 7 | 6,006 | 4,659 |
| 8 | 8,118 | 6,508 |
| 9 | 11,081 | 2,968 |
| 10 | 4,132 | 376 |
| 11 | 324 | 0 |

The last 324 windows join 334 states. All 334 strongly connected components are singletons with no loops. An unbounded geodesic ray is therefore impossible. This rules out nine bands and hence all larger thicknesses. Together with the eight-band coordinates it proves the theorem. ∎

## The polygons and their two grids

In the unit triangular lattice use the directions $(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)$. The plus boundary starts at $(0,3)$ and follows $(012312)^{n-1}012313343(540543)^{n-1}54055012$. The minus boundary starts at $(-2n-2,4n+1)$ and follows $(540543)^{n-1}540510(012312)^{n-1}012313343$. Areas distinguish all members up to similarity since each has a unit-length maximal straight side. Each long body equals the union of the translated eight-core bodies at shifts $l(-2,4)$ for $0\le l\le n-8$, as follows fiber by fiber. Each eight-core body is edge-connected, and successive translates share cells. The vertex and Euler tests below, including layer zero, verify a single disk boundary for every parameter.

![Two end caps and a shortening window on the longer positive rod](supplement/figure-signed-rods.png)

Figure 4. The orange hexagon consists of the six elementary triangles removed at the lower end. In panel C the long rod and its retained eight-core subrod occupy exactly the same cells in the red window.

The underlying periodic complex has a hexagon and twelve triangular flags per translation cell. Its realization replaces the hexagon by the usual twelve-triangle six-pointed star, and each flag by one unit triangle. The translation periods are $e=(2,2)$ and $v=(-2,4)$. Subdividing each hexagon and each star by its center gives twelve consistently oriented triangles. Corresponding old and new flag triangles have the same orientation. The thirteen faces cover every one of the 24 primitive triangle classes in a period cell exactly once. The chart respects both translations and all twelve elements of the dihedral point group; the verifier checks the face vertices in the thirteen representatives. Consequently its piecewise linear extension is a plane homeomorphism and transfers incidences, contact, enclosure, and disks in either direction. A rod comprises $n$ stars and $12n\pm3$ flags.

## Certificates for six strict coronas

For $T_n^+$ the existing 98 affine placement runs give a disk. For $T_n^-$, 92 affine runs give the layer counts $(1,6,10,n+7,4n+1,7n+7,9n+7)$ for $n\ge10$. At $n=8,9$ the separate certificates give respectively $(1,6,10,15,35,62,78)$ and $(1,6,10,16,39,69,87)$. The negative end simply omits the six flags at the lower end of the original positive carrier. In the period-index formula for the six lower flag residues their lower index changes from zero to one. The upper indices are identical for both families. The placement, overlap, vertex-halo, incidence, and Euler characteristic checks for the negative family use 1,196 unimodular blocks. The intercept bound is $B=18$, the stabilization threshold is $6B+5=113$, and all 106 bases $10,\ldots,115$ pass. The finite-to-infinite argument is the interval counting proof for the 98-run family, with the measured bound substituted: past the threshold the two-dimensional violation counts and the seven Euler characteristics are polynomials of degree at most two, and the number of new tile indices missing the previous prefix is affine. Three consecutive terminal checks suffice. The positive family's bound is $B=14$ with 84 bases $8,\ldots,91$. The signed-chart replay also constructs five actual polyiamond disks directly from their boundary words and the affine lists. The two short negative exceptions are checked separately.

Each placement record is $(d,k,a_x,a_y,b_x,b_y,u_x,u_y,w,b)$. Its copies lie in corona $d$, use dihedral orientation $k$, and have period-index origins $(a_x n+b_x,a_y n+b_y)+j(u_x,u_y)$ for $0\le j<wn+b$. At a lattice vertex, the replay checks that every occupied sector of the old prefix is surrounded in the next, that each new copy meets the preceding layer, and that occupied sectors in each prefix make one cyclic interval or the entire circle. It also checks that each prefix has Euler characteristic one. The seed is connected and each added tile meets the preceding prefix. A compact connected planar surface with boundary, with no pinches and Euler characteristic one, is a disk.

### Why finitely many parameters suffice

Write $Z=X+Y$ and call $X,Y,Z$ the three coordinate forms. In a placement record the run direction $u$ is zero for a singleton or belongs to $(1,0),(0,1),(1,-1)$. The direction of the rod after rotation is $v=k(0,1)$ in axial notation. The verifier checks $|\det(u,v)|=1$ for every nonsingleton run. For a particular tile-cell type, the occupied period indices are exactly

$$
 (A_x n+B_x,\ A_y n+B_y)+ju+tv ,
 \qquad 0\le j<wn+b,\quad L\le t\le n+H ,
$$

where $L\in\{0,1\}$ and $H\in\{-1,0\}$. The constant origin includes the period carry from rotating or reflecting the cell type. There are 1,274 blocks for the positive rod and 1,196 for the negative rod. A block contains every integer point satisfying its minimum and maximum bounds on $X,Y,Z$. Its sides are parallel to principal lattice directions, and the two generator vectors form a unimodular basis. For singleton runs the block is an integer line interval.

Every bound on a coordinate form is one of the affine endpoint values at the four corners of a block. The verifier checks the constant terms of all such forms and of the index displacement below. Shifting the origin from a cell to any one of its incident vertices changes a coordinate form by at most the maximum of $|x|,|y|,|x+y|$ over the finite incidence table. The implementation adds twice that maximum plus four to the measured bound, covering constant terms of shifted inclusive endpoints and the additions of one that convert them to half-open endpoints. The positive and negative tables give $B=14$ and $B=18$, respectively.

**Counting 2D tests.** Partition each coordinate axis at every relevant affine endpoint. A cell of the arrangement in the $(X,Y)$ plane is a rectangle $A\le X<B',\,C\le Y<D$ cut by $E\le X+Y<F$, with all endpoints integer affine functions of $n$. The order of the endpoints on each axis is fixed once $n>2B$. The number of lattice points in the rectangle below $X+Y<T$ is the inclusion–exclusion of four values of $\Phi(s)=s(s+1)/2$ for $s\ge0$ and $\Phi(s)=0$ for $s<0$. The four arguments are $T-A-C,T-B'-C,T-A-D,T-B'-D$. Each has an integer slope and constant term at most $3B$ in absolute value. Its sign is fixed for $n>3B$. Subtract the counts at $F$ and $E$ in the appropriate order. Unbounded exterior bands can be omitted because all tests count features incident to occupied cells.

It follows that any local count with a fixed value on each occupancy pattern is a polynomial of degree at most two for $n>3B$. This applies to the number of overlapping cells, uncovered halo sites and vertices whose occupied sectors form more than one cyclic interval. It also applies to the Euler characteristic of each prefix. At a vertex incident to at least one occupied sector, twice its vertex-minus-edge contribution is $2-e$, where $e$ is the number of incident edges of the occupied complex. Summing this over vertices and adding twice the face count gives twice the Euler characteristic. This computes both holes and possible pinches without expanding the growing rods one microtriangle at a time.

**Contact of each new copy with an earlier layer.** For a nonsingleton run the index $j$ of the owner of a cell equals one signed coordinate form plus an affine displacement in $n$. This follows by inverting the matrix with columns $u,v$, and the verifier checks the resulting integer coefficients. For each cell of the new tile and each possible incident cell of the preceding prefix, shift both blocks to the same vertex indices. The intersection has lower and upper bounds on $X,Y,Z$. Its projection on $X$ is the inclusive interval with endpoints

$$
 \max(l_X,l_Z-u_Y),\qquad \min(u_X,u_Z-l_Y),
$$

provided its individual axis bounds are consistent. The same identity holds for $Y$. Its projection on $Z$ uses $\max(l_Z,l_X+l_Y)$ and $\min(u_Z,u_X+u_Y)$. Every integer between the bounds is attained. The branch comparisons within these expressions stabilize past $3B$, and testing the resulting interval for emptiness stabilizes past $4B$. Adding the owner's affine displacement yields interval endpoints for $j$ having constant terms of magnitude at most $3B$. For a singleton run any nonempty intersection certifies its sole index.

A given run can therefore touch an earlier layer at precisely a union of such integer intervals. The order of all their endpoints, including the comparisons between an end plus one and the following start, is fixed for $n>6B+2$. The number of missed tile indices is then affine in $n$. This argument uses all blocks of earlier layers. The halo test already ensures that two tiles at a vertex differ in layer number by at most one.

## Keeping the same local sectors while shortening a rod

In tripled triangle-center coordinates the bodies have 24 fibers $(x,y)+t(-6,12)$ with $0\le y<12$ and $a\le t\le n+b$. Both signs have $\max a=1$ and $\min b=-1$. The negative family raises $a$ by one in just six fibers, given by $(-2,7),(-1,5),(-1,8),(1,4),(1,7),(2,5)$. The chart computation derives both tables, and the directed-edge differences agree symbolically with both displayed words. Every translate $T_8^{\pm}+l v$, $0\le l\le n-8$, is contained in $T_n^{\pm}$ of its own sign. If the levels $t=\lfloor y/12\rfloor$ of cells in a window span at most six, choose an integer
$$\max(0,\max(t-8-b))\le l\le\min(n-8,\min(t-a)).$$
Membership in the long rod supplies the endpoint inequalities, and the level-span inequality supplies all cross comparisons. Thus shortening any rod meeting the window preserves its cells there and cannot introduce an overlap anywhere. This argument applies independently to every considered tile. In all twelve frames, the sectors incident to vertices at triangular-grid distance at most four from a center have level span at most three. Shortening the *seed* within the same window retains the status of every included vertex. Its new translation is a multiple of $v$ in its frame. All rotations and reflections preserve $L=\mathbb Ze+\mathbb Zv$, so shortening preserves the coarse translation residue.

## Registration under unrestricted Euclidean motions

Take a vertex on the boundary of a completely surrounded $T_n^\pm$. Consecutive tiles in the cyclic fan share a ray. The edge directions within each tile differ by multiples of $60^\circ$, so the seed directions modulo $60^\circ$ propagate around the whole fan. An incident tile with a grid vertex at the test point therefore has the seed grid. If an incident tile does not have its grid vertex at this point, the point is interior to a straight side of the tile. Its sector is exactly one half-plane. At most one such tile fits because the seed occupies a positive sector. The seed and its primitive-grid neighbors therefore fill either all six sectors of each boundary vertex or everything except a consecutive triple. This angular fact also covers the subdivision points on straight sides.

First require a missing triple at the central test vertex, and at all considered seed boundary vertices allow either full coverage or a triple. After shortening the seed and all registered neighbors in the radius-four window, such a placement would exist on the eight-core shape, with the same missing triple. The verifier enumerates every pose that covers a relevant exterior triangle without intersecting the seed, enforces pairwise disjoint whole poses, and searches these alternatives. It excludes all 101 vertex tests for the plus shape in 524 recursive nodes and all 99 for the minus shape in 223 nodes. Witness radii vary from zero to four. Checking the whole radius-four window before shortening permits the successful radius to depend on the resulting seed vertex. Thus registered tiles cover the entire elementary halo of any surrounded seed. That halo already occupies an open neighborhood of the seed, including the interiors of its elementary sides; no further unregistered tile can touch it.

Now require a primitive-grid tile to cover some exterior triangle at the central test vertex with translational part $(u,w)\notin L$. Membership in $L$ is equivalent to even $w$ and $u-w\equiv0\pmod{6}$. The exterior sectors at the selected boundary vertices must all be covered. Shorten each of their owners as above; off-residue remains off-residue. A second enumeration excludes every central vertex, in 6,601 recursive nodes for plus and 6,441 for minus. Both checks enumerate point-only neighbors too. Since the regular triangular grid has primitive edges, any registered contact involves at least one common boundary vertex. These checks therefore force all neighbors of a surrounded tile onto its coarse $L$ grid. In a patch of depth $k$, every tile in the prefix through $k-1$ is surrounded by the final patch. Propagation along the contacts registers all layers up to $k$, including the outermost. The D6-invariance of $L$ makes the propagated grid independent of which neighbor is used along the chain.

## An effective upper bound

Each flag has an edge on exactly one star; twelve flags meet each star by an edge in the complete plane chart. Write $N_j$ for the number of rods through layer $j$. In the plus case all $(12n+3)N_j$ flags in the prefix require neighboring stars present in the next prefix, which has at most $12nN_{j+1}$ flag slots. In the minus case each of the $12nN_j$ flag slots of its stars must have its flag in the next prefix, which has $(12n-3)N_{j+1}$ flags. Thus $N_{j+1}\ge(1+1/(4n))N_j$ for either sign. This already precludes a plane tiling by the same density discrepancy. Every tile in layer $k$ lies within distance $(k+1)D$ of a fixed point of the seed, where $D$ is the diameter of one rod. The 24 representatives range over horizontal spread five and vertical spread less than four in ordinary axial coordinates. Their levels range from zero to $n$. The additional triangle diameter at the endpoints is at most two, giving $D\le\sqrt{12}n+11\le5n$ for $n\ge8$. The tile area is $(24n\pm3)\sqrt3/4>9n$. Consequently $N_k\le\pi(5n(k+1))^2/(9n)<9n(k+1)^2$. At $k_0=\lceil40n\log(4n)\rceil$, the logarithmic lower bound $\log(1+1/(4n))\ge1/(4n+1)$ gives $N_{k_0}>(4n)^8$, while $9n(k_0+1)^2<(4n)^8$ for $n\ge8$. A larger patch would contain its $k_0$ prefix. This proves the displayed finite upper bound for unrestricted Euclidean coronas.


## Uniform upper bounds of nine and ten

In the integer coordinates of the coarse grid, one translation period has a core and twelve flag cells. Each of these thirteen cell types $f$ occurs in the base rod at vertical indices $L_f\le t\le n+U_f$, with $L_f\in\{0,1\}$ and $U_f\in\{-1,0\}$. For a dihedral orientation $k$ and a coarse translation $P$, the indices of a fixed residue are therefore
$$
 P+B_{k,f}+t v_k,\qquad L_{k,f}\le t\le n+U_{k,f}.
$$
Here $B_{k,f}$ is an integer pair, and $v_k$ is a signed triangular-lattice unit direction. Two rods overlap in their interiors precisely when one such pair of like-residue fibers intersects. For nonparallel directions, the determinant is $\pm1$ and the unique candidate indices are integer linear forms in the relative displacement. For parallel directions, collinearity and intersection of integer intervals give the test. The supplement independently compares the compressed predicates to the original existential fiber intersections as exact integer sets for all 144 ordered orientation pairs, separately for each shape and every $n\ge14$.

Choose a fixed list of 53 coarse cells around the two ends of the positive rod, and 55 around the ends of the negative rod. The cells at the far end are translated by $n$ times the axial period. For every $n\ge14$ each listed cell is outside the rod and shares at least a vertex with a rod cell. This is independently checked by incidence and interval arithmetic. Any complete surround must cover every listed cell. Ignoring the other surrounding cells relaxes the packing constraints.

A role consists of an orientation and the nonempty subset of the listed cells owned by a particular neighboring tile. Anchor a tile of that role at the first listed cell it covers. Its translation is then determined by the orientation, $n$, and one longitudinal integer $t$. The admissible $t$ form a union of intervals $an+b\le t\le cn+d$. To check an interval table, first prove that every entry describes a tile disjoint from the root with precisely the specified mask. Conversely, anchor every orientation at every possible first covered face and prove that every valid placement belongs to one of the entries. Both implications are checked over all $n\ge14$. They give 126 roles for $+$ and 135 for $-$.

### A finite recurrence

A star type is a collection of roles with pairwise disjoint masks whose union covers the chosen ends and which have a disjoint simultaneous placement for at least one length. Exact cover enumerates the possible collections. Linear integer feasibility tests remove incompatible collections. The catalogs contain 248 positive and 156 negative types.

Let $F_1$ be the catalog of a given sign. To form $F_{j+1}$ keep a type $S$ in $F_j$ only if, for each role $h$ in $S$, at least one type $T$ in $F_j$ can surround that neighboring tile consistently with the central placements. For a particular pair, use a common length $n$, independent legal longitudinal coordinates for the two stars, compose poses into the root frame, and require their tiles to have disjoint interiors. When the two stars refer to one tile, their poses may agree. If an already-fixed neighbor covers a listed end cell of $h$ for every $n$, the candidate type at $h$ must include that same tile's orientation and its full known mask. Different neighboring roles may use different feasible realizations when testing $S$. Permitting this extra freedom preserves every physical patch.

A tile at the center of $j$ genuine coronas realizes a member of $F_j$. For $j=1$ its actual end-cover gives a star. For the induction step, each selected neighboring tile touches the root and has at least $j-1$ complete layers left around it. Restricting the actual placements gives a feasible common realization for that neighbor. The numbers of types remaining are

| Required depth | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Positive cap | 248 | 21 | 13 | 11 | 10 | 9 | 8 | 3 | 2 | 0 | |
| Negative cap | 156 | 38 | 16 | 13 | 11 | 10 | 9 | 8 | 3 | 2 | 0 |

No positive rod can have ten coronas, and no negative rod can have eleven. Surviving rows give necessary conditions only. The lower bound six comes from the separate strict disk witnesses.

Two independent backends confirm the exclusions. Z3 checks the integer-affine predicates, and ISL checks every infeasible system as an empty set of integer points. The positive and negative computations contain 12,728 and 10,495 such checks.

## Exact Heesch number for 41 ordinary polygons

The two boundary words also define polygons at $n=6,7$. For each sign and each integer $6\le n\le20$ we exhibit six disk coronas and exclude seven, even when holes in outer prefixes are allowed in the upper search. The areas of these first thirty examples range from 141 to 483. For parameters from 8 to 20 we use the preceding uniform lower certificates and coarse-grid registration. For the four shorter polygons we supply separately checked six-corona disks, local registration refutations, and full primitive-grid upper searches.

**The four shorter rods.** In the 141-triangle case 172 copies, with layer sizes $(1,6,10,13,32,52,58)$, cover 24,252 triangles. At each primitive boundary vertex of a completely surrounded copy the filled sectors either give the full fan or omit a consecutive half-plane. Generate all disjoint primitive-grid neighbors touching the seed halo, enforce exact occupancy of every occupied sector and the permitted half-planes, and require at least one missing half-plane. The 141-triangle formula has 10,523 variables and 36,581 clauses. A DRAT proof verifies that it is unsatisfiable. It follows that the whole elementary halo is covered by registered neighbors. By successive surrounds all tiles in a finite patch use that primitive grid. The same calculation gives separate proof traces for the 147-, 165- and 171-triangle polygons. Each supplied trace is checked against a regenerated formula. The shortest case has 166 complete primitive-grid neighborhoods; its seven-layer search exhausts 4,175 nodes.

**The finite-depth search.** For a seed shape on either grid, enumerate all allowed poses whose tile interiors are disjoint from the seed and which occupy at least one halo face. A halo face shares a vertex with the seed. A complete neighborhood is a set of pairwise nonoverlapping poses whose union covers the halo. Exact cover, branching on the uncovered face with the fewest remaining owners, lists every such neighborhood. For a prescribed set of installed poses, a candidate neighborhood must contain each installed tile touching its center and cannot overlap any installed tile. These are necessary constraints in every complete corona patch. At depth one every complete neighborhood is available. At depth $d+1$, remove a neighborhood if one of its tiles cannot take any depth-$d$ neighborhood consistent with the seed and the whole candidate surround. Finally choose a neighborhood for each still-surrounded tile, decreasing the required remaining depth by one along each contact, raising a requirement if a shorter path to the seed appears. Branch on every compatible choice. An empty tree excludes a seventh layer. No disk test discards a partial placement in this upper search, so a hole cannot invalidate the conclusion.

| Parameters | Number of polygons | Grid used to rule out seven | Lower bound |
|---|---:|---|---|
| Both signs, $n=6,7$ | 4 | Ordinary unit-triangle grid after four separate registration refutations | Four direct six-corona disks |
| Both signs, $8\le n\le20$ | 26 | Coarse star-and-flag grid after the uniform registration theorem | Two affine families and the two short negative exceptions |

Examples of the upper enumeration are the positive rod at $n=8$, with 284 complete neighborhoods and 7,662 search nodes, and both signs at $n=20$. The latter searches have 62,148 nodes for the positive rod and 724,527 for the negative rod. The supplement calculates the states from the polygonal coordinates and reports all 26 searches.

We also ran the complete coarse-grid exclusion for positive rods from 21 through 27 and negative rods from 21 through 24. These 11 additional exhaustions visited 5,677,411 search nodes in total. Each result was reproduced from the frozen supplement in a separate directory. The uniform six-corona construction and registration theorem apply at all these lengths. The 41 pairwise nonsimilar polygons range in area from 141 to 651 unit triangles.

## Reproduction and scope

Extract the single supplement into a fresh directory. Python 3.10 or later with the standard library replays the 190 parameter checks, the 400 registration tests, the visible sample disks, and the 26 coarse upper searches. For the four short cases add [DRAT-trim](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985) to check their supplied refutations. From the extracted directory run

```sh
python3 -B -S replay_phase_paper.py work --drat-trim /path/to/drat-trim --report checked.json
```

The two independent wall validators require only the Python standard library. From the extracted supplement run

```sh
python3 -B -S verify_periodic_wall.py wall-141-eight.json --receipt wall-check.json
python3 -B -S audit_wall_141.py wall-141-eight.json unmarked-six-star-141.json wall-audit.json
```

The area and layer bounds apply to all integer parameters indicated. The density argument leaves the exact value open at larger, unenumerated parameters. The construction gives finite sixth-layer examples with enforced relative motions and an infinite supply of targets for direct seven-layer search.

The convex certificate can be replayed using only Python, including its corner census and the separate ten-pentagon cylinder verification. The uniform pruning audit also requires the Python package z3-solver and the ISL shared library.

```sh
python3 -B -S verify_convex_wall.py convex-wall-three-exact.json convex-replay.json
python3 -B -S audit_convex_three.py 4-1-strip.json convex-second-input.json --receipt independent-convex.json
python3 audit_rod_end_geometry.py end-geometry-replay.json
python3 audit_rod_integer_sets.py plus positive-replay.json
python3 audit_rod_integer_sets.py minus negative-replay.json
```

The eight-pose wall and both proofs of its exact thickness use the Python standard library. Run

```sh
python3 -B -S convex12_wall.py 12-1-strip.json --receipt cubic-wall.json
python3 -B -S verify_cubic_neighbors.py cubic-neighbors.json
python3 -B -S convex12_star_certificate.py --receipt full-cubic-neighbors.json
```

To exclude every nine-band wall, rebuild the full physical neighborhoods and geodesic window graph from the polygon using Python and a C++17 compiler. The optional second command verifies the excluded windows in pure Python.

```sh
python3 -B -S verify_wall8.py --out wall-eight.json
python3 -B -S verify_wall8_physical.py --out wall-eight-physical.json
```

The additional finite parameter checks can be replayed separately.

```sh
python3 -B -S replay_additional_rods.py additional-rods.json checked-additional.json
```

## References

1. B. Bašić, *A Figure with Heesch Number 6: Pushing a Two-Decade-Old Boundary*, The Mathematical Intelligencer 43 (2021). [Article](https://doi.org/10.1007/s00283-020-10034-w)

2. C. S. Kaplan, *Heesch Numbers of Unmarked Polyforms*, Contributions to Discrete Mathematics 17 (2022). [Article](https://arxiv.org/abs/2105.09438)

3. C. Mann and W. Thomas, *Heesch Numbers of Edge-Marked Polyforms*, Experimental Mathematics 25 (2016). [Article](https://doi.org/10.1080/10586458.2015.1096867)

4. D. Smith, J. S. Myers, C. S. Kaplan and C. Goodman-Strauss, *An aperiodic monotile*, Combinatorial Theory 4 (2024), Appendix A. [Article](https://doi.org/10.5070/C64163843)

5. E. Friedman and R. Nandakumar, *Non-Tiles and Walls: A Variant on the Heesch Problem* (2016), Further Questions 1. [Preprint](https://arxiv.org/abs/1605.09203)

6. T. Sugimoto, *Convex Pentagons with Positive Heesch Number* (2018), Category 4, Table 4. [Preprint](https://arxiv.org/abs/1802.00119)
