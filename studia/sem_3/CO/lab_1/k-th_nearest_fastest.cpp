#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;
using ll = long long;

int main(){
    int T;
    scanf("%d",&T);
    while(T--){
        int N,K;
        scanf("%d%d",&N,&K);
        vector<pair<ll,int>> v(N);
        for(int i=0;i<N;++i){
            scanf("%lld",&v[i].first);v[i].second=i;
        }
        sort(v.begin(),v.end(),[](const pair<ll,int>&a,const pair<ll,int>&b){
            if(a.first!=b.first) return a.first<b.first;
            return a.second<b.second;
        });
        vector<ll> b(N);
        vector<int> pos(N);
        for(int i=0;i<N;++i){
            b[i]=v[i].first;pos[v[i].second]=i;
        }
        vector<ll> ans(N);
        for(int orig=0;orig<N;++orig){
            int i=pos[orig];
            int jmin = (K - i>0?K-i:0);
            int jmax = (K < N-1-i?K:N-1-i);
            auto L = [&](int j)->ll{int left = i - (K - j); return b[i]-b[left];};
            auto R = [&](int j)->ll{int right = i + j; return b[right]-b[i];};
            int low=jmin,high=jmax;
            while(low<high){
                int mid=(low+high)>>1;
                if(L(mid)<=R(mid)) high=mid;
                else low=mid+1;
            }
            ll best=LLONG_MAX;
            for(int j = (low-1<jmin?jmin:low-1); j<= (low+1>jmax?jmax:low+1); ++j)
                if(j>=jmin && j<=jmax) best = min(best, max(L(j),R(j)));
            ans[orig]=best;
        }
        for(int i=0;i<N;++i){
            if(i) printf(" ");
            printf("%lld",ans[i]);
        }
        printf("\n");
    }
    return 0;
}