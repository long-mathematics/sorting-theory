// Generate joint histories by reusing paths on related block words.
// This is a heuristic. The verifier never uses templates or search pruning.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <functional>
#include <iostream>
#include <map>
#include <memory>
#include <numeric>
#include <sstream>
#include <string>
#include <string_view>
#include <unordered_set>
#include <vector>
using namespace std;
using W=basic_string<signed char>;
struct Hash {size_t operator()(const W& w)const{return hash<string_view>()(string_view((const char*)w.data(),w.size()));}};
void add(W&w,int i){if(i||w.empty()||w.back())w+=i;}
using Cut=array<int,4>; // owner coordinates -> t,-x,y, which occurrence of 00

// Block j has labels from a[j]+1 through a[j+1]+1, inclusive.
struct Frame {
 int a[9],own[201],m;
 W start;
 Frame(vector<W> b){
   m=int(b.size());start.push_back(0);fill(own,own+201,0);
   for(int j=1;j<=m;j++){
    a[j]=int(start.size())-1;
    for(int x:b[j-1]){int i=x+a[j];start+=i;own[100-i]=own[101+i]=j;}
   }
   a[m+1]=int(start.size())-1;
   start+=int(start.size());start.push_back(0);
 }
 int owner(int x){return own[100+x];}
 int mapto(int x,Frame& f){
    int j=owner(x);if(!j) return x>=0?x:-f.a[m+1]-1;
    return x+(x>0?1:-1)*(f.a[j]-a[j]);
 }
 int internal(Cut e){int j=owner(e[0]);return j==owner(e[1])&&j==owner(e[2])?j:0;}
 bool goal(W& u){
   if(u.size()!=start.size()||u.front()||u.back())return false;
   for(int i=1;i+1<int(u.size());i++)if(abs(u[i])!=i)return false;
   return true;
 }
};
W expand(const W& u){W z;for(int x:u){z+=x;if(!x)z.push_back(0);}return z;}
W flip(const W& z,int k){W v;for(int j=k-1;j>=0;j--)add(v,-z[j]);for(int j=k;j<int(z.size());j++)add(v,z[j]);return v;}
Cut cut(const W& z,int k){
 int idx=0;
 if(!z[k-1]&&!z[k])for(int i=0;i<k;i++)idx+=!z[i];
 return {z[0],-z[k-1],z[k],idx};
}
struct Path{
 Frame f;
 vector<Cut> ev;W end;
 Path(vector<W> blocks,vector<int> cuts):f(blocks){
   W u=f.start;
   for(int k:cuts){
      auto z=expand(u);if(k<2 || k>=int(z.size()))abort();ev.push_back(cut(z,k));u=flip(z,k);
   }
   if(!f.goal(u))abort();
   end=u;
 }
};

// Vary one block, fixing the other ports in every shared event.
struct Fit{
 Path &p;Frame g;
 int j;
 int n;
 vector<Cut> plan,ans;
 unordered_set<W,Hash> seen;
 Fit(Path &p,vector<W> blocks,int j):p(p),g(blocks),j(j),n(blocks[j-1].size()){
   for(Cut c:p.ev)if(p.f.internal(c)!=j)plan.push_back(c);

 }
 int fuel=200000;
 bool dfs(W u,int step=0,int id=0){
   if(--fuel<0 || ans.size()>240)return false;
   if(step==int(plan.size()) && g.goal(u)&& id==1 && (u[g.a[j]+1]>0)==(p.end[p.f.a[j]+1]>0) && (u[g.a[j+1]+1]<0)==(p.end[p.f.a[j+1]+1]<0))return true;
   u+=step;u+=id;if(!seen.insert(u).second)return false;u.pop_back();u.pop_back();
   auto z=expand(u);
   auto own=[&](int x){return g.owner(x)==j;};
   auto label=[&](int x){int r=abs(x)-g.a[j];return r>0&&r<=n+1?r:0;};
   auto good=[&](int x,int y){
     int a=label(x),b=label(y);return a&&b?abs(a-b)==1:a+b==1||a+b==n+1;
   };
   for(int k=2;k<int(z.size());k++){
     int t=z[0],x=z[k-1],y=z[k];
     int dest=id+good(x,y)*(own(-x)+own(y))+(!good(t,y))*(own(t)+own(y));
     if(dest>1)continue;
     auto c=cut(z,k);bool inside=g.internal(c)==j;
     if(!inside){
        if(step>=int(plan.size()))continue;
        bool ok=c[3]==plan[step][3];
        for(int r=0;r<3;r++){
          int x=plan[step][r];
          if(p.f.owner(x)==j?g.owner(c[r])!=j:c[r]!=p.f.mapto(x,g))ok=false;
        }
        if(!ok)continue;
     }
     ans.push_back(c);
     if(dfs(flip(z,k),step+!inside,dest))return true;
     ans.pop_back();if(fuel<0)return false;
   }
   return false;
 }
};

struct Piece{
 vector<vector<Cut>> inner;
 vector<Cut> bridges;
 bool ok=false;
};


