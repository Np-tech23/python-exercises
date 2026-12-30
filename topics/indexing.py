credit_card_number = "1234-5678-9012-3456"

#print(credit_card_number[0:4])  # Output: 1234
#print(credit_card_number[5:9])  # Output: 5678
#print(credit_card_number[10:14])  # Output: 9012
#print(credit_card_number[15:19])  # Output: 3456

print(f"The credit card number is: XXXX-XXXX-XXXX-{credit_card_number[-4:]}")  # Output: 3456
