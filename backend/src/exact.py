def kmp_search(text: str, pat: str):
    # returns start positions
    lps=[0]*len(pat); j=0
    for i in range(1,len(pat)):
        while j>0 and pat[i]!=pat[j]: j=lps[j-1]
        if pat[i]==pat[j]: j+=1; lps[i]=j
    res=[]; j=0
    for i,ch in enumerate(text):
        while j>0 and ch!=pat[j]: j=lps[j-1]
        if ch==pat[j]:
            j+=1
            if j==len(pat): res.append(i-j+1); j=lps[j-1]
    return res

def rabin_karp_windows(text: str, ref: str, w=50, base=256, mod=10**9+7):
    # return list of (start_in_text, start_in_ref)
    if len(text)<w or len(ref)<w: return []
    h=0; powp=pow(base,w-1,mod)
    ref_hashes={}
    hr=0
    for i,ch in enumerate(ref[:w]): hr=(hr*base+ord(ch))%mod
    ref_hashes.setdefault(hr,[]).append(0)
    for i in range(w,len(ref)):
        hr=((hr-ord(ref[i-w])*powp)%mod+mod)%mod
        hr=(hr*base+ord(ref[i]))%mod
        ref_hashes.setdefault(hr,[]).append(i-w+1)
    for i,ch in enumerate(text[:w]): h=(h*base+ord(ch))%mod
    out=[]
    def check_equal(i,j):
        return text[i:i+w]==ref[j:j+w]
    if h in ref_hashes:
        for j in ref_hashes[h]:
            if check_equal(0,j): out.append((0,j))
    for i in range(w,len(text)):
        h=((h-ord(text[i-w])*powp)%mod+mod)%mod
        h=(h*base+ord(text[i]))%mod
        if h in ref_hashes:
            for j in ref_hashes[h]:
                if check_equal(i-w+1,j): out.append((i-w+1,j))
    return out
def kmp_search(text: str, pattern: str):
    """Knuth-Morris-Pratt (KMP) Algorithm for exact string matching."""
    if not pattern or len(pattern) > len(text): 
        return []
        
    lps = [0] * len(pattern)
    j = 0
    for i in range(1, len(pattern)):
        while j > 0 and pattern[i] != pattern[j]:
            j = lps[j - 1]
        if pattern[i] == pattern[j]:
            j += 1
            lps[i] = j
            
    res = []
    j = 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
            if j == len(pattern):
                res.append(i - j + 1)
                j = lps[j - 1]
    return res