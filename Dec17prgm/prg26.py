# Find  outputs (Home  work)
a = {'AB' : 'Hyd' ,  'CD' : 'Sec' ,  'EF' : 'Cyb' ,  'GH' : 'Pune'}
for  x , y   in  a . items():  
       print(x , y , sep = ' ... ') 
print()	
'''
AB ... Hyd
CD ... Sec
EF ... Cyb
GH ... Pune
'''   
for  x , y   in  a . keys():  
       print(x , y , sep = ' ... ')  
print()	
'''
A ... B
C ... D
E ... F
G ... H'''

for  x , y   in  a: 
       print(x , y , sep = ' ... ')	 
print()	 
'''
A ... B
C ... D
E ... F
G ... H
'''
for  x , y , z   in  a . values():  
       print(x , y , z , sep = ' ... ')

'''
H ... y ... d
S ... e ... c
C ... y ... b
error for pune
'''