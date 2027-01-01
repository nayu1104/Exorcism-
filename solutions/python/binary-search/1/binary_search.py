def find(search_list, value):
    m=0
    c=0
    while(len(search_list)>0):
        m=len(search_list)//2
        if value == search_list[m]:
            return c+m
        if value>search_list[m]:
            c+=len(search_list[:m+1])
            search_list=search_list[m+1:]
        else:
            search_list=search_list[:m]

    raise ValueError("value not in array")
        
    
    
