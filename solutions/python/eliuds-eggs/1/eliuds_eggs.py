def egg_count(display_value):
    l=[]
    while display_value>0:
        b=display_value%2
        display_value=display_value//2
        l.append(b)
    c=0

    
    for i in l:
        if i == 1:
            c=c+1
             
    
    return c
