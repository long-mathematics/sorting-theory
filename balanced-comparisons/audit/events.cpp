// Independent finite stress test of width-three.tex, Sections 2-4.
// From balanced-comparisons, with GCC or Clang and 128-bit integer support:
//   c++ -std=c++17 -O3 -Wall -Wextra audit/events.cpp -o /tmp/width-events
//   /tmp/width-events       # all sizes 2 through 7
//   /tmp/width-events 8     # include size 8
//
// Enumerate all naturally labelled posets (each predecessor has a smaller
// label), retaining width at most three. Isomorphic copies may recur. Use
// every eligible ideal and pivot, both orientations of the two maxima,
// and every matching, including missing labels. No majority hypothesis is
// imposed. Replace each hypothetical comparison cutoff with its actual
// event count and check the underlying counting inequalities. This tests
// the reductions on finite examples, not the infeasibility certificates.

#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
using Count = std::int64_t;
using Wide = __int128_t;
constexpr int limit = 8;
constexpr int masks = 1 << limit;
constexpr int bit(int x) { return 1 << x; }

struct Word {
    std::array<int, limit> label{}, rank{}; // zero-based
    std::array<int, limit + 1> prefix{};   // set of first i labels
};

struct Totals {
    Count generated = 0, retained = 0, greatest = 0;
    Count matched = 0, missing = 0, special = 0;
};

struct Audit {
    int n = 0, all = 0;
    std::array<int, limit> pred{}, succ{};
    std::array<std::vector<int>, masks> points;
    std::array<int, masks> minima{}, maxima{};
    std::array<Count, masks> ext{};
    std::vector<Word> words;
    Word current;
    Totals totals;

    Audit() {
        ext[0] = 1;
        for (int s = 0; s < masks; ++s)
            for (int x = 0; x < limit; ++x)
                if (s & bit(x)) points[s].push_back(x);
    }

    int size(int s) const { return static_cast<int>(points[s].size()); }

    [[noreturn]] void fail(const char* condition, int line) const {
        std::cerr << "Failure on line " << line << " (" << condition
                  << "), predecessor masks";
        for (int x = 0; x < n; ++x) std::cerr << ' ' << pred[x];
        std::cerr << '\n';
        throw std::runtime_error("event count mismatch");
    }
    // Deliberately keep the tests enabled even if compiled with -DNDEBUG.
#define CHECK(condition) do { if (!(condition)) fail(#condition, __LINE__); } while (false)

    bool ideal(int s) const {
        for (int x : points[s])
            if (pred[x] & ~s) return false;
        return true;
    }

    void generate(int next) {
        if (next == n) {
            inspect();
            return;
        }
        // An ideal is exactly a possible full predecessor set for a new top.
        for (int s = 0; s < bit(next); ++s) {
            if (!ideal(s)) continue;
            pred[next] = s;
            generate(next + 1);
        }
    }

    void enumerate_words(int used, int i) {
        current.prefix[i] = used;
        if (used == all) {
            words.push_back(current);
            return;
        }
        for (int x : points[minima[all ^ used]]) {
            current.label[i] = x;
            current.rank[x] = i;
            enumerate_words(used | bit(x), i + 1);
        }
    }

    void inspect() {
        ++totals.generated;
        succ.fill(0);
        for (int x : points[all])
            for (int y : points[pred[x]]) succ[y] |= bit(x);
        for (int s = 1; s <= all; ++s) {
            minima[s] = maxima[s] = 0;
            for (int x : points[s]) {
                if (!(pred[x] & s)) minima[s] |= bit(x);
                if (!(succ[x] & s)) maxima[s] |= bit(x);
            }
            // Every antichain occurs as the minima of its own induced order.
            if (size(minima[s]) > 3) return;
            ext[s] = 0;
            for (int x : points[minima[s]]) ext[s] += ext[s ^ bit(x)];
        }
        ++totals.retained;
        words.clear();
        enumerate_words(0, 0);
        CHECK(static_cast<Count>(words.size()) == ext[all]);
        for (int S = 1; S < all; ++S) {
            if (!ideal(S)) continue;
            for (int w : points[minima[all ^ S]]) {
                if (maxima[S] & pred[w]) continue;
                int uv = minima[all ^ S] ^ bit(w);
                CHECK(size(uv) <= 2);
                if (size(maxima[S]) == 1) {
                    greatest_case(S, w, uv, points[maxima[S]].front());
                } else if (!pred[w]) {
                    CHECK(size(maxima[S]) == 2);
                    for (int X : points[maxima[S]]) {
                        int Y = points[maxima[S] ^ bit(X)].front();
                        match(S, w, uv, X, Y);
                    }
                }
            }
        }
    }

    Count before(int x, int y) const {
        Count count = 0;
        for (const auto& a : words) count += a.rank[x] < a.rank[y];
        return count;
    }

    void greatest_case(int S, int w, int uv, int g) {
        ++totals.greatest;
        const int Q = all ^ S, h = size(S);
        const Count W = ext[Q], r = ext[S] * W, z = ext[S] * ext[Q ^ bit(w)];
        const Count s = before(g, w);
        Count insertions = 0;
        for (const auto& a : words) {
            if (a.prefix[h] != S || a.label[h] != w) continue;
            int last = 0;
            for (int i : points[pred[w]]) last = std::max(last, a.rank[i] + 1);
            insertions += h - last;
        }
        CHECK(insertions <= ext[all] - s);
        if (size(uv) < 2) {
            CHECK(s <= z + (uv ? before(points[uv].front(), w) : 0));
            return;
        }
        CHECK(uv & succ[g]);
        for (int u : points[uv & succ[g]]) {
            int v = points[uv ^ bit(u)].front();
            Count d = ext[Q ^ bit(u)], e = ext[Q ^ bit(v)];
            CHECK(before(u, w)*W*W >= d*(s*W + r*e));
            CHECK(before(v, w)*W*W >= (s-r)*W*W + r*e*(W+d));
        }
    }

