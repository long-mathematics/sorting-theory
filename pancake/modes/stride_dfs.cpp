// Direct step prices on doubled zeros, independent of stride.cpp.
#include <cstring>
#include <cstdlib>
#include <string>
#include <unordered_set>
#include <cstdio>
using namespace std;
struct State {
    signed char a[40];
    int m=0,price=0;
    void add(int x) {
        if (x || m==0 || a[m-1]) a[m++]=x;
    }
    bool operator==(const State& v) const {
        return m==v.m && price==v.price && !memcmp(a,v.a,m);
    }
};
struct Hash {
    size_t operator()(const State& u) const {
        size_t h=u.price+2;
        for(int j=0;j<u.m;j++) h=h*71+(u.a[j]+18);
        return h;
    }
};
unordered_set<State,Hash> visited;
int masks[3]{};
int own(int x) { return x && x!=1 && x!=-18; }
bool good(int x,int y) {
    return x && y ? abs(abs(x)-abs(y))==1 : (abs(x+y)==1 || abs(x+y)==18);
}
void visit(const State& w) {
    if (!visited.insert(w).second) return;
    if (w.m==20 && !w.a[0] && !w.a[19]) {
        int j=1;
        while (j<=18 && abs(w.a[j])==j) j++;
        if (j==19) masks[w.price]|=1<<(2*(w.a[1]<0)+(w.a[18]<0));
    }
    int z[64],m=0;
    for (int j=0;j<w.m;j++) {
        int x=w.a[j];
        z[m++]=x;
        if (!x) z[m++]=0;
    }
    for (int k=2;k<m;k++) {
        int x=z[k-1],y=z[k],t=z[0];
        int p=w.price+good(x,y)*(own(-x)+own(y))+!good(t,y)*(own(t)+own(y));
        if (p>2) continue;
        State v{};
        v.price=p;
        for (int j=k-1;j>=0;j--) v.add(-z[j]);
        for (int j=k;j<m;j++) v.add(z[j]);
        visit(v);
    }
}
int main(){
    for(int d:{3,6}) {
        visited.clear();
        masks[0]=masks[1]=masks[2]=0;
        State start{};
        start.add(0);
        for(int j=0;j<17;j++) start.add(1+d*j%17);
        start.add(18);
        start.add(0);
        visit(start);
        printf("stride %d: %zu states, masks %d %d %d\n",d,visited.size(),masks[0],masks[1],masks[2]);
    }
}
