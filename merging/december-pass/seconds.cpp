// Necessary second comparisons if M(20,44)=M(19,44)=58.
#define main archived_rectangles_main
#include "../rectangles.cpp"
#undef main

#ifdef NDEBUG
#error Enable the verifier assertions.
#endif

int main() {
    DP lower(20,44);
    lower.init();
    Eval evaluator{lower,{}};
    for (bool first_less : {false,true}) {
        Pat root;
        root = root.append({6,14,first_less});
        vector<Eval::Opt> choices;
        evaluator.compute(20,44,root,&choices);
        for (auto [i,j,less_bound,greater_bound] : choices) {
            // After the first and second comparisons at most 56 remain.
            if (max(less_bound,greater_bound)>=57) continue;
            bool excluded=false;
            for (bool second_less : {false,true}) {
                Pat child = root.append({i,j,second_less});
                if (lookahead(evaluator,20,44,child,57,2)) {
                    excluded=true;
                    break;
                }
            }
            if (!excluded) cout << int(first_less) << ' ' << i+1 << ' ' << j+1 << '\n';
        }
    }
}
