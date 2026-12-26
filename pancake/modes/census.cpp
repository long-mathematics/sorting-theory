// Enumerate by extending partial permutations, including words omitted by
// the script generator. The zero-price test is the independent potential BFS.
#define PANCAKE_BASELINE_LIBRARY
#include "../surplus/baseline.cpp"
#undef PANCAKE_BASELINE_LIBRARY

set<Word> listed;
void visit(Word& w, int n, int& total) {
    if (int(w.size())==n) {
        if (w.back()==n) return;
        total++;
        bool positive=!free_goal(w);
        check(positive==(listed.erase(w)==1));
        return;
    }
    for (int x=2;x<=n;x++) {
        if (abs(x-w.back())<=1 || find(w.begin(),w.end(),x)!=w.end()) continue;
        w.push_back(x);
        visit(w,n,total);
        w.pop_back();
    }
}
int main() {
    string line;
    while (getline(cin,line)) {
        Word w;
        for (char c:line.substr(0,line.find(' '))) w.push_back(c-64);
        check(listed.insert(w).second);
    }
    for (int n=1;n<=11;n++) {
        int total=0;
        auto before=listed.size();
        Word w{1};
        visit(w,n,total);
        if (total) printf("size %d eligible %d positive %zu\n",n,total,before-listed.size());
    }
    check(listed.size()==2);
    for (const auto& w:listed) check(w.size()==12 && !free_goal(w));
}
