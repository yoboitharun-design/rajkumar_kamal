import time
def search(pattern,text):
    m=len(pattern)
    n=len(text)
    for i in range(n-m+1):
        j=0
        while j<m and text[i+j]==pattern[j]:
            j+=1
        if j==m:
            print(f"pattern found at index{i}")
def time_taken(pattern,text) :
    print("time taken to find pattern")
    start=time.time()
    search(pattern,text)
    end=time.time()
    return end-start
text="ABABDABACDABABCABAB"
pattern="ABABCABAB"
time=time_taken(pattern,text)
print(f"time taken:{time:.6f}seconds")