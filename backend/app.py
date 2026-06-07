from fastapi import FastAPI
from pydantic import BaseModel
from src.preprocess import normalize
from src.winnow import fp_index
from src.lsh import MinHasher, LSH
from src.similarity import ngram_set, tfidf_cosine, jaccard

app = FastAPI()
CORPUS = {}          # doc_id -> raw text
NORM = {}            # doc_id -> normalized text
FP_INV = {}          # hash -> list of (doc_id,pos)
MH = MinHasher(n=100); LSHIDX = LSH(20,5); SHINGLE_N=5

class Doc(BaseModel):
    doc_id: str
    text: str

@app.post("/index")
def index_doc(d: Doc):
    CORPUS[d.doc_id]=d.text
    norm,_ = normalize(d.text)
    NORM[d.doc_id]=norm
    # update fingerprints + LSH
    global FP_INV
    FP_INV = fp_index(NORM, k=SHINGLE_N, t=9)
    toks = set(norm.split())
    sig = MH.signature(toks)
    LSHIDX.add(d.doc_id, sig)
    return {"ok": True}

class AnalyzeReq(BaseModel):
    text: str
    top_k: int = 5

@app.post("/analyze")
def analyze(req: AnalyzeReq):
    sub_norm, _ = normalize(req.text)
    # LSH candidates
    sig = MH.signature(set(sub_norm.split()))
    cand = LSHIDX.query(sig)[:50] or list(NORM.keys())[:50]
    # score per candidate
    res=[]
    S = ngram_set(sub_norm, n=4)
    for did in cand:
        ref = NORM[did]
        j = jaccard(S, ngram_set(ref, n=4))
        tf = tfidf_cosine(sub_norm, ref)
        # approximate winnow overlap by shared fp hashes
        fp_sub = {h for _,h in fp_index({"q":sub_norm}, k=5, t=9).keys()} if False else set()  # placeholder
        wov = j*0.8  # proxy using Jaccard on 4-grams
        score = int(100*(0.3*wov + 0.5*tf + 0.2*j))
        res.append({"doc_id": did, "score": score, "tfidf": tf, "jaccard": j})
    res.sort(key=lambda x: -x["score"])
    return {
        "overall": int(sum(r["score"] for r in res[:req.top_k])/max(1,req.top_k)),
        "candidates": res[:req.top_k]
    }