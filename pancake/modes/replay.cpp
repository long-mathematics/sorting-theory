// Read only concrete cuts and omissions, independently of the template search.
#include <algorithm>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
void check(bool b) {
    if (!b) {
        cerr<<"invalid path or stream\n";
        exit(1);
    }
}

int main(int argc,char** argv) {
    check(argc==4);
    int skipped=atoi(argv[1]);
    check(skipped==1 || skipped==2);
    ifstream req(argv[2]), witness(argv[3],ios::binary);
    check(bool(req) && bool(witness));
    string line;
    size_t paths=0,cuts=0,deletions=0,insertions=0;
    while (getline(req,line)) {
        vector<string> list;
        istringstream st(line);
        string a;
        while (st>>a) list.push_back(a);
        int n=witness.get();
        check(n>0);
        string path(n,' ');
        witness.read(path.data(),n);
        vector<int> positive;
        int prev=-1;
        for (int j=0;j<skipped;j++) {
            int d=witness.get();
            check(d>prev);
            prev=d;
            d-=j;
            check(d>=0 && d<int(list.size()));
            char kind=list[d][0];
            check(kind=='D' || kind=='P');
            if (kind=='D') deletions++;
            else {
                insertions++;
                positive.push_back(d);
            }
            list.erase(list.begin()+d);
        }
        vector<int> bounds{1}, h, u{0}, v;
        for (auto& block:list) {
            for (auto it=block.begin()+1;it!=block.end();++it)
                u.push_back(*it-'A'+bounds.back());
            bounds.push_back(u.size());
            h.push_back(-2*(int(block.size())-1));
        }
        u.push_back(u.size());
        u.push_back(0);
        v.reserve(200);
        for (unsigned char k:path) {
            v.clear();
            for (int x:u) {
                v.push_back(x);
                if (!x) v.push_back(0);
            }
            check(k>1 && k<v.size());
            for (int x:{v[0],v[k]}) for (int r=0;r<int(h.size());r++) {
                if ((bounds[r]<=-x && -x<bounds[r+1]) ||
                    (bounds[r]<x && x<=bounds[r+1])) h[r]++;
            }
            u.clear();
            for (int j=0;j<int(v.size());j++) {
                int x=j<k ? -v[k-1-j] : v[j];
                if (x || u.empty() || u.back()) u.push_back(x);
            }
        }
        check(int(u.size())==bounds.back()+2 && u[0]==0 && u.back()==0);
        for (int j=1;j<=bounds.back();j++) check(abs(u[j])==j);
        for (int j=0;j<int(h.size());j++)
            check(h[j]==1 && (u[bounds[j]]<0 || u[bounds[j+1]]<0));
        for (int idx:positive) check(u[bounds[idx]]>0);
        paths++;
        cuts+=n;
    }
    check(req.eof() && !req.bad() && witness.get()==-1 && !witness.bad());
    cout<<paths<<" verified with "<<cuts<<" cuts, D="<<deletions<<" P="<<insertions<<endl;
}
