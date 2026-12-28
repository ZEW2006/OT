// Comparative check for n = 1..4. No input files. Compile as standard C#.
// Entries of the result matrix are counts [fixed images, adaptive images,
// fixed images or inverse images, adaptive images or inverse images].
using System;
using System.Collections.Generic;
public static class WXBiPorts {
 static int n, mask, rows;
 static List<int[]> perms;
 static void Fill(int[] p,int i,int used) {
    if(i==n){perms.Add((int[])p.Clone());return;}
    for(int v=0;v<n;v++)if((used & (1<<v))==0){p[i]=v; Fill(p,i+1,used|(1<<v));}
 }
 static int Apply(int f,int[]p){
    int z=0;for(int row=0;row<rows;row++){
       int t=0;for(int k=0;k<n;k++) t|=((row>>p[k])&1)<<k;
       z|=((f>>t)&1)<<row;
    }return z;
 }
 static int[] ys, answers;static int[][] test;
 // For a single answer to question q and a candidate second question r,
 // test whether all completions with the same transcript give equal outputs.
 static bool Good(int idx) {
    int[] arr=test[idx];for(int k=0;k<arr.Length;k+=2) if(ys[arr[k]]!=ys[arr[k+1]])return false;
    return true;
 }
 static int Solve(int m,int lo=0){
    bool adaptive=false;
    for(int q=lo;q<m;q++){
       bool one=true;
       for(int a=0;a<n;a++)if(!Good((q*2*n+q)*n+a)){one=false;break;}
       if(one)return 5;
    }
    if(n<4)return 10;
    for(int q=lo;q<m;q++){
       int common=(1<<m)-1;bool possible=true;
       for(int a=0;a<n;a++){
          int next=0;for(int r=lo;r<m;r++){
             if(q==r || (adaptive && (common&(1<<r))==0))continue;
             if(Good((q*2*n+r)*n+a))next|=1<<r;
          }
          if(next==0){possible=false;break;}
          common&=next;
       }
       if(possible){if(common!=0)return 10;adaptive=true;}
    }
    return adaptive?14:15;
 }
 public static void Run(int inputs){
    n=inputs;rows=1<<n;mask=(1<<rows)-1;perms=new List<int[]>();Fill(new int[n],0,0);
    int count=perms.Count;int[] canon=new int[mask+1];for(int f=0;f<=mask;f++)canon[f]=-1;
    var reps=new List<int>();var orbit=new List<int[]>();
    for(int f=0;f<=mask;f++)if(canon[f]==-1){
       reps.Add(f);var row=new int[count];
       for(int u=0;u<count;u++) {row[u]=Apply(f,perms[u]);canon[row[u]]=f;}orbit.Add(row);
    }
    ys=new int[count];answers=new int[2*n*count];
    for(int u=0;u<count;u++)for(int k=0;k<n;k++){
       int v=perms[u][k]; answers[k*count+u]=v;answers[(n+v)*count+u]=k;
    }
    test=new int[4*n*n*n][];
    for(int q=0;q<2*n;q++)for(int r=0;r<2*n;r++)for(int a=0;a<n;a++){
      var pairs=new List<int>();var prev=new Dictionary<int,int>();
      for(int u=0;u<count;u++)if(answers[q*count+u]==a){
        int b=answers[r*count+u];if(prev.ContainsKey(b)){pairs.Add(prev[b]);pairs.Add(u);}else prev[b]=u;
      }
      test[(q*2*n+r)*n+a]=pairs.ToArray();
    }
    int[] hist=new int[4096];string[] ex=new string[4096];
    for(int i=0;i<reps.Count;i++)for(int j=0;j<reps.Count;j++){
      int x=reps[i];int[] row=orbit[j];bool flat=true;
      for(int u=0;u<count;u++){
         ys[u]=canon[mask^(x&row[u])];if(ys[u]!=ys[0])flat=false;
      }
      int a=flat?0:Solve(n);int b=flat?0:Solve(2*n);
      if((a>>2)<(b>>2)||(a&3)<(b&3))throw new Exception("restriction");
      int c=flat?0:Solve(2*n,n);int ix=(a<<8)|(c<<4)|b;
      if(hist[ix]++==0)ex[ix]=x+","+reps[j];
    }
    Console.WriteLine("n="+n+" reps="+reps.Count+" pairs="+reps.Count*reps.Count);
    for(int i=0;i<4096;i++)if(hist[i]!=0) Console.WriteLine((i>>10)+" "+((i>>8)&3)+" "+((i>>6)&3)+" "+((i>>4)&3)+" "+((i>>2)&3)+" "+(i&3)+" "+hist[i]+" "+ex[i]);
 }
}