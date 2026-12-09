// Reuse the exact rectangle verifier and its public-comparison recurrence.
#define main archived_rectangles_main
#include "../rectangles.cpp"
#undef main

#ifdef NDEBUG
#error The child certificate must be replayed with assertions enabled.
#endif

// Enumerate unconditional candidates, including every integer equality depth.
// The base row pass and the two moving windows are justified in README.md.
void write_candidates(const DP& lower) {
    int seed = get_upper(17,33,5,9)[17][33];
    auto upper = get_upper(20,54,5,10,seed);
    auto other = get_upper(20,54,4,11,seed);
    for (int i=1; i<=20; ++i) for (int j=1; j<=54; ++j)
        upper[i][j] = min(upper[i][j],other[i][j]);

    for (int n : {39,40,42,44,46,48,50,54}) {
        const auto& box = lower.D[20][n];
        for (int i=2; i<20; ++i) for (int j=1; j<=n; ++j) {
            int position = (i-1)*n+j-1;
            if (2*position>=20*n) continue;
            int first_depth = max(box.d.get(0,0),
                1+max(box.lesser[position].get(0,0),
                      box.lesser[20*n-1-position].get(0,0)));
            for (int d=first_depth; d<=upper[19][n]; ++d)
                if (!cap_check(20,n,i,j,d,upper,lower))
                    cout << n << ' ' << i << ' ' << j << ' ' << d << '\n';
        }
    }
}

int main(int argc, char** argv) {
    DP lower(20,54);
    lower.init();
    if (argc==2 && string(argv[1])=="roots") {
        write_candidates(lower);
        return 0;
    }
    if (argc!=2) return 2;
    bool single_branch = string(argv[1])=="branch";
    if (!single_branch && string(argv[1])!="replay") return 2;

    Eval evaluator{lower,{}};
    int n,i,j,d,levels,claimed;
    while (cin>>n>>i>>j>>d>>levels>>claimed) {
        assert(n>=19 && n<=54 && i>=2 && i<20 && j>=1 && j<=n);
        assert(levels>=1 && levels<=14 && claimed>=-1 && claimed<=1);
        assert(!single_branch || claimed>=0);
        int excluded_by = -1;
        for (bool less : {false,true}) {
            if (claimed>=0 && claimed!=int(less)) continue;
            Pat root;
            root = root.append({i-1,j-1,less});
            if (lookahead(evaluator,20,n,root,d,levels)) {
                excluded_by = int(less);
                break;
            }
        }
        cout << n << ' ' << i << ' ' << j << ' ' << d << ' ' << levels << ' ';
        if (single_branch) cout << claimed << ' ' << int(excluded_by==claimed);
        else cout << excluded_by;
        cout << endl;
        if (evaluator.cache.size()>2000000) evaluator.cache.clear();
    }
    return cin.eof() ? 0 : 2;
}
