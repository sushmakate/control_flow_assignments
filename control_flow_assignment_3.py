#declare blank list of amounts
order_amt=[]
while True:
    #show menu to user
    print("--------Menu-------")
    print("1 - Add order amount ")
    print("2 - Show all orders and totals after applying discount")
    print("q - Quit")
    #ask for input choice
    input_value = input("Please select option: ")
    #insert into order list
    if input_value=='1':
        try:
            #convert into float and add in list
            amt = float(input('Enter order amount:'))
            order_amt.append(amt)
            print('order added successfully')
        #if value is not float throw an error    
        except ValueError:
            print('Invalid amount')  
            continue  
    #show discount on orders    
    elif input_value=='2':
        #for blank list
        if not order_amt:
            print('No order available')
            continue
            total=0
        #iterate through list    
        for item in order_amt:
            #if amount is greater than 2000 give 15% discount
            if item>=2000:
                discount=(item*15)/100
                subtotal = item-discount
                discount_str = 15
            #if amount is greater than 1500 and less than 2000  give 10% discount   
            elif 1500<=item<2000:
                discount=(item*10)/100
                subtotal = item-discount
                discount_str = 10
            #if amount is greater than 1000 and less than 1500  give 7% discount      
            elif 1000<=item<1500:
                discount=(item*7)/100
                subtotal = item-discount
                discount_str = 7 
            #No discount for amount less than 1000    
            else :
                subtotal=item
                discount_str = 0 
            print(f"Your amount is {item} You got {discount_str}% and final total is {subtotal}")               
    #quit the program
    elif input_value.lower()=='q':
        break 
    #check correct option entered     
    else:
        print("Invalid choice. Please try again.")
        continue 

    