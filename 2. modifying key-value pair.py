person = { 
    'first_name':'John', 
    'last_name':'Doe', 
    'age':25, 
    'favorite_colors':['blue','green'], 
    'status': True 
} 
print(f'person = {person}') 
#Add new key-value pair 
person['gender']='Male' 
print(f'added new key-value to person = {person}') 
#Modify value of existing key 
person['age']=30 
print(f'modified person={person}')