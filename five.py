# # function defined
# def calcu_vat(price):
#     new_price = price + price*0.18
#     print(new_price)
#     # function call
# calcu_vat(100)
# write a function wheather a number is odd or even.
# def oddoreven(num):
#     if(num%2==0):
#         print("the num is even")
#     else:
#         print("the num is odd")

# n=int(input("enter a number:"))
# oddoreven(n)
#waf to count the number of vowel in the string,
# def letters(words):
#     count = 0
#     for letters in words:
#         if letters in "aeiou":
#             count=count + 1
#     print("n of count:",count)
# num=(input("enter a letter:"))
# letters(num)
# waf a number whether a prime or not.
# def primeornot(num):
#     if num<=1:
#            print("it is not a prime number:")
#     else:
#         for i in range(2, num):
#              if num%i==0:
#                  print("it is not a prime number:")
#                  break4
#         else:
            
#             print("it is a prime number:")
# let = (int(input("enter a number:")))
# primeornot(let)
#waf to return the agerage marks if list of marks is passed as parameter
def average(marks):
    total = sum(marks)
    avg = total / len(marks)
    print("Average marks:", avg)


marks = int(input("Enter marks: "))
average(marks)