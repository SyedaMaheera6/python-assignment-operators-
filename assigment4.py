print("===============================================================")
print('"FOOD DELIVERY BILL SYSTEM"')
print("===============================================================")
#burger and pizza prices
burger_price=500
pizza_price=800
#quantity of both items
burger_quantity=3
pizza_quantity=1
#total bill
total_food_price = (burger_price * burger_quantity) + (pizza_price * pizza_quantity)
#delivery charges
delivery_charges= 175
#final bill after adding delivery charges
final_bill = total_food_price +delivery_charges
print("total food price:",total_food_price)
print("delivery charges:",delivery_charges)
print("final bill:",final_bill)
print("==================================================================")
print('"STUDENT CALCULATION RESULT"')
print("==================================================================")
#marks of 5 subjects
sub_1 = 70
sub_2 = 60
sub_3=65
sub_4 =55
sub_5 =75
#total marks
total_marks = (sub_1)+(sub_2)+(sub_3)+(sub_4)+(sub_5)
#percentage
percentage=(total_marks/350)*100
#determine if percentage is greather than or equal to 50
pass_status =percentage >= 50
print("Total Marks:",total_marks)
print("Percentage Marks:",percentage)
print("Pass Status:",pass_status)
print("======================================================================")
print('"ONLINE SHOPPING DISCOUNT"')
print("======================================================================")
Product_price = 5000
#store discount percentage
discount_percentage = 20
#calculate discount amount
discount_amount =Product_price * (discount_percentage / 100)
#calculate final price after discount
final_price = Product_price-discount_amount
comparison_result =final_price<5000
print("Product price:",Product_price)
print("Discount amount:",discount_amount)
print("Final price:", final_price)
print("Comparison result:",comparison_result)
print("====================================================================")
print("BANK ACCOUNT BALANCE")
print("=======================================================================")
# current account balance
Account_balance = 70000
# ATM with drawl amount
withdrawl_amount = 6000
# subtract with drawl amount balance with assignment operators
account_balance = withdrawl_amount
#mobile_banking_fees
banking_fees = 1000
account_balance = banking_fees
print("withdrawl amount:",withdrawl_amount)
print("Banking Fees:", banking_fees)
print("Remaining Balance:", Account_balance)
print("=========================================================================")
print("MOBILE LOGIN VERIFICATION")
print("======================================================================")
#user name status
username_status = True
#Password status
password_status = True
#fingerprint_status
finger_print_status= True
#check login access using logical operators
final_login_result = username_status and (password_status or fingerprint_status)
print("username_status:",username_status)
print("password status:",password_status)
print("fingerprint status:", finger_print_status)
print("final login resullt:",final_login_result)
print("===========================================================================")
print("CAR FUEL AVERAGE")
print("=========================================================================")
#total kilometer travellled
total_kilometer=450
#total fuel used in liter
fuel_used = 20
#car average
average = total_kilometer/fuel_used
#determine if average is greater than or equal to 50
comparison_result = average>=50
print("total kilometer:",total_kilometer)
print("fuel_used:",fuel_used)
print("car average:",average)
print("Comparison result:",comparison_result)
print("===========================================================================")
print('"EMPLOYMENT SALARY MANAGEMENT"')
# employe basic salary
basic_salary = 70000
#bonus amount 
bonus=15000
# add bonus using assignment operators
basic_salary+=bonus
#tax amount
tax=5000
#subtract tax from salary
basic_salary-=tax
#calculate final salary
final_salary = basic_salary
print("basic salary:",basic_salary)
print("bonus:",bonus)
print("tax:",tax)
print("final salary:",final_salary)  
print("==============================================================================")
print("UNIVERISTY ELIGIBILITY CHECK")
print("==============================================================================")
#student percentage
percentage = 75
#test status
test_status = True
# eligibility result using logical operators
eligibility_result = (percentage>=60)and(test_status==True)
print("percentage:",percentage)
print(" teststatus:",test_status)
print("eligibility result:",eligibility_result)
print("===========================================================================")
print("ELECTRICITY BILL CALCULATION")
print("===========================================================================")
# number of eectricity units
units=450
#price per unit
unit_price = 25
#calculate total bill
total_bill = units*unit_price
#tax_amount
tax= 550
#add tax charges = tax
#final electricity bill
final_bill = total_bill
print("units:",units)
print("unit price:",unit_price)
print("tax:",tax)
print("final bill:",final_price)
print("===========================================================================")
print("SMARTPHONE INSTALLMENT SYSTEM")
print("==========================================================================")
#mobile phone price
phone_price = 85000
#mobile phone down payment
down_payment = 30000
#calculate remaining amount
remaining_amount = phone_price-down_payment
#divide remaining amount into 12 month installment
monthly_installment= remaining_amount/12
#print true if monthly installment is less than or equal to 5000
comparison_result=monthly_installment<=5000
print("Mobile phone price:",phone_price)
print("Down payment:",down_payment)
print("Remaining amount:", remaining_amount)
print("Monthly installment:",monthly_installment)
print("Comparison result:",comparison_result)