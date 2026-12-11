person = { 
    'first_name':'John', 
    'last_name':'Doe',
    'age':25, 
    'favorite_colors':['blue','green'], 
    'status': True 

} 
print(f'person = {person}') 
del person['status'] 
print(f'after removing "status" from person = {person}') 
