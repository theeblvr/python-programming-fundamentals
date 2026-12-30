def apply_discount(price, discount):
    if not isinstance(price, (int, float)):
        return 'The price should be a number'
    
    if not isinstance(discount, (int, float)):
        return 'The discount should be a number'

    if price <= 0:
        return 'The price should be greater than 0'

    if discount < 0 or discount > 100:
        return 'The discount should be between 0 and 100'

    final_price = price * (1 - discount / 100) 

    if isinstance(price, int) and isinstance(discount, int):
        return int(final_price)
    return float(final_price)

# Testing output    
price = 74.5
discount = 20.0
final_price = apply_discount(price, discount)

print(f'Price: {price}')
print(f'Discount: {discount}%')
print(f'Final Price: {final_price}')

