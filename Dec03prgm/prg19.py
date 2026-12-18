# isalnum()  method  demo  program  (Home  work)
print('A7$g'  . isalnum())  #   False
print('HYD' . isalnum())  #  True
print('+-$' . isalnum())   #  False
print('hyd' . isalnum()) #T 
print('hYd' . isalnum()) #T
print('9247' . isalnum()) #T
print('' . isalnum())   #F
print('A7g9'  . isalnum())#T 


'''
isalnum()  method
----------------------
1) When  does  it  return  False ?  --->  When  string  has  at  least  one  speical  character
																						(or)
															  when  string  does  not  have  alphabets  and  digits

2) When  does  it  return  True ?  --->  When  string  does  not  have  special  characters 
																			and
															  when  string  has  at  least  one  alphabet  (or)  digit																			

3) What  is  isalpha()  +  isdigit()  called ?  --->  isalnum()
'''