// Cache solutions by block and position. Assemble the local cuts between
// successive shared events, then try the resulting history on the whole word.
struct Family{
 Path p;
 int m;
 vector<W> base;
 vector<Cut> events;
 map<W,Piece> pool[6];
 Family(vector<W> words,vector<int> cuts):p(words,cuts),m(words.size()),base(words){
    for(auto c:p.ev)if(!p.f.internal(c))events.push_back(c);
 }
 Piece *piece(int j,W w){
   auto &cache=pool[j];
   if(cache.count(w))return &cache.at(w);
   Piece &q=cache[w];
   auto blocks=base;blocks[j-1]=w;
   Fit t(p,blocks,j);
   if(!t.dfs(t.g.start))return &q;
   q.ok=true;q.inner.emplace_back();
   for(Cut c:t.ans){
      int x=t.g.internal(c);
      if(x && x!=j)continue;
      for(int r=0;r<3;r++)if(t.g.owner(c[r])==j)c[r]+=(c[r]<0?1:-1)*t.g.a[j];
      if(x)q.inner.back().push_back(c);
      else{q.bridges.push_back(c);q.inner.emplace_back();}
   }
   if(q.bridges.size()!=events.size())abort();
   return &q;
 }
 bool run(const vector<W>& blocks){
   Piece *q[6];
   for(int j=1;j<=m;j++){
      q[j]=piece(j,blocks[j-1]);if(!q[j]->ok)return false;
   }
   Frame f(blocks);
   W u=f.start;
   int totals[6]={};
   vector<int> output;
   auto go=[&](Cut c){
      if(c[0]!=u.front())return false;
      auto z=expand(u);
      int k=2;while(k<int(z.size()) && (-z[k-1]!=c[1]||z[k]!=c[2]||(c[3]&&cut(z,k)[3]!=c[3])))k++;
      if(k>=int(z.size()))return false;
      output.push_back(k);
      totals[f.owner(z[0])]++;totals[f.owner(z[k])]++;
      u=flip(z,k);return true;
   };
   for(int i=0;i<=int(events.size());i++){
      for(int j=1;j<=m;j++)for(Cut c:q[j]->inner[i]){
        for(int r=0;r<3;r++)c[r]+=(c[r]>0?1:-1)*f.a[j];
        if(!go(c))return false;
      }
      if(i==int(events.size()))break;
      Cut c=events[i];
      for(int r=0;r<3;r++){
        int j=p.f.owner(c[r]);
        if(!j)c[r]=p.f.mapto(c[r],f);
        else{int x=q[j]->bridges[i][r];c[r]=x+(x>0?1:-1)*f.a[j];}
      }
      if(!go(c))return false;
   }
   if(!f.goal(u))return false;
   for(int j=1;j<=m;j++){
      if(totals[j]!=2*int(blocks[j-1].size())+1)return false;
      if(u[1+f.a[j]]>0&&u[1+f.a[j+1]]>0)return false;
   }
   if(output.size()>255) abort();
   putchar(output.size());
   for(int k:output)putchar(k);
   return true;
 }
};
// Find zero-price histories by depth first search. A failure is exhaustive.
bool free_path(W u, int b, unordered_set<W, Hash>& seen) {
    if (!seen.insert(u).second) return false;
    if (int(u.size()) == b+2 && !u.front() && !u.back()) {
        int j=1;
        while (j<=b && abs(u[j])==j) j++;
        if (j>b) return true;
    }
    auto own=[b](int x){ return x && x!=1 && x!=-b; };
    auto good=[b](int x,int y){
        x=abs(x); y=abs(y);
        return x && y ? abs(x-y)==1 : (x+y==1 || x+y==b);
    };
    W z=expand(u);
    for (int k=2;k<int(z.size());k++) {
        int t=z[0],x=z[k-1],y=z[k];
        if (good(x,y) && (own(-x)||own(y))) continue;
        if (!good(t,y) && (own(t)||own(y))) continue;
        if (free_path(flip(z,k),b,seen)) return true;
    }
    return false;
}

int main(int argc, char **argv) {
    if (argc!=2) return 2;
    vector<unique_ptr<Family>> fam[6];
    ifstream in(argv[1]);
    string line;
    while (getline(in,line)) {
        istringstream ss(line);
        string w;
        vector<W> blocks;
        while (ss>>w && w!=":") {
            W u;
            for (char c:w) u+=c-64;
            if (u.size()<7 || u.size()>10) abort();
            for (int i=1;i<=int(u.size());i++)
                if (count(u.begin(),u.end(),i)!=1) abort();
            blocks.push_back(u);
        }
        if (blocks.size()<2 || blocks.size()>5) abort();
        int k;
        vector<int> cuts;
        while (ss>>k) cuts.push_back(k);
        fam[blocks.size()].push_back(make_unique<Family>(blocks,cuts));
    }
    vector<W> pool[11];
    for (int n=7;n<=10;n++) {
        W w(n,0);
        iota(w.begin(),w.end(),1);
        do {
            bool eligible=w.back()!=n;
            for (int i=1;i<n;i++) if (abs(w[i]-w[i-1])==1) eligible=false;
            if (!eligible) continue;
            Frame f({w});
            unordered_set<W, Hash> seen;
            if (!free_path(f.start,n+1,seen)) pool[n].push_back(w);
        } while (next_permutation(w.begin()+1,w.end()));
    }

    // One byte for the path length, then one byte per prefix cut.
    vector<W> list;
    function<void(int)> search=[&](int budget) {
        if (list.size()>=2) {
            bool ok=false;
            for (auto &f:fam[list.size()]) if (f->run(list)) { ok=true; break; }
            if (!ok) { cerr<<"missing path\n"; exit(1); }
        }
        for (int n=7;n<=min(budget+6,10);n++) for (auto &w:pool[n]) {
            list.push_back(w);
            search(budget+6-n);
            list.pop_back();
        }
    };
    search(5);
    return fflush(stdout)!=0;
}
