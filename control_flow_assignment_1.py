#get order amount and convert into intiger
order_amount_input = input('Enter order amount :')
try:
    #convert order amount into float
    order_amount = float(order_amount_input)
    #if amount is greater than 2000 give 15% discount
    if order_amount>=2000:
        discount=(order_amount*15)/100
        subtotal = order_amount-discount
        discount_str = 15
    #if amount is greater than 1500 and less than 2000  give 10% discount   
    elif 1500<=order_amount<2000:
        discount=(order_amount*10)/100
        subtotal = order_amount-discount
        discount_str = 10
    #if amount is greater than 1000 and less than 1500  give 7% discount      
    elif 1000<=order_amount<1500:
        discount=(order_amount*7)/100
        subtotal = order_amount-discount
        discount_str = 7 
    #No discount for amount less than 1000    
    else :
        subtotal=order_amount
        discount_str = 0 
    #add tax on subtotal       
    tax= (subtotal*5)/100
    final_amt = subtotal+tax  
    print(f"You got {discount_str}% and Your invoice is sutotal:{subtotal}, tax:{tax}, final total is {final_amt}")       
#if input is not number throw error and exit
except ValueError:
    print("Input is not valid number")
    exit
