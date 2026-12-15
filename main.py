import sys,math
G=math.gcd
def P(n):
 if n<2:return 0
 for a in(2,325,9375,28178,450775,9780504,1795265022):
  if a%n==0:return 1
  d=n-1;s=0
  while d%2<1:d//=2;s+=1
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for r in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def R(n):
 if n%2<1:return 2
 if n%3<1:return 3
 c=1
 while 1:
  y=c+2;c+=1;r=q=1;d=1
  while d<2:
   x=y
   for i in range(r):y=(y*y+c)%n
   k=0
   while k<r and d<2:
    for i in range(min(128,r-k)):
     y=(y*y+c)%n;q=q*abs(x-y)%n
    d=G(q,n);k+=128
   r*=2
  if d<n:return d
def F(n,f):
 if n<2:return
 if P(n):f[n]=f.get(n,0)+1;return
 d=R(n);F(d,f);F(n//d,f)
def S(n):
 f={}
 for p in(2,3,5,7,11,13,17,19,23,29,31,37):
  while n%p<1:f[p]=f.get(p,0)+1;n//=p
 F(n,f);a=1
 for p,e in f.items():a*=(p**(e+1)-1)//(p-1)
 return a
d=list(map(int,sys.stdin.buffer.read().split()))
print('\n'.join(map(str,map(S,d[1:1+d[0]]))))