    void match(int S, int w, int uv, int X, int Y) {
        int matches = 0;
        // -1 is a missing label. The sole minimum may match either side.
        for (int u = -1; u < n; ++u) {
            if (u >= 0 && !(succ[X] & bit(u))) continue;
            for (int v = -1; v < n; ++v) {
                if (v >= 0 && (!(succ[Y] & bit(v)) || u == v)) continue;
                if (((u < 0 ? 0 : bit(u)) | (v < 0 ? 0 : bit(v))) != uv) continue;
                ++matches;
                two_maxima(S, w, X, Y, u, v);
            }
        }
        CHECK(matches > 0);
    }

    void two_maxima(int S, int w, int X, int Y, int u, int v) {
        ++totals.matched;
        if (u < 0 || v < 0) ++totals.missing;
        const int Q = all ^ S, h = size(S);
        const int k = 1 + size(pred[X]), j = 1 + size(pred[Y]), m = h-k;
        // All event masses have denominator N. The first probabilities are
        // d/W and e/W, and alpha = t/A. Clear denominators in every test.
        const Count N = ext[all], W = ext[Q], A = ext[S], t = ext[S ^ bit(Y)];
        const Count d = u < 0 ? 0 : ext[Q ^ bit(u)];
        const Count e = v < 0 ? 0 : ext[Q ^ bit(v)];
        CHECK(k+j >= h && t*h >= A && (A-t)*h >= A);
        if (k+j == h) CHECK(t*h == A*j);
        if (h == 3 && k == 2 && j == 2) CHECK(2*t == A);

        Count r=0, z=0, B=0, U=0, V=0, C=0, G=0, L=0, M=0, PX=0, PY=0;
        Count pu=0, pv=0, pwX=0, pwY=0, pXY=0, afterX=0;
        for (const auto& a : words) {
            int i = 0;
            while (S & bit(a.label[i])) ++i; // w is outside S
            const int outsider = a.label[i];
            if (i == h) {
                ++r;
                z += outsider == w;
                afterX += h-1-a.rank[X];
            } else if (outsider == w) {
                ++B;
                C += a.rank[X] < i;
                G += a.rank[Y] < i;
                int end = i+1;
                while (end < n && (S & bit(a.label[end]))) ++end;
                if (end < h+1) { // proper stopped prefix containing w
                    PX += a.rank[X] < end;
                    PY += a.rank[Y] < end;
                }
            } else if (outsider == u) {
                ++U;
                L += a.rank[w] < a.rank[Y];
            } else {
                CHECK(outsider == v);
                ++V;
                M += a.rank[w] < a.rank[X];
            }
            pu += u >= 0 && a.rank[u] < a.rank[w];
            pv += v >= 0 && a.rank[v] < a.rank[w];
            pwX += a.rank[w] < a.rank[X];
            pwY += a.rank[w] < a.rank[Y];
            pXY += a.rank[X] < a.rank[Y];
        }
        CHECK(r == A*W && z == A*ext[Q ^ bit(w)] && r+B+U+V == N);
        CHECK(z*W == r*(W-d-e));                                           // (1)
        CHECK(pwX == B-C+M && pwY == B-G+L);                              // (2)
        CHECK(pu*W*W >= U*W*W + r*d*(W+e) + d*W*(V-M));                   // (3)
        CHECK(pv*W*W >= V*W*W + r*e*(W+d) + e*W*(U-L));
        CHECK(afterX*(A-t) <= t*r && 2*afterX <= m*r);                    // (4)
        CHECK((A-t)*U*W <= d*((U+C)*A + t*r));                            // (5)
        // Geometric sum via Horner evaluation. With n <= 8, m <= 6 and
        // A*W <= N <= 8!, both sides are bounded by 12*(8!)^7 < 2^127.
        Wide power = 1, poly = 0;
        for (int i = 0; i < m; ++i) {
            poly = poly*(t*W) + power;
            power *= (W-d)*A;
        }
        CHECK(U*power <= d*(t*r+C*A)*poly);
        CHECK(PX+PY <= B-h*z);                                             // (6)
        CHECK(pXY*A >= t*r+(U+C)*A && pXY*A >= t*(r+h*z)+(U+PX)*A);
        CHECK(2*h*C <= (m+1)*PX + h*m*z);                                 // (7)
        CHECK(2*h*C*(A-t) <= (m+1)*PX*(A-t) + 2*h*t*z);
        CHECK(2*(C+G) <= B);
        if (h == 3 && k == 2 && j == 1) {
            ++totals.special;
            CHECK(G >= z && 3*C >= z && 3*C <= B-2*z && M*N >= z*V);
        }
    }
#undef CHECK
};
} // namespace

int main(int argc, char** argv) {
    int max_n = 7;
    if (argc > 2 || (argc == 2 && (std::string(argv[1]).size() != 1 ||
                                  argv[1][0] < '2' || argv[1][0] > '8'))) {
        std::cerr << "Usage: width-events [2..8]\n";
        return 2;
    }
    if (argc == 2) max_n = argv[1][0] - '0';
    Audit audit;
    for (int n = 2; n <= max_n; ++n) {
        audit.n = n;
        audit.all = bit(n)-1;
        audit.generate(0);
    }
    const auto& t = audit.totals;
    std::cout << "PASS through " << max_n << " points, " << t.generated
              << " naturally labelled posets, " << t.retained << " of width <= 3, "
              << t.greatest << " greatest-element cases, " << t.matched
              << " oriented two-maxima matchings (" << t.missing
              << " with missing labels, " << t.special << " exceptional).\n";
}
