def encode(plain_text):
    e="abcdefghijklmnopqrstuvwxyz"
    m=""
    
    for c in plain_text.lower():
        if c.isdigit():
            m+=c
        elif not c.isalpha():
            continue 
        else:
            i=e.find(c)
            m+=e[-i-1]

    f=""
    for s in range(0,len(m),5):
        f+=m[s:s+5]+" "
    return f.strip()
    


def decode(ciphered_text):
    e="abcdefghijklmnopqrstuvwxyz"
    m=""
    
    for c in ciphered_text.lower():
        if c.isdigit():
            m+=c
        elif c.isspace():
            continue
        else:
            i=e.find(c)
            m+=e[25-i]
    return m 
            
        
        
    
