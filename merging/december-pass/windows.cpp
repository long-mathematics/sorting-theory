// A single 4-by-12 window entry settles all remaining roots at n=54.
#define main previous_rectangle_driver
#include "../rectangles.cpp"
#undef main

int main() {
    constexpr int m = 20, n = 54;
    const int seed = get_upper(17, 33, 5, 9)[17][33];
    auto upper = get_upper(m - 1, n, 4, 11, seed);
    const auto other = get_upper(m - 1, n, 5, 10, seed);
    for (int x = 1; x < m; ++x)
        for (int y = 1; y <= n; ++y)
            upper[x][y] = min(upper[x][y], other[x][y]);

    const int old_value = upper[17][52];
    upper[17][52] = min(old_value, get_upper(17, 52, 4, 12, seed)[17][52]);
    cout << "M(17,52) upper " << old_value << " to " << upper[17][52] << '\n';
    DP lower(m, n);
    lower.init();
    const auto& box = lower.D[m][n];
    int survivors = 0;
    for (int i = 2; i < m; ++i) for (int j = 1; j <= n; ++j) {
        const int a = (i-1)*n+j-1, reverse = m*n-1-a;
        if (a > reverse) continue;
        const int root = 1 + max(box.lesser[a].get(0,0), box.lesser[reverse].get(0,0));
        for (int d = max(box.d.get(0,0), root); d <= upper[m-1][n]; ++d) {
            if (!cap_check(m,n,i,j,d,upper,lower)) ++survivors;
        }
    }
    cout << "n=54 surviving comparison-depth pairs " << survivors << '\n';
    return survivors != 0;
}
