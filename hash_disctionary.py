n = [5,3,2,2,1,5,5,7,5,10]
m = [10,111,1,9,5,67,2]

hash_dict = {}
count = 0

for i in n:
    if hash_dict.get(i) is not None:
        hash_dict[i] +=1
    else :
        hash_dict[i] = 1

print(hash_dict)  

for j in m:       
    if hash_dict.get(j) is not None:
       print(hash_dict.get(j))


    #    log10+log8 = 2log10 
    #     0(2)