// Independent breadth-first check using insertion weights and the potential.
// One ordinary cut or a split at a zero suffices. A leading split stutters.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <string_view>
#include <unordered_set>
#include <vector>
using namespace std;
using Word=basic_string<signed char>;
struct Hash {
    size_t operator()(const Word& w) const {
        return hash<string_view>{}(string_view((const char*)w.data(),w.size()));
    }
};
void check(bool p) { if (!p) abort(); }
void append(Word& v,int x) {
    if (x || v.empty() || v.back()) v+=x;
}
int own(int x) { return x && x!=1 && x!=-18; }
int potential(const Word& w) {
    int q=0;
    for (size_t i=1;i<w.size();i++) {
        int x=abs(w[i-1]),y=abs(w[i]);
        if ((x && y) ? abs(x-y)==1 : (x+y==1 || x+y==18))
            q+=own(-w[i-1])+own(w[i]);
    }
    return q;
}
void solve(int stride,string script) {
    Word start(1,0);
    for (int j=0;j<17;j++) start+=1+stride*j%17;
    start+=18;
    // Check the price-three insertion with a single opaque prefix token.
    Word u=start; u[0]=50;
    int total=0;
    for (int code:script) {
        int k=code-64;
        check(2<=k && k<19 && abs(u[k])!=50 && u[k-1]!=50 && u[0]!=-50);
        check(u[0]!=1 && u[k]!=1);
        total+=(u.front()!=50 && own(u.front()))+own(u[k]);
        reverse(u.begin(),u.begin()+k);
        for (int j=0;j<k;j++) u[j]=-u[j];
    }
    check(total==37 && u[0]==50 && u[1]==1 && u[18]==18);
    for (int i=1;i<=18;i++) check(abs(u[i])==i);
    start.push_back(0);
    check(!potential(start));
    // The key ends with the price so far.
    start.push_back(0);
    unordered_set<Word,Hash> seen;
    vector<const Word*> queue{&*seen.insert(start).first};
    int masks[3]{};
    for (size_t i=0;i<queue.size();i++) {
        Word w=*queue[i];
        int paid=w.back();
        w.pop_back();
        if (w.size()==20 && !w.front() && !w.back()) {
            int j=1;
            while (j<=18 && abs(w[j])==j) j++;
            if (j>18) masks[paid]|=1<<(2*(w[1]<0)+(w[18]<0));
        }
        int weight=paid+potential(w)+own(w.front());
        for (size_t k=1;k<w.size();k++) for (int split=0;split<=1;split++) {
            if (split ? w[k]!=0 : k==1 && w.front()!=0) continue;
            Word v;
            v.reserve(w.size()+2);
            if (split) append(v,0);
            for (size_t j=k;j>0;j--) append(v,-w[j-1]);
            for (size_t j=k;j<w.size();j++) append(v,w[j]);
            int next=weight+own(w[k])-potential(v);
            check(next>=paid);
            if (next>2) continue;
            v+=next;
            auto [it,fresh]=seen.insert(v);
            if (fresh) queue.push_back(&*it);
        }
    }
    printf("stride %d: %zu states, masks %d %d %d\n",stride,seen.size(),masks[0],masks[1],masks[2]);
    check(!masks[0] && masks[1]==8 && (masks[2]&7)==6);
}
int main() {
    solve(3,"BGLJHFDMRNLHFDJCJPCP");
    solve(6,"ECEICIQCEGIMHRDMOJQL");
}
