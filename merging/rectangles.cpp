#include <bits/stdc++.h>
#include <boost/multiprecision/cpp_int.hpp>
using namespace std;
using boost::multiprecision::cpp_int;
const int NEG=-1000000;
int cl(cpp_int x){if(x<=1)return 0;return 1+boost::multiprecision::msb(x-1);}
// x,y are hidden first and last list tags, 0=free, 1=A, 2=B.
struct Mat{
 int a[3][3]{};
 int* operator[](int i){return a[i];}
 int get(int x,int y)const{return a[x][y];}
 void set(int v){for(auto &r:a)for(auto &e:r)e=v;}
 void raise(const Mat& b){for(int i=0;i<3;i++)for(int j=0;j<3;j++)a[i][j]=max(a[i][j],b.a[i][j]);}
 void combine(const Mat& l,const Mat& r){for(int i=0;i<3;i++)for(int j=0;j<3;j++)a[i][j]=min(a[i][j],1+max(l.a[i][j],r.a[i][j]));}
};
struct Box{
 int m,n;
 Mat d;
 vector<Mat> lesser;
 int known(int x,int y,int i,int j)const{return lesser[(i-1)*n+j-1].get(x,y);}
};
// A cut uses left counts u,v; right counts m-a,n-b.
// o labels a shared boundary item (or 0). il, ir are exactly the
// corner cells of the two regions of comparisons across the cut.
struct Cut{
 const Box *L,*R;
 int a,b,u,v,o;
 int il,ir;
};
struct DP{
 int M,N;
 vector<vector<Box>> D;
 DP(int m,int n):M(m),N(n),D(m+1,vector<Box>(n+1)){}
 void init(){
   vector<int> less(M*N),more(M*N);
   vector<Cut> cuts;
   for(int m=0;m<=M;m++){
    cpp_int choose=1;
    for(int n=0;n<=N;n++){
     Box &Z=D[m][n];Z.m=m;Z.n=n;Z.lesser.resize(m*n);
     if(!m||!n){
       for(int x=0;x<3;x++)for(int y=0;y<3;y++)Z.d[x][y]=(((x==1||y==1)&&!m)||((x==2||y==2)&&!n))?NEG:0;
       continue;
     }
     choose=choose*(m+n)/n;
     cuts.clear();
     for(int a=0;a<=m;a++)for(int b=0;b<=n;b++)for(int o=0;o<=2;o++){
       int u=a+(o==1),v=b+(o==2);
       if(u>m||v>n)continue;
       int il=(a&&v<n)?(a-1)*n+v:-1,ir=(b&&u<m)?u*n+b-1:-1;
       if(il<0&&ir<0)continue;
       cuts.push_back({&D[u][v],&D[m-a][n-b],a,b,u,v,o,il,ir});
     }
     // One public constraint a_i < b_j. An internal constraint moves
     // to a single child. A crossing constraint is enforced by the cut.
     for(int i=1;i<=m;i++)for(int j=1;j<=n;j++){
       Mat &cell=Z.lesser[(i-1)*n+j-1];
       if(i==m&&j==1){
        for(int x=0;x<3;x++)for(int y=0;y<3;y++)cell[x][y]=(x==2||y==1)?NEG:0;
        continue;
       }
       struct Leaf{const Mat *L,*R;int o,il,ir;};
       static vector<Leaf> pairs;pairs.clear();
       for(auto &cut:cuts){
        auto [L,R,a,b,u,v,o,il,ir]=cut;
        const Mat *ld=&L->d,*rd=&R->d;
        if(i<=u&&j<=v)ld=&L->lesser[(i-1)*v+j-1];
        else if(i>a&&j>b)rd=&R->lesser[(i-a-1)*(n-b)+j-b-1];
        else if(i>u&&j<=b)continue;
        else assert(i<=a&&j>v);
        pairs.push_back({ld,rd,o,il,ir});
       }
       for(int x=0;x<3;x++)for(int y=0;y<3;y++){
        // A product lower bound can be used without a query.
        int plain=NEG;
        fill_n(less.begin(),m*n,NEG);
        fill_n(more.begin(),m*n,NEG);
        for(auto [l,r,o,il,ir]:pairs){
          int c=l->get(x,o)+r->get(o,y);
          plain=max(plain,c);
          if(il>=0)less[il]=max(less[il],c);
          if(ir>=0)more[ir]=max(more[ir],c);
        }
        // Two quadrant maxima give the best admissible cut at each
        // possible next comparison. Minimize over unresolved queries.
        for(int a=m-1;a>=0;a--){
         int h=NEG;
         for(int b=0;b<n;b++){
           int k=a*n+b;
           h=max(h,less[k]);
           if(a<m-1)h=max(h,less[k+n]);
           less[k]=h;
         }
        }
        int res=m+n+1;
        for(int a=0;a<m;a++){
         int h=NEG;
         for(int b=n-1;b>=0;b--){
           int k=a*n+b;
           h=max(h,more[k]);
           if(a)h=max(h,more[k-n]);
           more[k]=h;
           if(a+1>i||b+1<j)res=min(res,1+max(h,less[k]));
         }
        }
        res=max(res,plain);
        cell[x][y]=(res<0)?NEG:res;
       }
     }
     for(int x=0;x<3;x++)for(int y=0;y<3;y++){
      int value=m+n;
      for(int k=0;k<m*n;k++)value=min(value,1+max(Z.lesser[k][x][y],Z.lesser[m*n-1-k][y][x]));
      for(const auto &c:cuts)
        value=max(value,c.L->d.get(x,c.o)+c.R->d.get(c.o,y));
      Z.d[x][y]=(value<0)?NEG:value;
     }
     int &base=Z.d[0][0];
     base=max({base,cl(choose),D[m-1][n].d[0][0],D[m][n-1].d[0][0]});
     if(n<m)base=max(base,D[n][m].d[0][0]);
     // Lower bounds only, use no external theorems here.
     if(base>m+n-1){cerr<<"invalid "<<m<<" "<<n<<" "<<base<<endl;abort();}
    }
   }
 }
};
using U=unsigned;
U ones(int n){return (1u<<n)-1;}
U high(U x){return 1u<<(31-__builtin_clz(x));}
U dupA(U l){return l|(l?high(l)<<1:1u);}
U dupB(U u,int s){return ones(s+1)^dupA(ones(s)^u);}
// A visible state is a lower and upper path bounding the positions of A.
// In a bit string a 1 means A, read from least to most significant.
struct Game{
 int h,k,top;
 unordered_map<uint64_t,int> idx;
 struct Node{U l,u;int a,b,offset,count;};
 vector<Node> nodes;
 vector<pair<int,int>> opts;
 int find(U l,U u){
   auto it=idx.find((uint64_t(l)<<32)|u);assert(it!=idx.end());return it->second;
 }
 int build(U l,U u){
   auto key=(uint64_t(l)<<32)|u;
   auto it=idx.find(key);if(it!=idx.end())return it->second;
   vector<pair<int,int>> e;
   U x=l,y=u;int row=0;
   while(x){
    int i=__builtin_ctz(x),j=__builtin_ctz(y);x&=x-1;y&=y-1;
    for(int r=i;r<j;r++){
     U lu=l&~ones(r+1),ul=u&ones(r+1);
     int d=row+1-__builtin_popcount(ul);
     U holes=ones(r+1)^ul;
     while(d--){U b=high(holes);holes^=b;ul|=b;}
     ul|=y;
     d=__builtin_popcount(l&ones(r+1))-row;
     holes=~(lu|ones(r+1));
     while(d--){U b=holes&-holes;holes^=b;lu|=b;}
     lu|=l^(x|(1u<<i));
     if((l^u)&1)e.emplace_back(build(l,ul),build(lu,u));else{build(l,ul);build(lu,u);}
    }
    row++;
   }
   int id=nodes.size();
   nodes.push_back({l,u,-1,-1,(int)opts.size(),(int)e.size()});
   idx.emplace(key,id);
   opts.insert(opts.end(),e.begin(),e.end());
   return id;
 }
 void init(int hh,int kk,Game* ha,Game* kb){
  h=hh;k=kk;top=build(ones(h),ones(h)<<k);
  for(auto &node:nodes)if(!node.count){
   U l=node.l>>1,u=node.u>>1;
   if(node.l&1){
    node.a=find(dupA(l),u|(1u<<(h+k-1)));
    node.b=h>1?ha->find(l,u):0;
   }else{
    node.a=find(l,dupB(u,h+k-1));
    node.b=k>1?kb->find(l,u):0;
   }
  }
 }
 void eval(vector<short>&out,const vector<short>&prevA,const vector<short>&prevB,int m,int n,int cap){
   out.resize(nodes.size());int p=0;
   for(auto &node:nodes){
    int x=cap;
    if(!node.count){
     if(node.l&1)x=m==1?0:prevA[m>h?node.a:node.b];
     else x=n==1?0:prevB[n>k?node.a:node.b];
    }else{
     for(int i=node.offset;i<node.offset+node.count;i++){
      auto [a,b]=opts[i];x=min(x,1+max(out[a],out[b]));
     }
    }
    out[p++]=x;
   }
 }
};

