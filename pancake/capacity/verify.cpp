// Standalone verifier. Input contains only cut positions in canonical order.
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

vector<Word> pool[11];
int eligible[11]={};
void enumerate(Word& w,int n) {
    if (int(w.size())==n) {
        if (w.back()!=n) {
            eligible[n]++;
            if (!free_goal(w)) pool[n].push_back(w);
        }
        return;
    }
    for (int x=2;x<=n;x++) {
        if (abs(w.back()-x)<=1 || find(w.begin(),w.end(),x)!=w.end()) continue;
        w.push_back(x);
        enumerate(w,n);
        w.pop_back();
    }
}

int byte_in() {
    int v=getchar();
    check(v!=EOF);
    return v;
}
int count_by_length[6]={};
long long moves=0;
void replay(const vector<Word>& blocks) {
    Word w{0}, ends{1};
    w.reserve(100);
    for (auto& block:blocks) {
        int shift=ends.back()-1;
        for (int x:block) w.push_back(shift+x);
        ends.push_back(ends.back()+int(block.size()));
    }
    int last=ends.back();
    w.push_back(last);
    w.push_back(0);
    Word inserted(blocks.size(),0), z;
    z.reserve(128);
    int steps=byte_in();
    moves+=steps;
    while (steps--) {
        z.clear();
        for (int x:w) {
            z.push_back(x);
            if (!x) z.push_back(0);
        }
        int k=byte_in();
        check(k>=2 && k<int(z.size()));
        for (int x:{z[0],z[k]}) {
            for (size_t i=0;i<blocks.size();i++) {
                if ((ends[i]<=-x && -x<ends[i+1]) ||
                    (ends[i]<x && x<=ends[i+1])) inserted[i]++;
            }
        }
        reverse(z.begin(),z.begin()+k);
        for (int i=0;i<k;i++) z[i]=-z[i];
        w.clear();
        for (int x:z) append(w,x);
    }
    check(sorted_stack(w,last));
    for (size_t i=0;i<blocks.size();i++) {
        check(inserted[i]==2*int(blocks[i].size())+1);
        check(w[ends[i]]<0 || w[ends[i+1]]<0);
    }
    count_by_length[blocks.size()]++;
}

void all_words(vector<Word>& list,int defect) {
    if (list.size()>=2) replay(list);
    for (int n=7;n<=10;n++) if (defect+n-6<=5) {
        for (const auto& w:pool[n]) {
            list.push_back(w);
            all_words(list,defect+n-6);
            list.pop_back();
        }
    }
}

int main() {
    const int totals[]={0,0,0,0,0,2,10,68,500,4174,38774};
    const size_t costly[]={0,0,0,0,0,0,0,15,43,738,5556};
    for (int n=1;n<=10;n++) {
        Word block{1};
        enumerate(block,n);
        check(eligible[n]==totals[n] && pool[n].size()==costly[n]);
        if (n>=5) printf("size %d   eligible %d   positive %zu\n",n,eligible[n],pool[n].size());
    }
    vector<Word> list;
    all_words(list,0);
    check(getchar()==EOF && !ferror(stdin));
    const int counts[]={0,0,255652,613755,631125,759375};
    int sum=0;
    for (int m=2;m<=5;m++) {
        check(count_by_length[m]==counts[m]);
        sum+=count_by_length[m];
        printf("%d blocks   %d histories\n",m,count_by_length[m]);
    }
    printf("verified %d histories with %lld cuts\n",sum,moves);
}
