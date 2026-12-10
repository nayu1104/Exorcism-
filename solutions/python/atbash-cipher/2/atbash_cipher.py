ALPHABET="abcdefghijklmnopqrstuvwxyz"

def encode(plain_text):
    m= t(plain_text)
    ch=[m[i:i+5] for i in range(0,len(m),5)]
    return " ".join(ch)
    

def decode(ciphered_text):
    
    return t(ciphered_text) 
            
def t(text):
    chars=[]
    for c in text.lower():
        if c.isdigit():
            chars.append(c)
        elif not c.isalpha():
            continue
        else:
            i=ALPHABET.find(c)
            chars.append(ALPHABET[-i-1]) 
        
    return "".join(chars)
        
    