// A legal upper-bound algorithm. At each step only the next H A and
// next K B items are visible. Once their first item is known, emit it
// and refill that list. The rolling arrays hold costs for m-1 or n-1.
// U[7,12] and U[10,20] use the published base cases cited in proof.txt.
vector<vector<int>> get_upper(int M,int N,int H=4,int K=11,int proved1733=1000){
 vector<vector<Game>> g(H+1,vector<Game>(K+1));
 for(int h=1;h<=H;h++)for(int k=1;k<=K;k++){
  g[h][k].init(h,k,&g[h-1][k],&g[h][k-1]);
 }
 for(auto &row:g)for(auto &x:row){x.idx.clear();x.idx.rehash(0);}
 vector<vector<int>> upper(M+1,vector<int>(N+1));
 vector<vector<short>> row(N+1);vector<short> tmp;
 for(int m=1;m<=M;m++){
  for(int n=1;n<=N;n++){
   auto &x=g[min(m,H)][min(n,K)];
   int cap=m+n-1;
   #ifndef VERIFY_SEEDS
   if(m==7&&n==12)cap=17;
   if(m==10&&n==20)cap=27;
   #endif
   if(m==17&&n==33)cap=min(cap,proved1733);
   x.eval(tmp,row[n],row[n-1],m,n,cap);
   row[n].swap(tmp);
   upper[m][n]=row[n][x.top];
  }
 }
 return upper;
}
// Additional public comparisons here use zero-based indices.
struct Q{int i,j;bool lt;};
bool implies(Q x,Q y){
 return x.lt==y.lt&&(x.lt?(x.i>=y.i&&x.j<=y.j):(x.i<=y.i&&x.j>=y.j));
}
// A dimension digit followed by at most fifteen base-4096 comparison digits.
// A nonempty constrained rectangle has a nonzero dimension digit. With m<=20
// and n<64 this digit has 11 bits. Every ordered (direction,i,j) occupies 12.
// The three-word key holds all 191 bits without relying on hash uniqueness.
struct PatternKey{
 uint64_t top,hi,lo;
 bool operator==(const PatternKey& other) const {return top==other.top && hi==other.hi && lo==other.lo;}
};
struct PatternHash{
 size_t operator()(const PatternKey& key) const {
   return hash<uint64_t>{}(key.lo ^ (key.hi*0x9e3779b97f4a7c15ULL) ^ (key.top*0xbf58476d1ce4e5b9ULL));
 }
};
struct Pat{
 Q v[15]{};int c=0;
 bool known(int i,int j)const {
   for(int a=0;a<c;a++)if(implies(v[a],{i,j,v[a].lt}))return true;
   return false;
 }
 Pat append(Q q)const{
   Pat p;
   for(int a=0;a<c;a++)if(!implies(q,v[a]))p.v[p.c++]=v[a];
   assert(p.c<15);p.v[p.c++]=q;
   // The resulting game depends only on the remaining constraints.
   sort(p.v,p.v+p.c,[](const Q& a,const Q& b){
     return tie(a.lt,a.i,a.j)<tie(b.lt,b.i,b.j);
   });
   return p;
 }
 PatternKey key(int m,int n)const{
   assert(m>0 && m<=20 && n>0 && n<64 && c<=15);
   PatternKey x{0,0,uint64_t(m*64+n)};
   for(int a=0;a<c;a++){
     const Q q = v[a];
     assert(q.i>=0 && q.i<m && q.j>=0 && q.j<n);
     uint64_t digit = uint64_t(q.lt)*2048+q.i*64+q.j;
     x.top = (x.top<<12) | (x.hi>>52);
     x.hi = (x.hi<<12) | (x.lo>>52);
     x.lo = (x.lo<<12) | digit;
   }
   return x;
 }
};
struct Eval {
 DP &dp;
 unordered_map<PatternKey,Mat,PatternHash> cache;
 Mat lookup(int m,int n,const Pat &p){
    auto &z=dp.D[m][n];
    if(!p.c)return z.d;
    auto [i,j,lt]=p.v[0];
    if(p.c==1){
       if(lt)return z.lesser[i*n+j];
       Mat out;
       for(int u=0;u<=2;u++)for(int v=0;v<=2;v++)out[u][v]=z.lesser[m*n-1-i*n-j][v][u];
       return out;
    }
    assert(p.c<=15);
    auto key=p.key(m,n);
    auto it=cache.find(key);
    if(it!=cache.end())return it->second;
    Mat val=compute(m,n,p,nullptr);
    cache.emplace(key,val);
    return val;
 }
 struct Opt{int i,j,a,b;};
 Mat compute(int m,int n,const Pat &p,vector<Opt>* opts){
   vector<Mat> le(m*n),gt(m*n);
   Mat plain;plain.set(NEG);
   for(int a=0;a<m*n;a++){le[a].set(NEG);gt[a].set(NEG);}
   for(int a=0;a<=m;a++)for(int b=0;b<=n;b++)for(int o=0;o<=2;o++){
    int u=a+(o==1),v=b+(o==2);
    if(u>m||v>n)continue;
    int il=(a&&v<n)?(a-1)*n+v:-1,ir=(b&&u<m)?u*n+b-1:-1;
    if(il<0&&ir<0)continue;
    Pat l,r;bool ok=true;
    for(int k=0;k<p.c;k++){
     auto [i,j,lt]=p.v[k];
     if(i<u&&j<v)l.v[l.c++]=p.v[k];
     else if(i>=a&&j>=b)r.v[r.c++]={i-a,j-b,lt};
     else if(lt!=(i<a&&j>=v)){ok=false;break;}
    }
    if(!ok)continue;
    auto L=lookup(u,v,l),R=lookup(m-a,n-b,r);Mat c;
    for(int h=0;h<=2;h++)for(int k=0;k<=2;k++)c[h][k]=L[h][o]+R[o][k];
    plain.raise(c);
    if(il>=0)le[il].raise(c);
    if(ir>=0)gt[ir].raise(c);
   }
   for(int h=m-1;h>=0;h--){
    Mat v;v.set(NEG);
    for(int k=0;k<n;k++){
      int z=h*n+k;v.raise(le[z]);if(h<m-1)v.raise(le[z+n]);le[z]=v;
    }
   }
   int count=0;Mat res;res.set(m+n+1);
   for(int h=0;h<m;h++){
    Mat v;v.set(NEG);
    for(int k=n-1;k>=0;k--){
      int z=h*n+k;v.raise(gt[z]);if(h)v.raise(gt[z-n]);gt[z]=v;
      if(p.known(h,k))continue;
      res.combine(v,le[z]);count++;
      if(opts)opts->push_back({h,k,le[z][0][0],gt[z][0][0]});
    }
   }
   if(!count){
     int first=2,last=1;
     for(int a=0;a<p.c;a++){auto q=p.v[a];if(q.lt&&q.j==0)first=1;if(q.lt&&q.i==m-1)last=2;}
     for(int a=0;a<3;a++)for(int b=0;b<3;b++)res[a][b]=((a&&a!=first)||(b&&b!=last))?NEG:0;
     return res;
   }
   res.raise(plain);
   for(int h=0;h<=2;h++)for(int k=0;k<=2;k++)if(res[h][k]<0)res[h][k]=NEG;
   return res;
 }
};

