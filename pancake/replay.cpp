// Independent certificate reader. Reconstruct the cost using a telescoping sum.
// No graph search, hashing or tables from the generator are used here.
#include <array>
#include <cstdlib>
#include <cstdio>
#include <algorithm>
#include <vector>
#include <string>
#include <numeric>
using namespace std;
using Word = vector<int>;
void require(bool ok) { if (!ok) { fputs("bad certificate\n",stderr); exit(1); } }
int read_byte(FILE *file) { int x=fgetc(file); require(x>=0); return x; }
int replay(const Word &block,int left,FILE *file) {
    const int b=block.size()+1;
    auto own=[b](int x) { return int(x!=0 && x!=-b && x!=1); };
    Word v{0};
    v.insert(v.end(),block.begin(),block.end());
    v.push_back(b);
    v.push_back(0);
    int total=0;
    int count=read_byte(file);
    for (int step=0; step<count; ++step) {
        Word z;
        for (int x:v) {
            z.push_back(x);
            if (!x) z.push_back(0);
        }
        int k=read_byte(file);
        require(2<=k && k<int(z.size()));
        reverse(z.begin(),z.begin()+k);
        for(int j=0;j<k;j++) z[j]=-z[j];
        total+=own(-z[k-1])+own(z[k]);
        auto end=z.begin(); for (int x:z) if (x || end==z.begin() || *(end-1)) *end++=x;
        v.assign(z.begin(),end);
    }
    require(v.size()==size_t(b+2) && !v.front() && !v.back());
    for(int i=1;i<=b;i++) require(abs(v[i])==i);
    require(v[1]==left && v[b]==-left*b);
    int cost=total-2*(b-1);
    require(cost>=0 && cost<=2);
    return cost;
}
struct Check {
    int n, total=0, exceptions=0;
    vector<FILE*> streams;
    Word block{1};
    void generate(int used) {
        if(int(block.size())==n) {
            if(block.back()==n) return;
            FILE *input=streams[total++%streams.size()];
            int a=replay(block,1,input);
            int b=replay(block,-1,input);
            if(n<=6) require(a+b==0);
            if(n>=7 && n<=10) require(a+b<=2);
            if(n>=11 && a+b>3) {
                ++exceptions;
                printf("diagonal check needed");
                for(int x:block) printf(" %d",x);
                puts("");
            }
            return;
        }
        for (int v=2;v<=n;v++) if (!(used&(1<<v)) && abs(v-block.back())>1) {
            block.push_back(v);
            generate(used|(1<<v));
            block.pop_back();
        }
    }
};
int main(int argc,char **argv) {
    require(argc==3);
    int last=atoi(argv[1]), parts=atoi(argv[2]);
    require(last>=5 && last<=12 && parts>0);
    vector<FILE*> streams;
    for(int i=0;i<parts;i++) {
        FILE *in=fopen(("shard"+to_string(i)+".bin").c_str(),"rb");
        require(in);
        streams.push_back(in);
    }
    const int counts[]={0,0,0,0,0,2,10,68,500,4174,38774,397584,4462848};
    for(int n=5;n<=last;n++) {
        Check c;
        c.n=n;
        c.streams=streams;
        c.generate(2);
        require(c.total==counts[n]);
        printf("size %d: %d blocks, %d exceptions\n",n,c.total,c.exceptions);
    }
    for(FILE *in:streams) {
        require(fgetc(in)==EOF && !ferror(in));
        fclose(in);
    }
}
