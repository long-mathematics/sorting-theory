#define main verify_main
#include "rectangles.cpp"
#undef main
struct Direct {
 int m,n;
 map<vector<int>,Mat> db;
 vector<int> restrict_state(vector<int> p,int i,int j,bool lt){
  if(lt)for(int a=0;a<=i;a++)p[a+m]=min(p[a+m],j);
  else for(int a=i;a<m;a++)p[a]=max(p[a],j+1);
  return p;
 }
 Mat exact(vector<int> s){
   auto it=db.find(s);if(it!=db.end())return it->second;
   Mat v;v.set(m+n+1);int c=0;
   for(int i=0;i<m;i++)for(int j=s[i];j<s[i+m];j++){
    auto a=exact(restrict_state(s,i,j,true)), b=exact(restrict_state(s,i,j,false));c++;
    for(int x=0;x<3;x++)for(int y=0;y<3;y++)v[x][y]=min(v[x][y],1+max(a[x][y],b[x][y]));
   }
   if(!c){
    int f=s[0]==0?1:2,l=s[m-1]==n?1:2;
    for(int x=0;x<3;x++)for(int y=0;y<3;y++)v[x][y]=((x&&x!=f)||(y&&y!=l))?-10000:0;
   }
   return db[s]=v;
 }
 void check(const Mat&lin,const Mat&ex){
  for(int x=0;x<3;x++)for(int y=0;y<3;y++)if(lin.get(x,y)>ex.get(x,y)){
   cerr<<"ERROR "<<m<<","<<n<<" "<<x<<","<<y<<" "<<lin.get(x,y)<<" "<<ex.get(x,y)<<endl;abort();
  }
 }
};
int main(){
 DP dp(5,7);dp.init();Eval e{dp,{}};auto u=get_upper(5,7);long long ndb=0,ncase=0;
 for(int m=1;m<=5;m++)for(int n=1;n<=7;n++){
   Direct a{m,n,{}};vector<int> s(m);s.resize(2*m,n);auto exact=a.exact(s);
   a.check(dp.D[m][n].d,exact);assert(u[m][n]>=exact[0][0]);
   for(int i=0;i<m;i++)for(int j=0;j<n;j++)for(int lt=0;lt<2;lt++){
    Pat p;p=p.append({i,j,bool(lt)});
    auto t=a.restrict_state(s,i,j,lt);a.check(e.lookup(m,n,p),a.exact(t));ncase++;
    for(int x=0;x<m;x++)for(int y=t[x];y<t[m+x];y++)for(int side=0;side<2;side++){
     Pat q=p.append({x,y,bool(side)});auto w=a.restrict_state(t,x,y,side);a.check(e.lookup(m,n,q),a.exact(w));ncase++;
     if(m<=4&&n<=5)for(int b=0;b<m;b++)for(int h=w[b];h<w[m+b];h++)for(int r=0;r<2;r++){
      auto z=q.append({b,h,bool(r)});
      auto t3=a.restrict_state(w,b,h,r);
      a.check(e.lookup(m,n,z),a.exact(t3));ncase++;
      for(int a4=0;a4<m;a4++)for(int b4=t3[a4];b4<t3[a4+m];b4++)for(int c4=0;c4<2;c4++){
       auto z4=z.append({a4,b4,bool(c4)});
       a.check(e.lookup(m,n,z4),a.exact(a.restrict_state(t3,a4,b4,c4)));ncase++;
      }
     }
    }
   }
   ndb+=a.db.size();
 }
 cout<<"Direct Bellman states "<<ndb<<", comparisons of lower and exact tag matrices "<<ncase<<endl;
}
