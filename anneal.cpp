#include <bits/stdc++.h>
using namespace std;
int main(int argc,char**argv){
 int n=atoi(argv[1]), k=atoi(argv[2]); double secs=atof(argv[3]); unsigned seed=atoi(argv[4]);
 mt19937 rng(seed);
 vector<pair<int,int>> edges;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)edges.emplace_back(i,j);
 int E=edges.size();
 vector<int> x(E);
 auto eval=[&](const vector<int>&x,int&m,int&viol,vector<int>&books){
   vector<vector<int>> adj(n,vector<int>(n,0)); m=0;
   for(int e=0;e<E;e++) if(x[e]){adj[edges[e].first][edges[e].second]=adj[edges[e].second][edges[e].first]=1;m++;}
   viol=0; books.clear();
   for(int e=0;e<E;e++) if(x[e]){int u=edges[e].first,v=edges[e].second,b=0;for(int w=0;w<n;w++)b+=adj[u][w]&adj[v][w];books.push_back(b); if(b<1)viol+=3; if(b>k)viol+= (b-k)*3;}
   return m-10*viol;
 };
 int best=-1e9; vector<int> bestx;
 auto t0=chrono::steady_clock::now();
 int restart=0;
 while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<secs){
   restart++;
   for(int e=0;e<E;e++) x[e]= (rng()%100<55);
   int m,viol; vector<int>books; int cur=eval(x,m,viol,books);
   double T0=2.0;
   for(int it=0;it<200000;it++){
     double frac=it/200000.0; double T=T0*pow(0.001,frac);
     int e=rng()%E; x[e]^=1;
     int m2,v2; vector<int>b2; int sc=eval(x,m2,v2,b2);
     if(sc>=cur || uniform_real_distribution<double>(0,1)(rng)<exp((sc-cur)/max(T,1e-9))){cur=sc; if(v2==0 && m2>best){best=m2;bestx=x;}}
     else x[e]^=1;
   }
 }
 int m,viol;vector<int>books;eval(bestx,m,viol,books);
 cout<<"n="<<n<<" k="<<k<<" best="<<best<<" restarts="<<restart<<"\nEDGES";
 for(int e=0;e<E;e++) if(bestx[e]) cout<<" ("<<edges[e].first<<","<<edges[e].second<<")";
 sort(books.begin(),books.end()); cout<<"\nBOOKS"; for(int b:books)cout<<" "<<b; cout<<"\n";
}
