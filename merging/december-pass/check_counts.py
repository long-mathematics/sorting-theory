"""Enumerate small rank intervals and check both word counts and the alphabetic depth."""
from functools import cache
from itertools import combinations_with_replacement, product


def check(words, m, n, lower):
    old = len(words)
    extended = {tuple(sorted(word + (rank,))) for word in words for rank in range(n+1)}
    appended = sum(n - word[-1] + 1 for word in words)
    if len(extended)*(m+1) < old*(n+m+1):
        raise AssertionError("arbitrary insertion count")
    if appended*(m+1) < old*(m+1+n-lower[-1]):
        raise AssertionError("append count")

    @cache
    def depth(prefix):
        if len(prefix) == m:
            return 0
        suffixes = [w for w in words if w[:len(prefix)] == prefix]
        sizes = {}
        for w in suffixes:
            t = w[len(prefix)]
            sizes[t] = sizes.get(t,0)+1
        weights = [sizes[t] for t in sorted(sizes)]
        if weights != sorted(weights,reverse=True):
            raise AssertionError("rank weights out of order")
        return max(((len(suffixes)-1)//v).bit_length() + depth(prefix+(t,))
                   for t,v in sizes.items())
    if (1 << depth(())) >= old*(1 << m):
        raise AssertionError("alphabetic depth")


def main():
    states = 0
    for m in range(1,4):
        for n in range(m,8-m+1):
            vectors = list(combinations_with_replacement(range(n+1),m))
            for lower, upper in product(vectors,repeat=2):
                if any(l>u for l,u in zip(lower,upper)):
                    continue
                words = [w for w in vectors if all(l<=t<=u for l,t,u in zip(lower,w,upper))]
                check(words, m, n, lower)
                states += 1
    print("Word counts and alphabetic depth passed for", states, "intervals")


if __name__ == "__main__":
    main()
