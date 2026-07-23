def calculator():
    print("\n=====simple calculator====")

first_num=float(input("enter your num"))
second_num=float(input("enter ypour num"))

print("\n choose an operation:")
print("1.addition(+)") 
print("2.subraction(-)")
print("mutltiplication(*)")
print("division(/)")


choice=input("enter your chioce(1-4):")
if choice == "1":
    result= first_num+second_num
    print(f"\nresult={result}")

elif choice == "2":
   result= first_num-second_num
   print(f"\nresult={result}")
    
elif choice == "3":
  result= first_num*second_num
  print(f"\nResult = {result}")

elif choice == "4":
    if second_num != 0:
            result =first_num/second_num
            print(f"\nResult = {result}")
    else:
            print("\nError! Division by zero is not allowed.")

else:
    print("\nInvalid Choice! Please select between 1 and 4.")


# main program
print("welcome to the simple calculator!")
while True:
   calculator()

   again=input("\n do you want to calculate again?(yes/no):")
   if again != "yes":
    continue
   elif again in ["no","n"]:
    print("thankyou  for using calculator!")
    break
   else:
    print("\nInvalid input! Exiting the program.")
    break
