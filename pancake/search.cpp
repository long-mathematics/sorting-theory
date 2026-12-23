// Construct two local histories per block. Their validity is checked separately.
// Usage: ./search maximum_size number_of_shards shard_index > shard.bin
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <numeric>
#include <unordered_set>
using namespace std;
using Letter = signed char;

struct State {
    Letter a[30]{};
    int m = 0, cost = 0;
    void put(int x) {
        if (x || !m || a[m-1]) a[m++] = x;
    }
    bool operator==(const State &v) const {
        return m == v.m && cost == v.cost && !memcmp(a,v.a,m);
    }
};
struct Hash {
    size_t operator()(const State &v) const {
        uint64_t h = v.cost + 17;
        for (int i=0; i<v.m; ++i) h = h*31 + (v.a[i]+14);
        return h ^ (h >> 19);
    }
};
struct Search {
    int b, limit, mask;
    int owned[64]{}, price[64][64]{}, missing[64][64]{};
    unordered_set<State,Hash> seen;
    unsigned char path[256], witness[2][256];
    void setup(int n) {
        b = n+1;
        for (int x=-b; x<=b; x++) owned[x+16] = x && x!=1 && x!=-b;
        for (int x=-b; x<=b; x++) for (int y=-b; y<=b; y++) {
            int i=abs(x), j=abs(y);
            bool good = i && j ? abs(i-j)==1 : (i+j==1 || i+j==b);
            price[x+16][y+16] = good*(owned[16-x]+owned[16+y]);
            missing[x+16][y+16] = !good*(owned[16+x]+owned[16+y]);
        }
    }
    void dfs(const State &u,int depth) {
        if (depth>=255) abort();
        if (!seen.insert(u).second) return;
        if (u.m==b+2 && !u.a[0] && !u.a[b+1] && u.a[1]*u.a[b]==-b) {
            int i=1;
            while (i<=b && abs(u.a[i])==i) i++;
            if (i>b) {
                int s=u.a[1]<0;
                if (!(mask & (1<<s))) {
                    witness[s][0]=depth;
                    memcpy(witness[s]+1,path,depth);
                    mask |= 1<<s;
                    if (mask==3) return;
                }
            }
        }
        int z[50],m=0;
        for (int i=0; i<u.m; i++) {
            int x=u.a[i];
            z[m++]=x;
            if (!x) z[m++]=0;
        }
        for (int k=m-1; k>=2; k--) {
            int c=u.cost+price[z[k-1]+16][z[k]+16]+missing[z[0]+16][z[k]+16];
            if (c>limit) continue;
            State v;
            v.cost=c;
            for (int i=k-1; i>=0; --i) v.put(-z[i]);
            for (int i=k; i<m; ++i) v.put(z[i]);
            path[depth]=k;
            dfs(v,depth+1);
            if (mask==3) return;
        }
    }
    void solve(const State &w) {
        mask=0;
        limit=b<=7 ? 0 : 1;
        seen.clear();
        dfs(w,0);
        if (mask!=3) {
            fprintf(stderr,"size %d mask %d:",b-1,mask);
            for(int i=1;i<b;i++) fprintf(stderr," %d",w.a[i]);
            fprintf(stderr,"\n");
            if (b<12) abort();
            limit=2;
            seen.clear();
            dfs(w,0);
            if (mask!=3) abort();
            unordered_set<State,Hash>().swap(seen);
        }
        for(auto &a:witness) fwrite(a,1,a[0]+1,stdout);
    }
};
int main(int argc,char **argv) {
    if(argc!=4) return 1;
    int last=atoi(argv[1]), parts=atoi(argv[2]), part=atoi(argv[3]);
    if(last<5 || last>12 || part<0 || part>=parts) return 1;
    Search s;
    for(int n=5;n<=last;n++) {
        s.setup(n);
        State w;
        w.m=n+3;
        iota(w.a+1,w.a+n+2,1);
        int total=0;
        do {
            bool eligible=true;
            for(int j=1;j<=n;j++) if(abs(w.a[j]-w.a[j+1])==1) {eligible=false; break;}
            if(eligible && total++%parts==part) s.solve(w);
        } while(next_permutation(w.a+2,w.a+n+1));
        fprintf(stderr,"finished %d, %d eligible\n",n,total);
    }
    return fflush(stdout)!=0 || ferror(stdout);
}
