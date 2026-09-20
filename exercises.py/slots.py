import random
import time
def slots(balance, bet):
  dictionary_symbols={"🎈" :100,
                      "🎆" :200,
                      "🎇" :400,
                      "🧨" :600,
                      "✨" :1000}

  symbols=[]
  for time in range(1,4):
     symbols.append(random.choice(list(dictionary_symbols.keys())))

  
  for symbol in symbols:
        print(symbol, end=" | ")
      

  if symbols[0]!=symbols[1] or symbols[1]!=symbols[2] or symbols[0]!=symbols[2] :
    print()
    print("**************************")
    print("soory! you lost this round")
    print("**************************")
    balance=balance-bet
    return balance
  else :
    print()
    print("*******************************")
    print("congrats!! you win this round!!")
    print("*******************************")
    balance = balance + (dictionary_symbols.get(symbols[0])*3)
    return balance



def main():

  balance=2000
  print("*************************************")
  print("****** WELCOME TO PYTHON SLOTS ******")
  print("*************************************")
  
  print(" the symbols are :🎈:100 🎆:200 🎇:400 🧨:600 ✨:1000")
  while balance>0:
    balance = float(balance)
    
    print(f"current balance: DZ {balance}")

    bet=float(input("place your bet amount (0 for quit): DZ "))
    if bet==0:
      break
    while bet<0 or bet > balance:
      bet=float(input(f"invalid amount please enter amount between (1-{balance}): DZ"))
    
    print()
    print("spining...")
    time.sleep(2)
    balance = slots(balance ,bet)
  print("***********************************")
  print("           END GAME!!              ")
  print(f"  your final balanced : {balance}DZ")
  print("***********************************")

if __name__ == '__main__':
  main()