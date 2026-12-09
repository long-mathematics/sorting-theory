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
// Restrict the first k letters to contain at least r A letters.
U left(U u,int k,int r){
 int c=nbits(u&ones(k));if(c>=r)return u; U a=ones(k)^ (u&ones(k)); U b=u&~ones(k);
 while(c++<r){U p=1u<<(31-__builtin_clz(a));a^=p;u|=p;U q=b&-b;b^=q;u^=q;}return u;
}
// Restrict the first k letters to contain at most r A letters.
U right(U l,int k,int r){
 int c=nbits(l&ones(k));if(c<=r)return l;U a=l&ones(k); U b=~(l|ones(k));
 while(c-->r){U p=1u<<(31-__builtin_clz(a));a^=p;l^=p;U q=b&-b;b^=q;l|=q;}return l;
}


U rev(U a,int t){U z=0;while(t--){z=z*2+(a&1);a>>=1;}return z;}
// One extra comparison is charged on outputs with the selected endpoint.
// Reverse and swap letters to reduce to the case of a final B.
int W(U l,U u,int t,bool first,bool A){
 if(!t)return 0;
 if(first){U x=rev(u,t);u=rev(l,t);l=x;}
 if(A){U x=ones(t)^u;u=ones(t)^l;l=x;}
 if(l>>(t-1))return D(l,u);
 return D(l|(1u<<(t-1)),u|(1u<<t));
}
// Insert an A at a specified A-rank, maximizing over such ranks.
// For each rank the new lower and upper positions are inherited from
// the adjacent old A letters. The weighted version charges a boundary B.
int axmax(U l,U u,int t,bool first=false,bool wt=false){
 int d=0;U a=l,b=u,L=(l<<1)|1;
 for(;;){U U1=b?((u^b)|(b<<1)|(b&-b)):(u|(1u<<t));d=max(d,wt?W(L,U1,t+1,first,false):D(L,U1));
 if(!b)break;
 L=(l^a)|(a<<1)|(a&-a);
 a&=a-1;b&=b-1;}
 return d;
}
int main(int argc,char**argv){
 if(argc!=2||atoi(argv[1])<2||atoi(argv[1])>16)return 2;
 cout<<"total  connected_m_le_n  pinches  direct_products  weighted_products  gaps"<<endl;
for(int s=2;s<=atoi(argv[1]);s++){
int bad=0, cases=0,pinches=0, direct=0, weighted=0;
for(U l=1;l<(1u<<(s-1));l++)for(U u=(1u<<(s-1));u<(1u<<s);u++){
 if(nbits(l)!=nbits(u))continue;
 U a=l,b=u;bool ok=true;
 while(a){if((a&-a)>(b&-b)){ok=false;break;}a&=a-1;b&=b-1;}
 if(!ok)continue;
 for(int k=1;k<s;++k)if(nbits(l&ones(k))==nbits(u&ones(k)))ok=false;if(!ok)continue;

 int m=nbits(l),n=s-m;if(m>n)continue;
 ++cases;int d=D(l,u);
 for(int j=1;j<=n;j++)for(int r=1;r<m;r++){
 int k=j+r-1;if(nbits(u&ones(k))>=r||nbits(l&ones(k+1))<=r)continue;
 U a=right(l,k,r-1),b=left(u,k+1,r+1);
 int dl=D(a,u),du=D(l,b);if(max(dl,du)>d-2)continue;
 U lo=right(l,k+1,r),hi=left(u,k,r);
 ++pinches;

 U xl=lo&ones(k), xu=hi&ones(k),yl=lo>>(k+1),yu=hi>>(k+1);
 int xp=D(lo&ones(k+1),left(u,k+1,r)&ones(k+1));
 int yp=D(right(l,k,r)>>k,hi>>k);
 int ax=axmax(xl,xu,k),ay=axmax(yl,yu,s-k-1);
 if(max(ax+yp,ay+xp)>=d){++direct;continue;}
 if(ax+yp==d-1&&nbits(l&ones(k))>r&&axmax(xl,xu,k,false,true)>ax&&W(right(l,k,r)>>k,hi>>k,s-k,true,true)>yp){++weighted;continue;}
 if(ay+xp==d-1&&nbits(u&ones(k+1))<r&&axmax(yl,yu,s-k-1,true,true)>ay&&W(lo&ones(k+1),left(u,k+1,r)&ones(k+1),k+1,false,true)>xp){++weighted;continue;}
 if(bad++<5)cout<<"small "<<s<<" "<<l<<" "<<u<<" "<<j<<" "<<r<<" D="<<d<<" "<<dl<<" "<<du<<" prod "<<ax<<"+"<<yp<<" "<<ay<<"+"<<xp<<endl;

 }
 }cout<<s<<" "<<cases<<" "<<pinches<<" "<<direct<<" "<<weighted<<" "<<bad<<endl;
 if(bad)return 1;
}
return 0;
}