// A depth-d tree for the large rectangle with root a_i vs b_j
// supplies upper bounds for smaller rectangles. Test whether those
// bounds would themselves yield depth <=d-1 on the small rectangle.
bool cap_check(int M,int N,int i,int j,int d,
               const vector<vector<int>>&U,const DP&dp){
 auto a=U;
 for(int x=1;x<M;x++)for(int y=0;y<=N;y++){
   int h=M-x,k=N-y;
   const auto &P=dp.D[x][y],&Q=dp.D[h][k];
   int left=P.d.get(0,0),right=Q.d.get(0,0);
   // Restrict to an arbitrary merge in P followed by an arbitrary
   // merge in Q. The root is internal to P, internal to Q, or fixed.
   if(i<=x&&j<=y){
     int p=(i-1)*y+j-1;
     int c=max(P.lesser[p].get(0,0),P.lesser[x*y-1-p].get(0,0));
     a[h][k]=min(a[h][k],d-1-c);
     a[x][y]=min(a[x][y],d-right);
   }else if(i>x&&j>y){
     int p=(i-1-x)*k+j-y-1;
     int c=max(Q.lesser[p].get(0,0),Q.lesser[h*k-1-p].get(0,0));
     a[x][y]=min(a[x][y],d-1-c);
     a[h][k]=min(a[h][k],d-left);
   }else{
     a[x][y]=min(a[x][y],d-1-right);
     a[h][k]=min(a[h][k],d-1-left);
   }
 }
 // Propagate through two concrete merge algorithms.
 for(int x=1;x<M;x++)for(int y=1;y<=N;y++){
   int &v=a[x][y];
   for(int z=1;z<=y;z*=2)
     v=min(v,1+max(a[x][y-z],a[x-1][y]+__builtin_ctz(z)));
   if(x>=2&&y>=2)
     v=min(v,max({a[x][y-2]+1,a[x-1][y-2]+3,a[x-2][y]+3,a[x-2][y-1]+4}));
 }
 for(int x=0;x<M;x++)for(int y=0;y<=N;y++)
   if(a[x][y]<dp.D[x][y].d.get(0,0))return true;
 return a[M-1][N]<d;
}

