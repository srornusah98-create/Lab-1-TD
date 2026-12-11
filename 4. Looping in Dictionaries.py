stocks = { 
    'AAPL':121, 
    'AMZN':3380, 
    'MSFT':219, 
    'BIIB':280, 
    'QDEL':266, 
    'LVGO':144 
} 
print(f'stocks = {stocks}') 
new_stocks = {} 
for key,value in stocks.items(): 
    new_stocks[key] = value*1.02 
print(f'new stocks = {new_stocks}')