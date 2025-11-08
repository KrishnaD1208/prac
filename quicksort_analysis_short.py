
import random,time

def partition(a,l,h,p):
    if p=='first': x=l
    elif p=='median3': 
        m=(l+h)//2
        x=sorted([(a[l],l),(a[m],m),(a[h],h)])[1][1]
    else: x=random.randint(l,h)
    a[l],a[x]=a[x],a[l];i=l+1
    for j in range(l+1,h+1):
        if a[j]<a[l]:
            a[i],a[j]=a[j],a[i];i+=1
    a[l],a[i-1]=a[i-1],a[l]
    return i-1

def quicksort(a,l,h,p):
    if l<h:
        pi=partition(a,l,h,p)
        quicksort(a,l,pi-1,p)
        quicksort(a,pi+1,h,p)

def analyze(n):
    arr=[random.randint(0,10000) for _ in range(n)]
    for p in ['first','median3','random']:
        b=arr[:];t=time.time();quicksort(b,0,n-1,p)
        print(p,'time',time.time()-t)

for n in [100,1000,5000]:
    print('\nSize:',n);analyze(n)
