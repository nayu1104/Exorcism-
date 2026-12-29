def commands(binary_str):
    a=["wink","double blink","close your eyes","jump"]
    l=[]
    for i,ac  in enumerate(a):
       if binary_str[-1-i]=='1':
           l.append(ac)

    if binary_str[0]=='1':
        l.reverse()
        
    return l
    
    
