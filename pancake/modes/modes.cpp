// Search only. The checker uses positive witnesses and independent replay.
#include <algorithm>
#include <iostream>
#include <string>
using namespace std;
using Word=basic_string<signed char>;
Word flip(Word w,int k) {
    reverse(w.begin(),w.begin()+k);
    for (int i=0;i<k;i++) w[i]=-w[i];
    return w;
}
bool adjacent(int x,int y) { return abs(abs(x)-abs(y))==1; }
int n,b;

bool script(Word u,bool y,int left,bool first,string& out) {
    if (!left && !first) {
        for (int i=0;i<b;i++) if (abs(u[i])!=(y?i+1:b-i)) return false;
        return y ? u.front()==-1 : u.front()==b && u.back()==-1;
    }
    if (!y && !first && u.front()==b) return false;
    if (first) {
        Word v;
        if (!y) v=Word(1,-b)+u;
        else if (abs(u.front())==2) {
            auto k=u.find(50);
            if (k!=Word::npos && k+1<u.size() && u[k+1]==1)
                v=flip(u.substr(0,k),int(k))+u.substr(k+1);
        }
        if (!v.empty() && script(v,y,left,false,out)) {
            out="/"+out;
            return true;
        }
    }
    if (left) for (int k=(!first&&!y&&left==1?1:2);k<int(u.size());k++) {
        if (!adjacent(u[0],u[k]) || (k>1&&adjacent(u[k-1],u[k]))) continue;
        if ((!y && abs(u[k])==b) || (y && abs(u[k-1])==50)) continue;
        if (script(flip(u,k),y,left-1,first,out)) {
            out=char(64+k)+out;
            return true;
        }
    }
    return false;
}

string find_script(Word w,bool y) {
    string out;
    if (!y) return script(flip(w,n),false,n,true,out) ? out : "-";
    Word u=Word(1,50)+w;
    u+=b;
    for (int k=2;k<int(u.size());k++)
        if (script(flip(u,k),true,n-1,true,out)) return char(64+k)+out;
    return "-";
}

bool alt(Word u,bool y,int left,bool first,string& out) {
 if(!left&&!first){
    if(y){
       for(int i=0;i<n;i++)if(abs(u[i])!=i+2)return false;
       return u[n-1]==b;
    }
    if(u.front()!=-50||u[1]!=b||u.back()!=-1)return false;
    for(int i=1;i<=b;i++)if(abs(u[i])!=b+1-i)return false;
    return true;
 }
 if(first&&u.front()!=-b&&alt(Word(1,50)+u,y,left,false,out)){
    out="/"+out;return true;
 }
 for(int k=(!first&&!y&&left==1?1:2);k<int(u.size());k++){
    if(abs(u[k])==50||u[0]==-50||u[0]==1)continue;
    int t=u[0]==50?b+1:u[0],x=abs(u[k-1])==50?b+1:u[k-1];
    if(!adjacent(t,u[k])||(k>1&&adjacent(x,u[k])))continue;
    if(alt(flip(u,k),y,left-1,first,out)){
       out=char(64+k)+out;return true;
    }
 }
 return false;
}
bool altY(Word u,int left,string& out){
 if(u.front()==-1 && u.at(1)==-50 && alt(u.substr(2),true,left,false,out)){ out="/"+out;return true; }
 if(!left)return false;
 for(int k=2;k<int(u.size());k++){
  if(abs(u[k-1])==50 || abs(u[k])==50)continue;
  if(left<n && (!adjacent(u[0],u[k])||adjacent(u[k-1],u[k])))continue;
  if(altY(flip(u,k),left-1,out)){out=char(64+k)+out;return true;}
 }
 return false;
}
int main() {
    string w,x,y,h,g;
    while (cin>>w>>x>>y>>h>>g) {
        n=w.size();
        b=n+1;
        Word u;
        for (char c:w) u+=c-64;
        string l,r;
        if (x=="-") x=find_script(u,false);
        u+=b;
        if (!alt(flip(u,b),false,n+1,true,l)) l="-";
        if (!altY(Word(1,50)+u,n,r)) r="-";
        cout<<w<<" "<<x<<" "<<l<<" "<<r<<"\n";
    }
}
