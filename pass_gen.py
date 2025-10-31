
# import random
# import string
# passlen=int(input('Enter Your password length: '))

# # by importing string we will imporr all the upper,lower and special characters and digits too

# L_letter=string.ascii_lowercase
# U_letter=string.ascii_uppercase
# special_char=string.punctuation
# digits=string.digits

# S=[]  # I wrote this so i can store all the characters in it which i imported by using 'string' 

# S.extend(L_letter)
# S.extend(U_letter)
# S.extend(digits)
# S.extend(special_char)

# #now we will shufle all the chararcters
# random.shuffle(S)

# print(''.join(S[0:passlen]))
'''       .
          .
          .
          .
          .
          .
means join all the char in one string

'''


# other way to do it

import random

#if u dont want to use string, then store all the char in one string



def pass_gen():
    all_char=list('ascjcwjvwhvjnkn jnqojuh12y65732182-9329!@#$%^&*()_+|}{POUYTREWQLKJHGFDSA')
    
    passlen=int(input('Enter your password length: '))
    
    random.shuffle(all_char)
    
    s=[]

    if passlen<8:
        print('Enter a number bigger than 8')
        return
    else:
        s.extend(all_char)
        print(''.join(s[0:passlen]))

pass_gen()


