from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def ngram_set(text:str, n=4):
    toks=text.split()
    return {" ".join(toks[i:i+n]) for i in range(len(toks)-n+1)}

def jaccard(a:set, b:set)->float:
    return len(a&b)/max(1,len(a|b))

def tfidf_cosine(a:str, b:str)->float:
    tf = TfidfVectorizer(min_df=1, ngram_range=(1,2))
    M = tf.fit_transform([a,b])
    return float(cosine_similarity(M[0], M[1])[0,0])