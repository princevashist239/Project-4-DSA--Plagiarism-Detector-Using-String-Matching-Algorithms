import random, mmh3
import numpy as np

class MinHasher:
    def __init__(self, n=100, seed=42):
        random.seed(seed)
        self.seeds=[random.randint(1,1<<31) for _ in range(n)]
        
    def signature(self, tokens:set[str]):
        sig=[]
        for s in self.seeds:
            m = min(mmh3.hash(t, s, signed=False) for t in tokens) if tokens else 2**32-1
            sig.append(m)
        return np.array(sig, dtype=np.uint32)

class LSH:
    def __init__(self, bands=20, rows=5):
        self.bands=bands; self.rows=rows; self.tables=[{} for _ in range(bands)]
        
    def add(self, doc_id:str, sig:np.ndarray):
        for b in range(self.bands):
            s=sig[b*self.rows:(b+1)*self.rows].tobytes()
            self.tables[b].setdefault(s, []).append(doc_id)
            
    def query(self, sig:np.ndarray):
        cand=set()
        for b in range(self.bands):
            s=sig[b*self.rows:(b+1)*self.rows].tobytes()
            cand.update(self.tables[b].get(s,[]))
        return list(cand)