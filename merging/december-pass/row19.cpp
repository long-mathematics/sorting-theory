// Reuse the certified lower-bound recurrences (prefix cuts with hidden endpoint tags).
#define main previous_rectangle_driver
#include "../rectangles.cpp"
#undef main

int main(int argc, char **argv) {
    if (argc != 2) return 2;
    int nmax = atoi(argv[1]);
    if (nmax < 20 || nmax > 130) return 2;
    auto upper = get_upper(19, nmax, 4, 10);
    DP lower(20, nmax);
    lower.init();
    for (int i = 1; i <= 20; ++i)
        for (int j = 1; j <= nmax; ++j)
            cout << i << ' ' << j << ' ' << lower.D[i][j].d.get(0,0) << '\n';

    for (int n = 19; n <= nmax; ++n) {
        const auto& box = lower.D[20][n];
        int u = upper[19][n], unresolved = 0, caps = 0;
        for (int i = 2; i < 20; ++i) for (int j = 1; j <= n; ++j) {
            int a = (i-1)*n+j-1, b = 20*n-1-a;
            if (a > b || box.d.get(0,0) > u) continue;
            int root_bound = 1 + max(box.lesser[a].get(0,0),box.lesser[b].get(0,0));
            if (root_bound > u) continue;
            bool excluded = true;
            int minimum = max(box.d.get(0,0), root_bound);
            for (int d = minimum; d <= u; ++d) {
                if (!cap_check(20,n,i,j,d,upper,lower)) { excluded = false; break; }
            }
            if (excluded) ++caps;
            else ++unresolved;
        }
        cout << "roots " << n << ' ' << u << ' ' << caps << ' ' << unresolved << '\n';
    }
    return 0;
}
