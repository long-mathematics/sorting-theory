#include <bits/stdc++.h>
using namespace std;
// paths represented as bitstrings, with i-th one at i + number of preceding B's (zero-based i).
using U=unsigned; using K=uint64_t;
unordered_map<K,int8_t> memo;
int nbits(U x){return __builtin_popcount(x);}
U ones(int n){return (1u<<n)-1;}
int D(U l,U u){
 if(l==u)return 0;
 // strip common prefix/suffix; split if two paths meet
 int p=__builtin_ctz(l^u);l>>=p;u>>=p;
 int t=32-__builtin_clz(l^u);l&=ones(t);u&=ones(t);
 K k=(K(l)<<32)|u;
 auto f=memo.find(k);if(f!=memo.end()) return f->second;
 int d=t-1;
 for(int i=1;i<t;++i)if(nbits(l&ones(i))==nbits(u&ones(i))){
  d=D(l&ones(i),u&ones(i))+D(l>>i,u>>i);memo[k]=d;return d;
 }
 U x=l,y=u; int i=0;
 while(x){
  int a=__builtin_ctz(x),b=__builtin_ctz(y);
  x&=x-1;y&=y-1;
  for(int j=a;j<b;j++){
   // force ith one to index <= j or >=j+1
   U v=u&ones(j+1); int miss=i+1-nbits(v);
   U empty=ones(j+1)^v;
   while(miss--){U e=1u<<(31-__builtin_clz(empty));empty^=e;v|=e;}
   v|=y;
   int c=D(l,v); if(c>=d-1)continue;
   U w=l&~ones(j+1);int excess=nbits(l&ones(j+1))-i;
   empty=~(w|ones(j+1));
   while(excess--){U e=empty&-empty;empty^=e;w|=e;}
   w|=l^(x|(1u<<a));
   d=min(d,1+max(c,D(w,u)));
  }
  ++i;
 }
 memo[k]=d;return d;
}
U dupA(U l){return l|(1u<<(32-__builtin_clz(l)));}
U dupB(U u,int s){return ones(s+1)^dupA(ones(s)^u);}
// l ends in B, u in A, so either list can end the merge.
// ea and eb are the costs after appending to the corresponding chain.
// db is depth on the restriction that B ends the old merge.
// strong_fails counts violations of an additional experimental inequality:
// if ea=d then db<=d-2. Only double=0 is needed for the main finite check.
int main(int argc,char**argv){
 if(argc!=2 || atoi(argv[1])<2 || atoi(argv[1])>15){
  cerr<<"usage: check MAX_TOTAL (2 to 15)"<<endl;return 2;
 }
 for(int s=2;s<=atoi(argv[1]);s++){
  long long cases=0,flat=0,fail=0,flat2=0;
  for(U l=1;l<(1u<<(s-1));l++) for(U u=(1u<<(s-1));u<=ones(s);u++){
   if(nbits(l)!=nbits(u))continue;
   U a=l,b=u;bool ok=true;
   while(a){if((a&-a)>(b&-b)){ok=false;break;}a&=a-1;b&=b-1;}
   if(!ok)continue;
   cases++;
   int d=D(l,u);
   int z=31-__builtin_clz(ones(s)^u); int db=D(l,(u&ones(z))|(ones(s-1)^ones(z)));
   int da=D(l^(1u<<(31-__builtin_clz(l))),u^(1u<<(s-1)));
   int ea=D(dupA(l),dupA(u)),eb=D(l,dupB(u,s));
   if(ea==d) {
    flat++;
    if(db>=d-1){
     if(!fail++)cout<<"strong failure s="<<s<<" l="<<l<<" u="<<u<<" d="<<d<<" da="<<da<<" db="<<db<<" ea="<<ea<<" eb="<<eb<<endl;
    }
    if(eb==d){flat2++;cout<<"main failure "<<s<<" "<<l<<" "<<u<<" "<<d<<endl;return 1;}
   }
  }
  cout<<"s="<<s<<" states="<<cases<<" freeA="<<flat<<" strong_fails="<<fail<<" double="<<flat2<<" memo="<<memo.size()<<endl;
 }
}
