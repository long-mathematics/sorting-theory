// Reuse the interval-depth minimax and boundary operations from the published verifier.
#define main previous_pivot_driver
#include "../insertion/pivots.cpp"
#undef main

// Bounds of a connected interval differ in their first and last letter.
// The two words then have A,B and B,A there, respectively.
vector<U> middle_words(int start, int stop, int a_count, U mask = 0) {
    if (a_count == 0) return {mask};
    vector<U> words;
    for (int p = start; p + a_count <= stop; ++p) {
        for (U word : middle_words(p + 1, stop, a_count - 1, mask | (1u << p)))
            words.push_back(word);
    }
    return words;
}

bool connected(U lower, U upper, int size) {
    for (int k = 1; k < size; ++k)
        if (nbits(lower & ones(k)) <= nbits(upper & ones(k))) return false;
    return true;
}

struct Counts {
    long long states = 0, products = 0, gaps = 0;
};

void check_state(U l, U u, int s, int m, Counts& counts) {
    ++counts.states;
    const int d = D(l, u);
    for (int j = 1; j <= s - m; ++j) for (int r = 1; r < m; ++r) {
        const int k = j + r - 1;
        if (nbits(u & ones(k)) >= r || nbits(l & ones(k + 1)) <= r) continue;
        U low = right(l, k, r - 1), high = left(u, k + 1, r + 1);
        if (max(D(low, u), D(l, high)) > d - 2) continue;
        U lo = right(l, k + 1, r), hi = left(u, k, r);
        U xl = lo & ones(k), xu = hi & ones(k);
        U yl = lo >> (k + 1), yu = hi >> (k + 1);
        U xhi = left(u, k + 1, r) & ones(k + 1);
        U ylo = right(l, k, r) >> k;
        int xp = D(lo & ones(k + 1), xhi), yp = D(ylo, hi >> k);
        int ax = axmax(xl, xu, k), ay = axmax(yl, yu, s - k - 1);
        if (max(ax + yp, ay + xp) >= d) { ++counts.products; continue; }
        ++counts.gaps;
        if (counts.gaps <= 3) cerr << "Remaining pivot " << l << ' ' << u << ' ' << j << ' ' << r << '\n';
    }
}

long long choose(int n, int k) {
    if (k < 0 || k > n) return 0;
    long long value = 1;
    for (int i = 1; i <= k; ++i) value = value * (n - i + 1) / i;
    return value;
}

int main() {
    cout << "total states products remaining\n";
    for (int s = 2; s <= 30; ++s) {
        Counts counts;
        for (int m = 1; m <= min(3,s/2); ++m) {
            int n = s - m;
            if (n >= (m + 1) * ((1 << m) - 1)) continue;  // analytic bound
            const auto prior = counts.states;
            auto masks = middle_words(1, s - 1, m - 1);
            for (U p : masks) for (U q : masks) {
                const U l = 1u | p, u = q | (1u << (s - 1));
                if (connected(l,u,s)) check_state(l,u,s,m,counts);
            }
            // Two nonintersecting internal paths, counted by reflection.
            auto middle = choose(s-2,m-1);
            if (counts.states - prior != middle * middle - choose(s-2,m-2) * choose(s-2,m))
                throw logic_error("connected path count differs");
        }
        cout << s << ' ' << counts.states << ' ' << counts.products << ' '
             << counts.gaps << endl;
        if (counts.gaps) return 1;
    }
}
