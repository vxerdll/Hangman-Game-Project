
def deposit(balanced):
  print("****************************")
  amount=float(input("how much do you want to deposit? DZ"))
  print("****************************")
  if amount <= 0:
     print("****************************")
     print("invalid")
     print("****************************")
     return 0
  else:
   return amount

def show_balanced(balanced):
  print()
  print("****************************")
  print(f"your balanced is: {balanced}")
  print("****************************")
  print()

def withdraw(balanced):
  print("****************************")
  amount=float(input("how much do you want to withdraw? DZ"))
  print("****************************")
  if amount <= 0:
       print("****************************")
       print("invalid")
       print("****************************")
       return 0
  elif amount>balanced:
     print("****************************")
     print("error, enter a valid amount")
     print("****************************")
     return 0
  else:
     return amount


def main():

  print("****************************")
  print("****** BANKING PRGRAM ******")
  print("****************************")
  print("1.Show balance")
  print("2.deposite")
  print("3.withdraw")
  print("4.Exite")

  is_runing = True
  balanced = 0
  while is_runing:
    print("****************************")
    choise=input("enter your choise(1-4): ")
    print("****************************")
    match choise:
      case "1":
          show_balanced(balanced)
      case "2":
          balanced += deposit(balanced)
      case "3":
          balanced -= withdraw(balanced)
      case "4":
          is_runing = False
      case _:
          print("****************************")
          print("plese enter a valid text")
          print("****************************")

  print("****************************")
  print("thank you ! have a good day")
  print("****************************")


if __name__ == '__main__':
  main()