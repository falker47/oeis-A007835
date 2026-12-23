seq(n)={my(T=vector(n+1)); T[2]=1;
  for(a=0, n-1, for(b=0, n-1-a, if(a+b>1, for(k=a+b+1, n, T[k]+=y^a*T[k-a-b+1]))));
  vector(n, k, if(k==1, 1, sum(i=0, poldegree(T[k]), if(i<k, 1, -1)*polcoef(T[k], i))))}
