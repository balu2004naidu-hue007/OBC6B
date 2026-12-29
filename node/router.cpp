#include<bits/stdc++.h>
using namespace std;
const int N=961,M=N*N,S=4*M;
struct Pad{string n;double x,y,w,h;int thru;int pos(){return round(y)*N+round(x);}};
vector<Pad> pads;
struct Ob{int i;double r;string n;};
vector<Ob> obs;
bool block[S],via[M];int dista[S],pre[S],seen[S],iter;
int X(int a){return a%N;}int Y(int a){return a%M/N;}
void box(double x,double y,double w,double h,double gap,int lay){
 for(int j=max(0,int(y-h-gap));j<=min(N-1,int(y+h+gap));j++)
 for(int i=max(0,int(x-w-gap));i<=min(N-1,int(x+w+gap));i++){
 double a=max(0.,abs(i-x)-w),b=max(0.,abs(j-y)-h);
 if(a*a+b*b<gap*gap){if(lay==5)via[j*N+i]=1;else block[lay*M+j*N+i]=1;}
 }}
void setup(string n,double r){
 memset(block,0,sizeof block);memset(via,0,sizeof via);
 for(auto p:pads){
 if(p.n!=n)for(int z=0;z<=3*p.thru;z++)box(p.x,p.y,p.w,p.h,1.61+r,z);
 box(p.x,p.y,p.w,p.h,4.08,5);}
 for(auto o:obs){
 if(o.n!=n)box(X(o.i),Y(o.i),0,0,1.61+r+o.r,o.i/M);
 if(o.n!=n||o.r==2.5)box(X(o.i),Y(o.i),0,0,4.08+o.r,5);
 }}
int H(int a,int b){int x=abs(X(a)-X(b)),y=abs(Y(a)-Y(b));return 10*max(x,y)+4*min(x,y);}
bool route(string n,int a,int b,double r){
 ++iter;using T=tuple<int,int,int>;priority_queue<T,vector<T>,greater<T>>q;
 auto push=[&](int i,int prev,int d){
 if(block[i]||(seen[i]==iter&&dista[i]<=d))return;
 seen[i]=iter;pre[i]=prev;dista[i]=d;q.emplace(d+(b<0?0:2*H(i,b)),d,i);};
 push(b<0?a:b,-1,0); if(b>=0)swap(a,b);
 while(!q.empty()){
 auto [cost,d,i]=q.top();q.pop();if(dista[i]!=d)continue;
 if(b<0?!via[i%M]:i==b){
 vector<int> path;for(int k=i;k!=-1;k=pre[k])path.push_back(k);
 auto through=[&](int k){cout<<n<<" V "<<X(k)<<" "<<Y(k)<<" 0 0 0 0\n";for(int z:{0,M,2*M,3*M})obs.push_back({k%M+z,2.5,n});};
 if(b<0)through(i);
 for(auto v:path)obs.push_back({v,r,n});
 for(int j=0;j+1<(int)path.size();){
 int k=path[j],delta=path[j+1]-k;j++;while(j+1<(int)path.size()&&path[j+1]-path[j]==delta)j++;
 if(abs(delta)>=M)through(k);else cout<<n<<" T "<<X(k)<<" "<<Y(k)<<" "<<X(path[j])<<" "<<Y(path[j])<<" "<<k/M<<" "<<r*2<<"\n";}
 return 1;}
 for(int t:{1,-1,N,-N,N+1,N-1,-N+1,-N-1}){
 int v=i+t;if(X(i)<9||Y(i)<9||X(i)>951||Y(i)>951)continue;
 push(v,i,d+(abs(t)==1||abs(t)==N?10:14)+(pre[i]!=-1&&i-pre[i]!=t?18:0));}
 if(!via[i%M]&&b>=0)for(int z=0;z<4;z++)if(z!=i/M)push(i%M+z*M,i,d+380);
 }cerr<<"failed "<<n<<" "<<X(a)<<","<<Y(a)<<" -> "<<X(b)<<","<<Y(b)<<endl;return 0;
}
int main(){
 Pad p;map<string,vector<int>> nets;
 while(cin>>p.n>>p.x>>p.y>>p.w>>p.h>>p.thru){p.x-=.5;p.y-=.5;pads.push_back(p);if(p.n!="-"&&p.n.find("unconnected")==string::npos){
 int a=p.pos(),x=X(a),y=Y(a),d=0;
 if(p.h==4.375)d=(y<400?-N:N);
 if(p.w==4.375)d=(x<520?-1:1);
 if(d){
 int len=(((abs(d)==1?y:x)/5)%2==0?11:20); int t=a+len*d;
 cout<<p.n<<" T "<<x<<" "<<y<<" "<<X(t)<<" "<<Y(t)<<" 0 1.7\n";
 for(int i=0;i<=len;i++)obs.push_back({a+i*d,.85,p.n});
 cout<<p.n<<" V "<<X(t)<<" "<<Y(t)<<" 0 0 0 0\n";
 for(int j=0;j<4;j++)obs.push_back({t+j*M,2.5,p.n});
 a=t+(len==11?2:1)*M;
 }
 nets[p.n].push_back(a);}}
 for(auto p:pads)if(p.n=="/GND"&&p.w==28){int a=p.pos();int x=X(a),y=Y(a);int z=y;cout<<"/GND V "<<x<<" "<<z<<" 0 0 0 0\n";for(int l:{0,M,2*M,3*M})obs.push_back({l+z*N+x,3,"/GND"});for(int j=z;j<=y;j++)obs.push_back({j*N+x,.8,"/GND"});}
 for(string n:{"/GND","/AUX"}){for(auto t:pads)if(t.n==n&&t.h!=4.375&&t.w!=4.375&&!t.thru&&!(n=="/GND"&&t.w==28)){setup(n,.85);route(n,t.pos(),-1,.85);}nets.erase(n);}
 vector<pair<int,string>> order;
 for(auto [n,v]:nets){int l=0;for(int a:v)for(int b:v)l=max(l,H(a,b));order.emplace_back(n=="/FA"?1500:n.find("/EN")==0?9999:l,n);}
 if(getenv("SEED")){mt19937 rng(atoi(getenv("SEED")));for(auto &[l,n]:order)if(l==1||l>1700)l=1700+rng()%5000;}
 sort(order.begin(),order.end());
 for(auto [l,n]:order){auto v=nets[n];vector<int>done={v.back()};v.pop_back();
 double r=n=="/VIN"||n=="/INA"||n=="/INB"?2.25:(n.find("/RT")==0||n.find("/FB")==0?.80:.85);
 while(v.size()){int best=INT_MAX,a=0,b=0;for(int u:v)for(int w:done)if(H(u,w)<best){best=H(u,w);a=u;b=w;}
 setup(n,r);route(n,a,b,r);done.push_back(a);v.erase(find(v.begin(),v.end(),a));}}
}
