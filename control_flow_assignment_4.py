#daily_sales list
daily=[200, 150, 0, 400, 50, -1, 300]
#total_sale start from 0
total_sales = 0
#iterate through list
for item in daily:
    #for currupted data break loop
    if item == -1:
        break
    #for no sales continue 
    elif item == 0:
        continue
    #valid amounts will add in total sales
    else:
        total_sales = total_sales + item
        print(total_sales)
#final total value        
print(total_sales)        