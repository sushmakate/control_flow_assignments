#defined order list
orders = [1200,2500,800,1750,3000]
count = revenue = 0
for item in orders:
    #if amount is greater than 2000 give 15% discount
    if item>=2000:
        discount=(item*15)/100
        subtotal = item-discount
        discount_str = 15
        count +=1
        revenue= revenue+subtotal
    #if amount is greater than 1500 and less than 2000  give 10% discount   
    elif 1500<=item<2000:
        discount=(item*10)/100
        subtotal = item-discount
        discount_str = 10
        count +=1
        revenue= revenue+subtotal
    #if amount is greater than 1000 and less than 1500  give 7% discount      
    elif 1000<=item<1500:
        discount=(item*7)/100
        subtotal = item-discount
        discount_str = 7 
        count +=1
        revenue= revenue+subtotal
    #No discount for amount less than 1000    
    else :
        subtotal=item
        discount_str = 0 
        revenue= revenue+subtotal
    print(f"{item}->{discount_str}%->{subtotal}")    
print(f"Total Revenue after discount is: ",revenue)    
print(f"{count} orders received discount")