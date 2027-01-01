
def find_anagrams(word, candidates):
    f=[]
    l_w = word.lower()
    for w in candidates:
        t=w
        if sorted(l_w) == sorted(w.lower())and w.lower()!=l_w:
            f.append(t)
        
    return f
