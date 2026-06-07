def coverage_from_matches(matches, window=50, text_len=0):
    # matches: list of (start, length); approximate covered chars
    covered=[0]*text_len
    for s,l in matches:
        for i in range(s, min(s+l, text_len)): covered[i]=1
    return sum(covered)/max(1,text_len)

def blended_score(exact_cov, winnow_overlap, tfidf, jacc):
    # weights tuneable
    w1,w2,w3,w4 = 0.4,0.3,0.2,0.1
    return int(100*(w1*exact_cov + w2*winnow_overlap + w3*tfidf + w4*jacc))