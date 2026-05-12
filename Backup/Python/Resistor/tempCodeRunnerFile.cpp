#include <bits/stdc++.h>
using namespace std;

int countDgit(int n){
int digitC=0;
while(n>0){
    digitC++;
    n/=10;
}
return digitC;
}

int main()
{
    int n;
    cin>>n;
int digit=countDgit(n);
    cout<<digit<<endl;
    return 0;
}