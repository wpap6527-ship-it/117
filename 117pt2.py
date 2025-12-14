test_d ={'name':'ethan' , 'grade':5 , 'age':5}
print("the original dictonary :" + str(test_d) )


e = 5
res=0
for key in test_d:
    if test_d[key]==e:
        res=res+1

print("frequency of e is :"  + str(res))