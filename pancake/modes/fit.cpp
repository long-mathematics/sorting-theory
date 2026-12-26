// Only a generator. The verifier receives cuts and the omitted position.
#define main capacity_main
#include "../capacity/generate.cpp"
#undef main

W decode(const string& s) {
    W w;
    for (char c:s) w+=c-64;
    return w;
}

int main(int argc,char** argv) {
    vector<unique_ptr<Family>> families[6];
    string line;
    if (argc<3) return 2;
    const int skipped=atoi(argv[1]);
    if (skipped!=1 && skipped!=2) return 2;
    for (int i=2;i<argc;i++) {
        ifstream file(argv[i]);
        if (!file) return 2;
        while (getline(file,line)) {
            istringstream in(line);
            string s;
            vector<W> words;
            while (in>>s && s!=":") words.push_back(decode(s));
            if (words.size()<2 || words.size()>5) return 2;
            int k;
            vector<int> cuts;
            while (in>>k) cuts.push_back(k);
            families[words.size()].push_back(make_unique<Family>(words,cuts));
        }
    }
    while (getline(cin,line)) {
        istringstream in(line);
        string s,kind;
        vector<W> words;
        while (in>>s) {
            words.push_back(decode(s.substr(1)));
            kind+=s[0];
        }
        int n=words.size();
        if (n-skipped<2 || n-skipped>5) return 2;
        vector<vector<int>> options;
        for (int i=0;i<n;i++) if (kind[i]!='N') {
            if (skipped==1) options.push_back({i});
            else for (int j=i+1;j<n;j++) if (kind[j]!='N') options.push_back({i,j});
        }
        if (skipped==1) {
            auto key=[&](const vector<int>& a) {
                return make_pair(kind[a[0]],-int(words[a[0]].size()));
            };
            stable_sort(options.begin(),options.end(),[&](const auto& a,const auto& b){
                return key(a)<key(b);
            });
        }
        bool done=false;
        for (auto& omit:options) {
            auto rest=words;
            for (auto i=omit.rbegin();i!=omit.rend();i++) rest.erase(rest.begin()+*i);
            for (auto &p:families[n-skipped]) {
                bool ok=true;
                for (int j=0;j<skipped;j++) {
                    int i=omit[j],seam=i-j;
                    if (kind[i]!='D' && p->p.end[p->p.f.a[seam+1]+1]<0) ok=false;
                }
                if (ok && p->run(rest)) { // emits length and cuts
                    for (int i:omit) putchar(i);
                    done=true;
                    break;
                }
            }
            if (done) break;
        }
        if (!done) {
            cerr<<"missing certificate for "<<line<<"\n";
            return 1;
        }
    }
    return fflush(stdout)!=0;
}
