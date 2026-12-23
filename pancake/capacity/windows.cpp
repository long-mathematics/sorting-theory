// Enumerate joint paths in adjacent pairs, then intersect projected transitions.
#include <algorithm>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <string_view>
#include <unordered_map>
#include <vector>
using namespace std;
using Word = basic_string<signed char>;
using Edge = pair<Word,Word>;
const map<char,Word> words{
    {'D',{1,11,3,6,9,4,7,10,5,8,2}},
    {'E',{1,11,5,8,3,6,9,4,7,10,2}},
    {'M',{1,6,11,4,9,2,7,12,5,10,3,8}},
    {'A',{1,4,7,2,5,8,3,6}}
};
struct Hash {
    size_t operator()(const Word& w) const {
        return hash<string_view>()(string_view((const char*)w.data(),w.size()));
    }
};
void add(Word& v,int a) {
    if (a || v.empty() || v.back()) v.push_back(a);
}
struct Span {
    int a,b;  // first label, number of retained labels
    int code(int x) const {
        if (abs(x)<a || abs(x)>=a+b) return 0;
        return x>0 ? x-a+1 : x+a-1;
    }
    int own(int x) const { return x && x!=1 && x!=-b; }
    bool good(int i,int j) const {
        i=abs(i); j=abs(j);
        return i && j ? abs(i-j)==1 : (i+j==1 || i+j==b);
    }
    int price(int t,int x,int y) const {
        t=code(t); x=code(x); y=code(y);
        return good(x,y)*(own(-x)+own(y)) + !good(t,y)*(own(t)+own(y));
    }
    Word project(const Word& w,int d) const {
        Word v;
        for(int x:w) add(v,code(x));
        v.push_back(d);
        return v;
    }
};
struct Graph {
    string letters;
    vector<Span> spans;
    unordered_map<Word,int,Hash> ids;
    vector<Word> nodes;   // encoded word followed by one price per block
    vector<vector<int>> back;
    vector<int> live;     // bit j means that final sign pattern j is reachable
    Word raw(int i) const { return nodes[i].substr(0,nodes[i].size()-letters.size()); }
    Word project(int i,int k) const {
        return spans[k].project(raw(i),nodes[i][nodes[i].size()-letters.size()+k]);
    }
    int insert(Word w) {
        auto [it,fresh]=ids.emplace(w,int(nodes.size()));
        if (fresh) { nodes.push_back(w); back.emplace_back(); live.push_back(0); }
        return it->second;
    }
    Graph(string name,const map<char,Graph>& singles): letters(name) {
        Word w(1,0);
        for(char ch:name) {
            int a=int(w.size());
            spans.push_back({a,int(words.at(ch).size())+1});
            for(int x:words.at(ch)) w.push_back(x+a-1);
        }
        int last=int(w.size()),m=int(name.size());
        w.push_back(last); w.push_back(0);
        insert(w+Word(m,0));
        vector<int> queue;
        for(int i=0;i<int(nodes.size());i++) {
            Word u=raw(i);
            Word d=nodes[i].substr(u.size());
            if (int(u.size())==last+2 && !u.front() && !u.back()) {
                int j=1;
                while(j<=last && abs(u[j])==j) j++;
                if (j>last) {
                    if (d!=Word(m,1)) abort();
                    int mask=0;
                    for(auto s:spans) mask=2*mask+(u[s.a]<0);
                    mask=2*mask+(u[last]<0);
                    live[i]=1<<mask;
                    queue.push_back(i);
                }
            }
            Word z;
            for(int x:u) { z.push_back(x); if(!x) z.push_back(0); }
            for(int k=2;k<int(z.size());k++) {
                Word e=d;
                bool ok=true;
                for(int j=0;j<m;j++) {
                    e[j]+=spans[j].price(z[0],z[k-1],z[k]);
                    if(e[j]>1) { ok=false; break; }
                }
                if(!ok) continue;
                Word v;
                for(int j=k-1;j>=0;j--) add(v,-z[j]);
                for(int j=k;j<int(z.size());j++) add(v,z[j]);
                if(m>1) for(int j=0;j<m;j++) {
                    const auto& g=singles.at(name[j]);
                    auto it=g.ids.find(spans[j].project(v,e[j]));
                    if(it==g.ids.end() || !g.live[it->second]) { ok=false; break; }
                }
                if(ok) {
                    int id=insert(v+e);
                    back[id].push_back(i);
                }
            }
        }
        for(size_t j=0;j<queue.size();j++) {
            int v=queue[j];
            for(int u:back[v]) if(live[v]&~live[u]) {
                live[u]|=live[v];
                queue.push_back(u);
            }
        }
    }
};
struct View {
    set<Edge> edges;
    set<Word> goals;
};
using Key=pair<string,int>;
map<Key,View> leftSide,rightSide;
void save(const Graph& g) {
    for(int mask=0;mask<8;mask++) if(g.live[0]&(1<<mask)) {
        for(int side=0;side<2;side++) {
            View& p=(side?rightSide:leftSide)[{g.letters,mask}];
            for(int i=0;i<int(g.nodes.size());i++) if(g.live[i]&(1<<mask)) {
                Word v=g.project(i,side);
                Word raw=g.raw(i);
                int last=g.spans[1].a+g.spans[1].b-1;
                bool goal=int(raw.size())==last+2 && !raw[0] && !raw.back();
                for(int j=1;goal && j<=last;j++) goal=abs(raw[j])==j;
                if(goal && (4*(raw[1]<0)+2*(raw[g.spans[1].a]<0)+(raw[last]<0))==mask)
                    p.goals.insert(v);
                for(int j:g.back[i]) {
                    auto u=g.project(j,side);
                    if(u!=v) p.edges.insert({u,v});
                }
            }
        }
    }
}
bool compatible(const Word& start,const View& f,const View& g) {
    map<Word,vector<Word>> adj;
    for(auto& e:f.edges) if(g.edges.count(e)) adj[e.first].push_back(e.second);
    set<Word> seen{start};
    vector<Word> todo{start};
    for(size_t i=0;i<todo.size();i++) {
        auto u=todo[i];
        if(f.goals.count(u) && g.goals.count(u)) return true;
        for(auto& v:adj[u]) if(seen.insert(v).second) todo.push_back(v);
    }
    return false;
}
int main() {
    map<char,Graph> singles;
    for(auto& [x,u]:words) singles.emplace(x,Graph(string(1,x),singles));
    for(auto& [x,g]:singles) {
        cout<<x;
        for(int i=0;i<4;i++) if(g.live[0]&(1<<i)) cout<<" "<<i;
        cout<<endl;
    }
    for(auto& [x,u]:words) for(auto& [y,v]:words) {
        string pair{x,y};
        Graph g(pair,singles);
        save(g);
        cout<<pair;
        for(int m=0;m<8;m++) if(g.live[0]&(1<<m)) cout<<" "<<m;
        cout<<endl;
    }
    for(auto& [x,u]:words) for(auto& [y,g]:singles) for(auto& [z,v]:words) {
        cout<<string{x,y,z};
        for(int m=0;m<16;m++) {
            auto l=rightSide.find({string{x,y},m>>1});
            auto r=leftSide.find({string{y,z},m&7});
            if(l!=rightSide.end() && r!=leftSide.end() &&
               compatible(g.nodes[0],l->second,r->second)) cout<<" "<<m;
        }
        cout<<endl;
    }
}
