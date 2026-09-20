import time

qutions=("how many elements are in the periodic tabele?: ",
         "which animal lays the largest egg?: " ,
         "what is the most abundent gas in Earthe's atmosphere?: ",
         "how many bons are in the human body?: " ,
         "which planet in the solar system is the hottest?: ")

options=(("A. 116","B. 117","C. 118","D. 119"),
         ("A. whale","B. crocodile","C. elephant","D. ostrich"),
         ("A. Nitrogen","B. oxygen","C. carbon","D. hydrogen"),
         ("A. 206","B. 207","C. 208","D. 209"),
         ("A. mercery","B. Venus","C. Erths","D. mars"))

answers=("C", "D", "A", "A", "B")
gesses=[]
score=0

qution_num=0

print("*** QUIZE GAME ***")
for x in qutions:
  print("------------")
  print(x)
  for y in options[qution_num]:
    print(y)
  guess=input("enter your answere(A, B, C, D): ").upper()
  gesses.append(guess)
  if guess==answers[qution_num]:
   print("CORRECT!!")
   score+=1
  else:
   print("WORONG!!")
   print(f"{answers[qution_num]} is the correct answere")
  time.sleep(1)
  qution_num+=1

print("-------------------")
print("     RESULTS       ")
print("-------------------")

print("the answers is: ", end="")
for x in answers:
  print(x, end=" ")
print()

print("and your gesses is: ", end="")
for y in gesses:
  print(y, end=" ")
print()
print(f"YOUR SCORE: {score}/5")
    

  
  




