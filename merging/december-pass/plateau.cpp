// Refine the remaining row-19 roots using the plateau necessary at a first failure.
#define main previous_rectangle_driver
#include "../rectangles.cpp"
#undef main

int query_bound(const Box& box, int i, int j) {
    int index = (i-1)*box.n+j-1;
    return 1 + max(box.lesser[index].get(0,0),
                   box.lesser[box.m*box.n-1-index].get(0,0));
}

bool plateau_compatible(int n, int i, int j, int d,
                        const DP& lower, const vector<vector<int>>& upper) {
    if (d < lower.D[20][n-1].d.get(0,0) || d > upper[20][n-1]) return false;
    for (int k : {1, 2}) {
        const auto& old = lower.D[19][n-k];
        if (old.d.get(0,0) > d-k || upper[19][n-k] < d-k) return false;
        // Separate a (1,k) block at the beginning, then at the end.
        if (j <= k || j > n-k) return false;
        if (query_bound(old,i-1,j-k) > d-k || query_bound(old,i,j) > d-k) return false;
    }
    return true;
}

int main() {
    constexpr int N=20, J=54;
    // The improved (17,33) seed is reproduced using the 5 by 9 window.
    int seed = get_upper(17,33,5,9)[17][33];
    auto upper = get_upper(N,J,4,11,seed);
    auto other = get_upper(N,J,5,10,seed);
    for (int i=1;i<=N;++i) for(int j=1;j<=J;++j)
        upper[i][j]=min(upper[i][j],other[i][j]);
    DP lower(N,J);
    lower.init();
    for (int n : {39,40,42,44,46,48,50,54}) {
        const auto& box = lower.D[N][n];
        int raw = 0, plateau = 0;
        for (int i=2;i<N;++i) for (int j=1;j<=n;++j) {
            int index = (i-1)*n+j-1;
            if (2*index >= N*n) continue; // reversal
            int lo = max(box.d.get(0,0),query_bound(box,i,j));
            bool survives_raw=false, survives_plateau=false;
            for (int d=lo;d<=upper[N-1][n];++d) {
                if (cap_check(N,n,i,j,d,upper,lower)) continue;
                survives_raw=true;
                if (plateau_compatible(n,i,j,d,lower,upper)) survives_plateau=true;
            }
            raw += survives_raw;
            plateau += survives_plateau;
        }
        cout << n << ' ' << upper[19][n] << ' ' << raw << ' ' << plateau << endl;
    }
}