// Prove D(p)>=goal, optionally preserving extra public comparisons
// before applying the cut bound. Every unresolved root is checked.
bool lookahead(Eval&E,int m,int n,const Pat&p,int goal,int levels){
 if(E.lookup(m,n,p)[0][0]>=goal)return true;
 if(levels<=0)return false;
 vector<Eval::Opt> opts;
 E.compute(m,n,p,&opts);
 if(opts.empty())return false;
 for(auto [i,j,a,b]:opts){
   if(max(a,b)>=goal-1)continue;
   Pat l=p.append({i,j,true}),r=p.append({i,j,false});
   if(E.lookup(m,n,l)[0][0]>=goal-1||E.lookup(m,n,r)[0][0]>=goal-1)continue;
   if(levels>1&&(lookahead(E,m,n,r,goal-1,levels-1)
             ||lookahead(E,m,n,l,goal-1,levels-1)))continue;
   return false;
 }
 return true;
}
int main(){
 #ifdef VERIFY_SEEDS
 auto S=get_upper(10,20,6,10);
 cout<<"Independent moving window, M(7,12) <= "<<S[7][12]<<", M(10,20) <= "<<S[10][20]<<endl;
 return (S[7][12]>17||S[10][20]>27)?1:0;
 #endif
 const int M=19,J=116;
 DP dp(M,J); dp.init();
 auto U=get_upper(M-1,J);
 U[17][33]=min(U[17][33],get_upper(17,33,5,9)[17][33]);
 auto W=get_upper(18,47,5,11,U[17][33]);
 for(int m=1;m<=18;m++)for(int n=1;n<=47;n++)U[m][n]=min(U[m][n],W[m][n]);
 cout<<"U(17,33)="<<U[17][33]<<" U(16,34)="<<U[16][34]
     <<" U(17,36)="<<U[17][36]<<" U(17,38)="<<U[17][38]<<endl;
 int total=0,edges=0;
 vector<tuple<int,int,int,int,int>> extra;
 for(int N=2;N<=M;N++){
  // For any n with d <= M(N,n), G(i,j) <= M(N,n)-M(N-i,max(0,n-j)).
  // Only derive the claim on 1 <= i <= N, 0 <= j <= J.
  auto win=[&](int d){
   vector<vector<int>> G(N+1,vector<int>(J+1,d));
   for(int i=N-1;i>=1;i--)for(int j=J;j>=0;j--){
    int x=min(d,dp.D[i][j].d[0][0]);
    for(int k=1;k<=J-j;k*=2){
     x=max(x,min(G[i][j+k]-1,G[i+1][j]-1-__builtin_ctz(k)));
    }
    G[i][j]=x;
   }
   return G[1][0]>=1;
  };
  int j0=N-1;
  while(j0<=J&&!win(dp.D[N][j0].d[0][0]))j0++;
  if(j0>J){cerr<<"No cutoff for N="<<N<<endl;return 1;}
  int d=dp.D[N][j0].d[0][0];
  int m=N-1;
  cout<<"m="<<m<<" cutoff="<<j0<<" d="<<d<<" edge tests";
  for(int n=m;n<j0;n++){
   int u=U[m][n];auto &box=dp.D[N][n];int l=box.d[0][0];
   if(dp.D[m][n].d[0][0]>u)abort();
   ++total;
   if(l>u)continue;
   int best=N+n;
   for(int a=2;a<N;a++)for(int b=1;b<=n;b++){
     int k=(a-1)*n+b-1;
     int v=1+max(box.lesser[k][0][0],box.lesser[N*n-1-k][0][0]);
     best=min(best,v);
     if(v<=u&&2*k<N*n){
       if(v!=u){cerr<<"Unexpected interior root"<<endl;return 1;}
       extra.emplace_back(N,n,u,a,b);
     }
   }

   cout<<" ("<<n<<","<<u<<","<<best<<")";
   ++edges;
  }
  cout<<endl;
 }

 Eval E{dp,{}};int caps=0,deep=0;
 for(auto [N,n,u,i,j]:extra){
   cout<<"m="<<N-1<<" n="<<n<<" root=("<<i<<","<<j<<") ";
   if(cap_check(N,n,i,j,u,U,dp)){
     cout<<"conditional bound"<<endl;
     caps++;continue;
   }
   // Up to reversing both lists only a handful of central roots remain.
   if(n>48){cerr<<"Unhandled case"<<endl;return 1;}
   // Choose a promising child and search depth. The lower bound is
   // recomputed, so the choices only affect the work needed to verify it.
   bool lt=(N==19 && ((n==42&&j==15)||(n==44&&j==16)));
   Pat p;p=p.append({i-1,j-1,lt});
   int levels=(N==19&&n==42&&j==15)?3:((N==19&&n==44&&j==15)?2:1);
   if(!lookahead(E,N,n,p,u,levels)){
      cerr<<"Lookahead failed "<<N<<" "<<n<<" "<<i<<" "<<j<<endl;
      return 1;
   }
   cout<<"excluded via "<<(lt?"less":"greater")<<" child, levels="<<levels<<endl;
   deep++;
 }
 cout<<"finite pairs="<<total<<" edge tests="<<edges
     <<" conditional bounds="<<caps<<" deep checks="<<deep<<endl;
 return 0;
}
