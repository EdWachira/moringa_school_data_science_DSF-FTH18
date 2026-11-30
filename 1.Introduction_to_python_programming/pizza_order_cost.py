#small pizza: 8
#large pizza: 12
# toppings: 1
#delivery fee: 2 for the first 5miles, 1 for each additional mile


print("How many large pizzas do you want: ")
largepizzas = int(input())

#total cost for large pizzas
costLargePizzas = largepizzas * 12

print(f"The cost of the large pizzas is {costLargePizzas}")

#print("The cost of the large pizzas is", 12 * largepizzas)
smallpizzas = int(input("How many small pizzas do you want "))

#total cost for small pizzas
costSmallPizzas = smallpizzas * 8
print(f"The cost of the small pizzas is: {costSmallPizzas} ")

#total cost for both small and large pizzas
costAllPizzas = costSmallPizzas + costLargePizzas

print(f"The total cost of the pizzas is {costAllPizzas}")




toppings = int(input("How many extra toppings do you want: "))



costToppings = toppings * 1

#total cost for the toppings
print(f"The total cost of the toppings is {costToppings}")
#print(f"The total cost of the pizzas and toppings is : {costAllPizzas + costToppings}")
print("The total cost of the pizzas and toppings is: ", costAllPizzas + costToppings)

deliveryDistance = int(input("What is the delivery distance in miles "))

if deliveryDistance > 5:
    deliveryFee = (deliveryDistance - 5) *1
    totalcostDelivery = 2 + deliveryFee
else:
    totalcostDelivery = 2

#cost for the delivery
print(f"The total cost for the delivery is: {totalcostDelivery}")

#the total cost for the entire order
totalOrderCost = costAllPizzas + costToppings + totalcostDelivery
print(f"The total cost for your order is: {totalOrderCost}")


#print(f"The cost of smallpizzas is {costSmallPizzas}, cost of large pizzas is {costLargePizzas}, cost of all pizzas is {costAllPizzas}")
#print("The cost of smallpizzas is ", costSmallPizzas, "cost of large pizzas is: ", costLargePizzas, "cost of all pizzas is: ", costAllPizzas)
#print(10/3)