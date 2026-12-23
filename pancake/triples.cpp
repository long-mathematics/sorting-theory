// Independent check by full three-block states, without pair graphs.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <set>
#include <vector>
#include <string>
using namespace std;
using Word = basic_string<signed char>;

void append(Word& v,int x) {
    if (x || v.empty() || v.back()) v.push_back(x);
}

struct Window {
    int lo,hi;
    int at(int x) const {
        if(abs(x)<lo || abs(x)>hi) return 0;
        return x>0 ? x-lo+1 : x+lo-1;
    }
    Word view(const Word& w) const {
        Word v;
        for(int x:w) append(v,at(x));
        return v;
    }
    int own(int x) const {
        return x && x!=1 && x!=-(hi-lo+1);
    }
    int potential(const Word& w) const {
        int q=0;
        for(size_t i=1;i<w.size();i++) {
            int a=abs(w[i-1]),b=abs(w[i]);
            if(a && b ? abs(a-b)==1 : (a+b==1 || a+b==hi-lo+1))
                q+=own(-w[i-1])+own(w[i]);
        }
        return q;
    }
};

using Node = pair<Word,Word>; // stack, cumulative insertion weights
using Graph = map<Node,vector<Node>>;

// A comma-free compressed word can be cut at any ordinary boundary,
// or inside a zero run. The latter leaves one zero on either side.
template<class Callback>
void successors(const Node& node,const vector<Window>& windows,Callback visit) {
    const auto& w=node.first;
    for(size_t k=1;k<w.size();k++) for(int split=0;split<=1;split++) {
        if(split && w[k]) continue;
        if(!split && k==1 && w[0]) continue;
        Word v;
        if (split) append(v,0);
        for(size_t i=k;i>0;--i) append(v,-w[i-1]);
        for(size_t i=k;i<w.size();i++) append(v,w[i]);
        Word d=node.second;
        for(size_t j=0;j<windows.size();j++) {
            auto &s=windows[j];
            d[j]+=s.own(s.at(w.front()))+s.own(s.at(w[k]));
        }
        visit(Node{v,d});
    }
}

Word initial(const Word& block) {
    Word w(1,0);
    w+=block;
    w.push_back(block.size()+1);
    w.push_back(0);
    return w;
}

bool target(const Word& w,int b) {
    if(int(w.size())!=b+2 || w.front() || w.back()) return false;
    for(int i=1;i<=b;i++) if(abs(w[i])!=i) return false;
    return true;
}

set<Node> viable(const Word& block,int left=0,int right=0) {
    int b=int(block.size())+1;
    vector<Window> one{{1,b}};
    vector<Node> todo{{initial(block),Word(1,0)}},ends;
    Graph back;
    back[todo.front()];
    for(size_t i=0;i<todo.size();i++) {
        Node u=todo[i];
        if(target(u.first,b) && (!left || u.first[1]*left>0)
                && (!right || u.first[b]*right>0)) ends.push_back(u);
        successors(u,one,[&](Node v) {
            if(v.second[0]-one[0].potential(v.first)>1) return;
            if(!back.count(v)) todo.push_back(v);
            back[v].push_back(u);
        });
    }
    set<Node> live(ends.begin(),ends.end());
    for(size_t i=0;i<ends.size();i++)
        for(auto &u:back.at(ends[i]))
            if(live.insert(u).second) ends.push_back(u);
    return live;
}

void check(const Word& mid,bool daa=false) {
    Word whole;
    vector<Window> windows;
    vector<set<Node>> keep;
    Word d{1,11,3,6,9,4,7,10,5,8,2},e{1,11,5,8,3,6,9,4,7,10,2};
    const int signs[]={1,-1,-1,1};
    for(auto& block:vector<Word>{d,mid,daa ? mid : e}) {
        int k=int(keep.size());
        keep.push_back(daa ? viable(block,signs[k],signs[k+1]) : viable(block));
        int a=int(whole.size());
        for(int x:block) whole.push_back(a+x);
        windows.push_back({a+1,int(whole.size())+1});
    }
    vector<Node> todo{{initial(whole),Word(3,0)}};
    set<Node> seen{todo.front()};
    while(!todo.empty()) {
        Node u=todo.back();
        todo.pop_back();
        if(target(u.first,whole.size()+1)) abort();
        successors(u,windows,[&](Node v) {
            for(int i=0;i<3;i++) {
                if(!keep[i].count({windows[i].view(v.first),Word(1,v.second[i])})) return;
            }
            if(seen.insert(v).second) todo.push_back(v);
        });
    }
    printf("size %zu: %zu joint states, no target\n",whole.size(),seen.size());
    if(seen.size()!=(daa ? 340783u : (mid.size()==8 ? 370156u : 331784u))) abort();
}

int main(int argc,char** argv) {
    if(argc==2 && string(argv[1])=="--daa") {
        check({1,4,7,2,5,8,3,6},true);
        return 0;
    }
    check({1,4,7,2,5,8,3,6});
    check({1,6,11,4,9,2,7,12,5,10,3,8});
}
