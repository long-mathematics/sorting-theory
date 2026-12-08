// Verify an adversary for restricted inputs of the 23-element sorting problem.
// All counts fit in 128 bits (23! < 2^75). No floating point arithmetic.
// g++ -O3 -march=native -std=c++20 verify.cpp -o verify
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <vector>
using namespace std;
using Count = __uint128_t;
using Mask = uint32_t;
constexpr int n=23;
constexpr Mask one(int i) { return Mask(1)<<i; }
constexpr Mask full=one(n)-1;
template<class F> inline void each(Mask S, F f) {
    while(S) { int i=countr_zero(S); S&=S-1; f(i); }
}
string decimal(Count x) {
    return x<10 ? string(1,'0'+int(x)) : decimal(x/10)+char('0'+int(x%10));
}
struct Order {
    array<Mask,n> before{},after{};
    void put(int x,int y) {
        assert(0<=x&&x<n&&0<=y&&y<n);
        Mask L=before[x]|one(x), R=after[y]|one(y);
        assert(!(L&R));
        each(L,[&](int i){after[i]|=R;});
        each(R,[&](int j){before[j]|=L;});
    }
};
// The transposition table stores complete relabeled strict orders. A miss,
// including an eviction or a different labeling, only costs computation.
struct Entry {
    array<Mask,n> pred;
    int budget;
};
vector<Entry> table;
size_t address(const Order& P,Entry& key) {
    unsigned label[n],rank[n];
    for(int i=0;i<n;i++){
        unsigned a=popcount(P.before[i]), b=popcount(P.after[i]);
        unsigned c=0;
        each(P.after[i],[&](int j){c+=popcount(P.before[j]);});
        label[i]=(((a*32+(23-b))*1024+c)*32+i);
    }
    sort(label,label+n);
    for(int i=0;i<n;i++)rank[label[i]%32]=i;
    uint64_t h=17;
    for(int i=0;i<n;i++){
        Mask v=0;
        each(P.before[label[i]%32],[&](int j){v|=one(rank[j]);});
        key.pred[i]=v;
        h=(h^v)*0x9e3779b185ebca87ULL;
    }
    h^=h>>31;
    return h%table.size();
}
// Build all ideals by appending one currently available element. Breadth
// first order is topological, so all prefix counts are final when used.
struct Node {Count prefix,suffix; Mask set,available;};
vector<Node> lattice;
int index_of[1<<n];
struct Choice {int x,y;Count size;};
unsigned long long states=0,queries=0,cache_hits=0;
Count splits(const Order &P,vector<Choice>& options, int r) {
    // Omit interchangeable components beyond the first two copies. Any
    // single comparison uses at most two components. Restore their exact
    // interleaving factor in both outcome counts.
    Mask keep=full;
    int isolated=0,pairs=0;
    Count factor=1;
    for(int i=0;i<n;i++)if(!P.before[i]){
        int m=popcount(keep);
        if(!P.after[i] && ++isolated>2){
            keep&=~one(i); factor*=m;
        } else if(popcount(P.after[i])==1 &&
                  P.before[countr_zero(P.after[i])]==one(i) && ++pairs>2){
            keep&=~(one(i)|P.after[i]); factor*=m*(m-1)/2;
        }
    }
    Mask start=0;
    each(keep,[&](int i){if(!P.before[i])start|=one(i);});
    lattice.clear();
    lattice.push_back({1,0,0,start});
    index_of[0]=1;
    for(size_t t=0;t<lattice.size();t++){
        auto q=lattice[t];
        each(q.available,[&](int i){
            Mask b=q.set|one(i);
            if(!index_of[b]){
                Mask a=q.available^one(i);
                each(P.after[i],[&](int j){if(!(P.before[j]&~b))a|=one(j);});
                lattice.push_back({0,0,b,a});
                index_of[b]=int(lattice.size());
            }
            lattice[index_of[b]-1].prefix+=q.prefix;
        });
    }
    assert(lattice.back().set==keep);
    lattice.back().suffix=1;
    Count weight[n][n]={};
    for(size_t t=lattice.size();t--;){
        Node &q=lattice[t];
        each(q.available,[&](int i){
            Mask b=q.set|one(i);
            Count s=lattice[index_of[b]-1].suffix;
            q.suffix+=s;
            Count paths=q.prefix*s;
            // i precedes every still absent incomparable element.
            each(keep&~(b|P.after[i]),[&](int j){weight[i][j]+=paths;});
        });
    }
    for(auto &q:lattice)index_of[q.set]=0;
    Count total=lattice.back().prefix;
    assert(total==lattice.front().suffix);
    if(r>0)each(keep,[&](int i){
        each(keep&(one(i)-1)&~(P.before[i]|P.after[i]),[&](int j){
            assert(weight[i][j]+weight[j][i]==total);
            int x=i,y=j;
            if(weight[x][y]<=weight[y][x])swap(x,y);
            Count heavy=weight[x][y]*factor;
            if(heavy<=(Count(1)<<(r-1)))options.push_back({x,y,heavy});
        });
    });
    return total*factor;
}
// A 'true' answer is a proof of impossibility. A 'false' answer merely
// reports that this particular adversary (always keep the larger side) failed.
bool refute(const Order &P,int r,Count expected=0){
    queries++;
    Entry key; key.budget=r;
    size_t k=address(P,key);
    if(table[k].budget>=r && r>0 && table[k].pred==key.pred){cache_hits++;return true;}
    vector<Choice> options;
    Count total=splits(P,options,r);
    states++;
    if(expected)assert(expected==total);
    else printf("orders %s, comparisons left %d, admissible representatives %zu\n",
                decimal(total).c_str(),r,options.size());
    if(total>(Count(1)<<r))return true;
    if(total<=1)return false;
    sort(options.begin(),options.end(),[](const Choice& a,const Choice& b){return a.size<b.size;});
    for(auto c:options){
        Order child=P;child.put(c.x,c.y);
        if(!refute(child,r-1,c.size)){
            if(2*c.size!=total)return false;
            Order other=P; other.put(c.y,c.x);
            if(!refute(other,r-1,c.size))return false;
        }
    }
    table[k]=key;
    return true;
}
int main(int argc,char**argv){
    if(argc<3){fprintf(stderr,"usage: verify remaining-budget chain-lengths... | verify remaining-budget pairs K T [x y ...]\n");return 2;}
    Order P;
    int r=stoi(argv[1]);
    assert(r>=0&&r<=75);
    if(string(argv[2])=="pairs"){
        assert(argc>=5&&(argc-5)%2==0);
        int k=stoi(argv[3]), t=stoi(argv[4]);
        assert(1<=t&&t<=k&&k<=11);
        // winners 0..k-1, losers k..2k-1, first t pairs fully ordered
        for(int i=0;i<k;i++){
            P.put(k+i,i);
            if(i)P.put(i-1,i);
            if(i&&i<t)P.put(i-1,k+i);
        }
        for(int i=5;i<argc;i+=2)P.put(stoi(argv[i]),stoi(argv[i+1]));
    } else {
        int s=0;
        for(int j=2;j<argc;j++){
            int a=stoi(argv[j]); assert(a>0&&a<=n-s);
            for(int i=1;i<a;i++)P.put(s+i-1,s+i);
            s+=a;
        }
    }
    int bits=getenv("CACHE_BITS")?atoi(getenv("CACHE_BITS")):20;
    assert(0<=bits&&bits<=26);
    table.resize(size_t(1)<<bits);
    bool result=refute(P,r);
    printf("%s  states %llu  queries %llu  hits %llu\n",
           result?"REFUTED":"INCONCLUSIVE",states,queries,cache_hits);
    return result?0:1;
}
