def rows(letter):
    p = ord(letter.lower())-ord('a')+1
    a='A'
    r=1
    l=[]

    for i in range(0,p,1):
        s=""
        if i==0:
            s=s+(" "*(p-i-1))+a+(" "*(p-i-1))
            l.append(s)
            a=chr(ord(a)+i+1)
            continue 
        else:
            s=s+(" "*(p-i-1))+a
            s=s+(" "*r)+a+(" "*(p-i-1))
            r=r+2
        l.append(s)
        a=chr(ord(a)+1)


    r=r-4
    a=chr(ord(a)-2)
    for i in range(p-1,0,-1):
        s=""
        if i==1:
            s=s+(" "*(p-i))+a+(" "*(p-i))
            l.append(s)
            continue

        s=s+(" "*(p-i))+a+(" "*(r))+a+(" "*(p-i))
        r=r-2
        l.append(s)
        a=chr(ord(a)-1)
        


    return l
        
    
