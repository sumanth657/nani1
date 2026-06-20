# a={}
# for i in range(10):
#     a.update({i:i**2})
# print(a.items())
        
#     # print(i,':',len(i))
a={'city':'hyd',
    # 'year':2026,
    'state':'telangana'
    }
b={i:len(j) for i,j in a.items()}
print(b)
# for i,j in a.items():
#     b.update({i:type(j)})
# print(b)
    # print(i,':',type(j))
# a['state']='telangana'
# a.update({'state':'ap'})
# print(a)
# a={i:i**2 if i%2==0 else 'invalid' for i in range(10) }
# print(a)
