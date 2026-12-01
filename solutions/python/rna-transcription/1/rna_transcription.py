def to_rna(dna_strand):
    r=""
    for c in dna_strand:
        if c=='G':r+='C'
        elif c=='C':r+='G'
        elif c=='T':r+='A'
        elif c=='A':r+='U'
    return r