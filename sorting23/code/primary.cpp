#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <vector>
#include <cassert>
#include <string>
#include <array>
using namespace std;
using U=uint32_t;
using L=uint64_t; using Wide=__uint128_t;
constexpr int N=23;
constexpr U bit(int i){return U(1)<<i;}
inline int pop(U m){return __builtin_popcount(m);}
#define EACH(i,m) for(U _##i=(m),i;_##i && ((i=__builtin_ctz(_##i)),true);_##i&=_##i-1)
struct Pos{
 U d[N]={},u[N]={};
 void add(int x,int y){
  U lo=d[x]|bit(x),hi=u[y]|bit(y);
  assert(!(lo&hi));
  EACH(i,lo)u[i]|=hi;
  EACH(i,hi)d[i]|=lo;
 }
};
struct Key{U row[N];};
static L mix(L x){x^=x>>27;x*=0x3C79AC492BA7B653ULL;x^=x>>33;x*=0x1C69B3F74AC4AE35ULL;return x^(x>>27);}
struct Record{Key key; int r;};
struct Cache{
 Record *a; size_t mask;
 void init(int n){mask=(1LL<<n)-1;a=(Record*)calloc(mask+1,sizeof(*a));assert(a);}
 Record* locate(const Pos &p,Key& key){
  unsigned id[N],color[N]; int cnt=0;
  for(int i=0;i<N;i++)color[i]=(pop(p.d[i])<<6)+pop(p.u[i]);
  for(int i=0;i<N;i++){
    unsigned k=(color[i]<<20)+i;
    EACH(j,p.d[i])k+=((color[j]*1777)&32767)<<5;
    int l=cnt++;
    while(l&&id[l-1]>k) id[l]=id[l-1],l--;
    id[l]=k;
  }
  U tr[N];for(int i=0;i<N;i++)tr[id[i]&31]=bit(i);
  L h=0;
  for(int i=0;i<N;i++){
   int x=id[i]&31;
   U v=0; EACH(j,p.d[x])v|=tr[j];key.row[i]=v;
   h=h*0x9e3779b185ebca87ULL+v;
  }
  return a+(mix(h)&mask);
 }
} cache;
struct Ideal{U m,top;L down,up;};
static int idx[1<<N];
static Ideal ids[1<<N];
struct Pair{Wide w;int x,y;};
L visited[80],hit[80],calls,edges,ideals,branch[80],wins[80],limit=1000000000;
double start;
void stats(){
 fprintf(stderr,"calls %lu edges %lu ideals %lu time %.3f\n",calls,edges,ideals,clock()/double(CLOCKS_PER_SEC)-start);
 for(int r=79;r>=1;r--)if(visited[r])fprintf(stderr,"%2d %11lu %11lu %11lu %11lu\n",r,visited[r],hit[r],branch[r],wins[r]);
}
int gen(const Pos &p,U rem){
 int n=1; ids[0]={0,0,1,0};

 while(rem){
  int x=-1;
  EACH(i,rem)if(!(p.d[i]&rem)&&(x<0||pop(p.u[i])>pop(p.u[x])))x=i;
  rem^=bit(x);
  int end=n;
  for(int j=0;j<end;j++){
   auto [m,t,d,u]=ids[j];
   if((m&p.d[x])!=p.d[x]) continue;
   m|=bit(x); t&=~p.d[x];
   EACH(i,t)d+=ids[idx[m^bit(i)]].down;
   idx[m]=n;ids[n++]={m,t|bit(x),d,0};
  }
 }
 ideals+=n;return n;
}
int moves(const Pos &p,int n,Wide cap,Pair *out,U keep,Wide factor){
 L a[N][N]={};
 L total=ids[n-1].down;
 ids[n-1].up=1;
 for(int j=n-1;j;j--){
  auto [m,t,d,u]=ids[j];
  EACH(i,t){
   U b=m^bit(i); Ideal &q=ids[idx[b]];
   q.up+=u; L w=q.down*u;
   EACH(k,b&~p.d[i])a[i][k]+=w;
  }
 }
 int count=0;
 EACH(i,keep){
  EACH(j,keep&(bit(i)-1)&~(p.d[i]|p.u[i])){
   L w=a[i][j];assert(a[j][i]+w==total);
   if(w*factor>cap||(total-w)*factor>cap)continue;
   if(w*2>=total)out[count++]={w*factor,(int)j,(int)i};
   else out[count++]={(total-w)*factor,(int)i,(int)j};
  }
 }
 sort(out,out+count,[](auto a,auto b){return a.w<b.w;});
 return count;
}
// Two copies of each isolated component type suffice for all comparisons.
int reduce(const Pos &p,U& keep,Wide& factor){
 int singles=0,pairs=0,items=N;
 keep=bit(N)-1; factor=1;
 for(int i=0;i<N;i++){
   if(!(p.d[i]|p.u[i])&&++singles>2){ keep^=bit(i);factor*=items--; }
   if(!p.d[i]&&pop(p.u[i])==1&&p.d[__builtin_ctz(p.u[i])]==bit(i)&&++pairs>2){
     keep^=bit(i)|p.u[i]; factor*=items*(items-1)/2;items-=2;
   }
 }
 return gen(p,keep);
}
bool solve(const Pos &p,int r,Wide e=0){
 if(e==1)return true;
 if(e>(Wide(1)<<r))return false;
 if(++calls%1000000==0){fprintf(stderr,"%.1fs %lu calls %lu ideals\n",clock()/double(CLOCKS_PER_SEC)-start,calls,ideals);if(calls>=limit){stats();exit(3);}}
 visited[r]++;
 Key key; Record* rec=cache.locate(p,key);
 if(rec->r && !memcmp(&key,&rec->key,sizeof(key))){
  if(rec->r>=r){hit[r]++;return false;}
  if(rec->r<0&&-rec->r<=r){hit[r]++;return true;}
 }
 U keep; Wide factor; int n=reduce(p,keep,factor);
 Wide total=ids[n-1].down*factor;assert(!e||total==e);
 if(total==1)return true;
 if(total>(Wide(1)<<r))return false;
 Pair moveset[N*N/2]; int m=moves(p,n,Wide(1)<<(r-1),moveset,keep,factor);
 branch[r]+=m;
 if(false)for(int i=0;i<m;i++){auto [w,x,y]=moveset[i];fprintf(stderr,"move %d %d %d %lu %.9f\n",i,x,y,(L)w,ldexp(double(w),1-r));}
 for(int i=0;i<m;i++){
  auto [w,x,y]=moveset[i];
  Pos a=p; a.add(x,y); edges++;
  if(!solve(a,r-1,w))continue;
  Pos b=p; b.add(y,x);edges++;
  if(solve(b,r-1,total-w)){wins[r]++; *rec={key,-r}; return true;}
 }
 *rec={key,r};return false;
}
int main(int argc,char**argv){
 int k=atoi(argv[1]),t=atoi(argv[2]),r=atoi(argv[3]);
 cache.init(argc>4?atoi(argv[4]):22);
 if(argc>5)limit=atol(argv[5]);
 Pos p;
 if(t==0){for(int i=1;i<k;i++)p.add(i-1,i);}
 else for(int i=0;i<k;i++){
  p.add(k+i,i);
  if(i)p.add(i-1,i);
  if(i&&i<t)p.add(i-1,k+i);
 }
 if(argc>6)for(int i=6;i+1<argc;i+=2)p.add(atoi(argv[i]),atoi(argv[i+1]));
 start=clock()/double(CLOCKS_PER_SEC);
 U keep; Wide factor;int n=reduce(p,keep,factor); Wide e=ids[n-1].down*factor;
 fprintf(stderr,"init k=%d t=%d r=%d ideals=%d e=%.0Lf density=%.9f\n",k,t,r,n,(long double)e,ldexp(double(e),-r));
 bool s=solve(p,r,e);stats();printf("%s\n",s?"YES":"NO");
}
