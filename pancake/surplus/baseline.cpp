// Reuse the potential calculation from ../capacity/verify.cpp to audit the DFS.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <set>
#include <vector>
using namespace std;
using Word = vector<int>;

void check(bool ok) {
    if (!ok) {
        fputs("invalid certificate or count\n",stderr);
        exit(1);
    }
}

bool sorted_stack(const Word& w,int b) {
    if (int(w.size())!=b+2 || w.front() || w.back()) return false;
    for (int j=1;j<=b;j++) if (abs(w[j])!=j) return false;
    return true;
}

void append(Word& w,int i) {
    if (i || w.empty() || w.back()) w.push_back(i);
}

// Classify singletons independently by testing preservation of zero price.
// At price zero the accumulated insertion weight is exactly Q.
bool free_goal(const Word& block) {
    int b=int(block.size())+1;
    auto owns=[b](int x){ return x!=0 && x!=1 && x!=-b; };
    auto potential=[&](const Word& w){
        int sum=0;
        for (size_t i=1;i<w.size();i++) {
            int x=abs(w[i-1]), y=abs(w[i]);
            bool good=x && y ? abs(x-y)==1 : x+y==1 || x+y==b;
            if (good) sum+=owns(-w[i-1])+owns(w[i]);
        }
        return sum;
    };
    Word start{0};
    start.insert(start.end(),block.begin(),block.end());
    start.push_back(b);
    start.push_back(0);
    check(potential(start)==0);
    vector<Word> queue{start};
    set<Word> seen{start};
    for (size_t i=0;i<queue.size();i++) {
        Word w=queue[i];
        if (sorted_stack(w,b)) return true;
        int total=potential(w)+owns(w.front());
        // Ordinary cut before w[k], or split the outside run at w[k].
        // A cut inside the leading run is a stutter.
        for (size_t k=1;k<w.size();k++) for (int split=0;split<=1;split++) {
            if (split && w[k]) continue;
            if (!split && k==1 && w[0]) continue;
            Word v;
            v.reserve(w.size()+1);
            if (split) append(v,0);
            for (size_t j=k;j>0;j--) append(v,-w[j-1]);
            for (size_t j=k;j<w.size();j++) append(v,w[j]);
            if (potential(v)==total+owns(w[k]) && seen.insert(v).second)
                queue.push_back(v);
        }
    }
    return false;
}

#include <iostream>
#include <string>
#ifndef PANCAKE_BASELINE_LIBRARY
int main() {
    string row;
    int count=0;
    while (getline(cin,row)) {
        Word word;
        for (char c:row) {
            if (c==' ') break;
            word.push_back(c-64);
        }
        check(!word.empty() && !free_goal(word));
        count++;
    }
    check(count==75461);
    printf("positive baselines verified for %d distinct rows\n",count);
}
#endif
