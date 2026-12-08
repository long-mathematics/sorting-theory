from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from reportlab.lib.pagesizes import letter
from pathlib import Path
for n,file in [('Sans','dejavu/DejaVuSans.ttf'),('Bold','dejavu/DejaVuSans-Bold.ttf'),('Serif','dejavu/DejaVuSerif.ttf'),('Math','dejavu/DejaVuSerif-Italic.ttf')]:
 pdfmetrics.registerFont(TTFont(n,'/usr/share/fonts/truetype/'+file))
c=canvas.Canvas('output/pdf/sorting-23.pdf',pagesize=letter)
c.setTitle('Sorting 23 elements in 75 comparisons | Restricted lower bounds')
ink='#142D42';accent='#08685E';muted='#43596B';pale='#ECF5F3'
def text(x,y,t,font='Sans',size=10,col=ink):
 c.setFillColor(HexColor(col));c.setFont(font,size);c.drawString(x,y,t)
def rule(y):
 c.setStrokeColor(HexColor('#B8CBCF'));c.setLineWidth(.6);c.line(48,y,564,y)
def start(i,t,tag):
 global y
 text(48,751,'ALGORITHMS    /    COMPARISON SORTING','Bold',8.5,accent)
 text(421,751,'RESEARCH NOTE     /     08 DEC 2026','Sans',7.6,muted)
 rule(739)
 text(48,695,t,'Serif',23)
 text(48,669,tag,'Bold',10,accent);y=638
 rule(49);text(48,31,'Sorting 23 elements   /   Restricted lower bounds','Sans',8,muted)
 text(523,31,f'{i}   /   3','Bold',8,accent)
def p(s,size=10.35):
 global y
 for l in simpleSplit(s,'Sans',size,512):
  text(48,y,l,'Sans',size);y-=15.2
 y-=9
def h(s):
 global y
 y-=6;text(48,y,s,'Bold',12,ink);y-=21
def display(s):
 global y
 c.setFillColor(HexColor(pale));c.roundRect(48,y-15,516,36,4,stroke=0,fill=1)
 text(62,y-1,s,'Serif',12,accent);y-=36
def end():
 print('bottom',y);assert y>=45;c.showPage()
start(1,'Can 75 comparisons suffice?','The unrestricted case remains open. Two restrictions can be proved.')
p('Assume 23 distinct elements, adaptive pairwise comparisons and a worst-case bound. A depth-d binary tree has at most 2ᵈ leaves. Since 2⁷⁴ < 23! < 2⁷⁵, at least 75 comparisons are necessary. Ford–Johnson merge-insertion sorting uses at most 76.')
h('1    A restriction on every candidate algorithm')
p('Call an element touched once it has participated in a comparison. Let T count the touched elements and let H be the length of a longest chain among them in the order implied by the answers. Set H = 0 when T = 0.')
display('On some input, T − H must reach at least 7 by comparison 70.')
p('This statement is necessary for a 75-comparison sorter. The chain may change at every step. The condition is compatible with many openings. For instance, after five disjoint comparisons T = 10 and H = 2. Page 3 gives the computational proof.')
h('2    An obstruction after sorting ten pair winners')
p('First compare ten disjoint pairs, leaving three elements alone. Call the larger elements winners. Sort the winners using only winner comparisons. That stage can require at least 22 comparisons because 10! > 2²¹. Fix a branch costing at least 32 comparisons overall.')
p('Relabel the pairs so the winners satisfy a₁ < ··· < a₁₀, with bᵢ < aᵢ. The known chain starts with b₁ and continues through the ten winners. Twelve elements remain pending, namely b₂ through b₁₀ and the three unpaired elements.')
p('At this point, choose any nonempty proper subset of the twelve. Suppose the algorithm completely orders that subset together with the known chain before comparing any pending element outside it. Even with unrestricted comparisons afterward, 43 more comparisons cannot suffice.')
p('The subset may depend on the earlier answers, but must be chosen before the insertion phase begins. The result permits arbitrary comparisons inside the phase. A strategy that interleaves work across all twelve elements can escape this argument.')
end()
start(2,'Ruling out every proper first batch','Ten pairs  /  32 comparisons already spent  /  43 comparisons left')
p('For each pending element, record how many gaps in the chain it may occupy. These gaps form a prefix. The initial sorted list of gap counts is D = (3, 4, …, 11, 12, 12, 12). In a state with sorted counts d₁, …, dₘ, the number of consistent total orders is')
display('E(D) = ∏ (dᵢ + i − 1).        Initially E(D) = 6,957,151,150,950.')
p('Insert the pending elements in increasing order of their gap counts for this enumeration. Each earlier insertion adds one possible gap before the next upper bound. Deleting the inserted elements in reverse uniquely recovers all choices.')
h('A necessary inequality for a chosen batch')
p('Enumerate the possible orders L of the chain and the chosen batch. To do this, select the next batch member in any fixed order and try each allowed gap g, numbered from zero. Remove its count and increment every remaining count d with g < d. Equal counts still correspond to distinct elements. Let D(L) be the final remaining list.')
p('Let r(L) be a lower bound on the comparisons still needed after L is known. If the phase takes t(L) comparisons, then t(L) + r(L) ≤ 43. Its terminal transcripts are prefix-free. Applying Kraft’s inequality gives the test')
display('∑ over L of 2ʳ⁽ᴸ⁾ ≤ 2⁴³.       Start with r(L) = ⌈log₂ E(D(L))⌉.')
p('The nine distinct paired losers can be chosen independently. The three unpaired elements contribute four choices of how many to include. Removing the empty and full batches leaves 2⁹ × 4 − 2 = 2,046 classes.')
for n,lab in [('1,964','The initial inequality fails using the counting bound alone.'),('80','Refuting selected residual budgets raises r(L) by one and breaks the inequality.'),('2','A weighted search rules out leaving only b₄ or only b₅ for last.')]:
 text(49,y,n,'Bold',11,accent);text(106,y,lab,'Sans',9.7);y-=21
