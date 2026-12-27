def answer(question):
    q=question.removeprefix("What is").removesuffix("?")
    tocken=q.replace("multiplied by","multiply").replace("divided by","divided").split()
    if len(tocken)==0:
        raise ValueError("syntax error")
    if len(tocken)==1:
        return int(tocken[0])
    if len(tocken)<=2:
        if tocken[1] not in("divided","multiply","plus","minus"):
            raise ValueError("unknown operation")
        raise ValueError("syntax error")

    try:
        s=int(tocken[0])
    except:
        raise ValueError("syntax error")
    
    
    for i in range(1,(len(tocken)),2):
        o=tocken[i]
        try:
            n=int(tocken[i+1])
        except:
            raise ValueError("syntax error")
        
        match o:
            case "divided":
                s= s//int(tocken[i+1])
            case "multiply":
                s= s*int(tocken[i+1])
            case "plus":
                s= s+int(tocken[i+1])
            case "minus":
                s= s-int(tocken[i+1])
            case _:
                raise ValueError("syntax error")
                return

    return s

    
