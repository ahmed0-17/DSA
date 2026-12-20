def first_unique_character(string:str)->int:
    frequency={}
    for i in string:
        frequency[i]=frequency.get(i,0)+1
        
    for index,num in enumerate(string):
        if frequency[num]==1:
            return index 
    return -1   



    
            