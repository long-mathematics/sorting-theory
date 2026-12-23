// Emit constructive certificates. The Python reader checks the scripts and
// the independent zero-price search checks membership in the baseline class.
#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <string>
#include <string_view>
#include <unordered_set>
using namespace std;
using Word=basic_string<signed char>;

struct Hash {
    size_t operator()(const Word& w) const {
        return hash<string_view>{}(string_view((const char*)w.data(), w.size()));
    }
};
Word flip(Word w,int k) {
    reverse(w.begin(),w.begin()+k);
    for (int i=0;i<k;i++) w[i]=-w[i];
    return w;
}
bool adjacent(int x,int y) { return abs(abs(x)-abs(y))==1; }
int n,b;

bool free_goal(Word u, unordered_set<Word,Hash>& seen) {
    if (!seen.insert(u).second) return false;
    if (int(u.size())==b+2 && !u.front() && !u.back()) {
        int j=1;
        while (j<=b && abs(u[j])==j) j++;
        if (j>b) return true;
    }
    auto own=[](int x){ return x && x!=1 && x!=-b; };
    auto good=[](int x,int y){
        return x && y ? adjacent(x,y) : (abs(x+y)==1 || abs(x+y)==b);
    };
    Word z;
    for (int x:u) { z+=x; if (!x) z.push_back(0); }
    for (int k=2;k<int(z.size());k++) {
        int t=z[0],x=z[k-1],y=z[k];
        if (good(x,y) && (own(-x)||own(y))) continue;
        if (!good(t,y) && (own(t)||own(y))) continue;
        Word v;
        for (int i=0;i<int(z.size());i++) {
            int a=i<k ? -z[k-1-i] : z[i];
            if (a || v.empty() || v.back()) v+=a;
        }
        if (free_goal(v,seen)) return true;
    }
    return false;
}

// A slash separates the two phases. The sentinel 50 stands for a prefix.
bool script(Word u,bool y,int left,bool first,string& out) {
    if (!left && !first) {
        for (int i=0;i<b;i++) if (abs(u[i])!=(y?i+1:b-i)) return false;
        return y ? u.front()==-1 : u.front()==b && u.back()==-1;
    }
    if (!y && !first && u.front()==b) return false;
    if (first) {
        Word v;
        if (!y) v=Word(1,-b)+u;
        else if (abs(u.front())==2) {
            auto k=u.find(50);
            if (k!=Word::npos && k+1<u.size() && u[k+1]==1)
                v=flip(u.substr(0,k),int(k))+u.substr(k+1);
        }
        if (!v.empty() && script(v,y,left,false,out)) {
            out="/"+out;
            return true;
        }
    }
    if (left) for (int k=2;k<int(u.size());k++) {
        if (!adjacent(u[0],u[k]) || adjacent(u[k-1],u[k])) continue;
        if ((!y && abs(u[k])==b) || (y && abs(u[k-1])==50)) continue;
        if (script(flip(u,k),y,left-1,first,out)) {
            out=char(64+k)+out;
            return true;
        }
    }
    return false;
}

string find_script(Word w,bool y) {
    string out;
    if (!y) return script(flip(w,n),false,n,true,out) ? out : "-";
    Word u=Word(1,50)+w;
    u+=b;
    for (int k=2;k<int(u.size());k++)
        if (script(flip(u,k),true,n-1,true,out)) return char(64+k)+out;
    return "-";
}

bool closed(Word u,int h,int left,string& out) {
    if (left==0) {
        if (u.front()!=50 || u[1]!=1) return false;
        for (int j=2;j<b;j++) if (abs(u[j])!=j) return false;
        return true;
    }
    for (int k=2;k<int(u.size());k++) {
        if (abs(u[k])==50 || u[k-1]==50 || adjacent(u[k-1],u[k])) continue;
        bool debt=!adjacent(u[0],u[k]);
        if (debt && (u[0]!=50 || h==0)) continue;
        if (closed(flip(u,k),h-debt,left-1,out)) {
            out=char(64+k)+out;
            return true;
        }
    }
    return false;
}

void emit(const Word& w) {
    Word u(1,0);
    u+=w;
    u+=b;
    u.push_back(0);
    unordered_set<Word,Hash> seen;
    if (free_goal(u,seen)) return;
    for (int x:w) cout<<char(64+x);
    cout<<" "<<find_script(w,false)<<" "<<find_script(w,true);
    u.pop_back();
    u[0]=50;
    for (int h:{1,2}) {
        string out;
        cout<<" "<<(closed(u,h,n+h,out) ? out : "-");
    }
    cout<<"\n";
}

int main() {
    for (n=7;n<=11;n++) {
        b=n+1;
        Word w(n,0);
        iota(w.begin(),w.end(),1);
        do {
            bool ok=w.back()!=n;
            for (int i=1;i<n;i++) if (adjacent(w[i-1],w[i])) ok=false;
            if (ok) emit(w);
        } while (next_permutation(w.begin()+1,w.end()));
    }
    n=12;
    b=13;
    emit({1,6,11,4,9,2,7,12,5,10,3,8});
    emit({1,9,3,6,12,4,7,10,2,8,11,5});
}