y-=7
p('For example, a batch consisting of b₂ and b₃ has 15 possible orders. All give the same residual list and 463,810,076,730 completions. The search rules out 39 remaining comparisons. Thus 15 × 2⁴⁰ exceeds 2⁴³. The code verifies the multiplicities and inequalities for all classes.')
end()
start(3,'How the searches were checked','Exact integer arithmetic  /  Decision trees  /  Scope of verification')
h('An adversary on partially ordered sets')
p('Let P contain all comparisons implied by previous answers. With r comparisons left, a state with more than 2ʳ linear extensions is impossible. Otherwise, for every incomparable pair x, y, it suffices to find one answer whose child is impossible with r − 1 comparisons. This is induction on r. A total order that fits the budget cannot be rejected.')
p('The programs count paths in the graph of order ideals, adding one available element per edge. Paths correspond to total orders. For an edge adding x before y appears, multiply its prefix and suffix path counts. Summing over those edges counts orders with x before y. Cache hits require equality of full relabeled order data.')
h('Two weighted searches')
p('When only bⱼ is omitted, each order of the other 22 elements has p possible placements of bⱼ, where p is the one-based rank of aⱼ. Give that order weight 2 raised to ⌈log₂ p⌉. Assign this factor to the edge adding aⱼ in the ideal graph. Every complete path crosses exactly one such edge. The cache distinguishes the marked winner.')
p('At every node before the final insertion, the sum of weights must fit the remaining binary tree capacity by the same prefix argument. Testing all comparisons among the 22 elements refutes both cases. The initial weights are 8,556,465,456,000 for b₄ and 8,382,528,000,000 for b₅.')
h('The chain restriction and its verification')
p('For the first result, reject a move if either answer violates T − H ≤ 6. For each surviving move retain one possible response. A Boolean variable expresses that a state is solvable. If true, at least one retained child must be solvable. Assert the root. The generated graph has 4,177,565 state variables. Its longest path, including the final rejected move, has length 70.')
p('CaDiCaL and Kissat returned UNSAT. DRAT-trim verified the CaDiCaL proof for the encoded clauses. A separate order-ideal search also refuted the six-exception constraint. The SAT check alone does not verify the translation, and neither result excludes unrestricted sorting.')
rule(y+3);y-=14
text(48,y,'Background     F. Stober and A. Weiß, Lower Bounds for Sorting 16, 17, and 18 Elements, Table 7.','Sans',8.6,muted)
text(48,y-14,'ALENEX 2023   /   arXiv:2206.05597     •     The restricted searches in this note are separate computations.','Sans',8.4,accent)
c.linkURL('https://arxiv.org/abs/2206.05597',(48,y-18,551,y+10),relative=0)
y-=22
end();c.save()
