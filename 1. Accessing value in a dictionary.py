person = { 
    'first_name':'John', 
    'last_name':'Doe', 
    'age':25, 
    'favorite_colors':['blue','green'], 
    'status': True 
} 
print(person['first_name']) 
print(person['last_name']) 
# Using get method 
print('Using get method:') 
print(person.get('age'))