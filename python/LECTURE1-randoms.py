import random 
number=random.randint(1,100)
print(number)

low=1
high=100
number1=random.randint(low,high)
print(number1)

options=("rock", "scissors", "paper")
play=random.choice(options)
print(play)

random.shuffle(options) ##yrtb 3chwaai

###FUNCTIONS#####
def happy_birthday(x, y):
  print(f"happy birthday {x}")
  print(f"your age is {y}") 

happy_birthday

def add(x,y): ## n9dr ndirhm default add(x,y=2) w n9dr nghir ki n3itlha
  z=x+z
  return z
print (add(y=1,x=2)) ##keywords hia ani n9dr n7ddhm 7ta machi mrtbin


sep="-"### output : 1-2-3-4-5 kima end=""

def display_name(*args):
  for arg in args          ## nst5dmo *args ki nkon 7aba nst9bl 3dad ghif m7dod 
                            ## mtlan 1+2+4+5 add function
  print(arg, end=" ")

def address(**kwargs):
  for value, key in kwargs.items(): ## ** n9dr nda5l 3dd ghir ma7dod mn l keyword
    print(f"{key}: {value}")        ## **kwargs ykono mn fasilt dicthionary (x:y)

address(etreet=1234,
        apt=23,
        city='us')


numbers=[1,2,3,4,5]
    ##n9dr nst5dm reversed(numbers) bash t9lbhm


    ## in/not in nst5dmha ki ykon 3ndi 7aja w n7oss 3liha fin[string/set/dictionary]
              

              ### list comperhension ####
  formula=[expresion for value in iterible if condition ]
                                  (string/set/dictionary)
exemple:
doubles=[x * 2 for x in range(1, 11)]  ## hadi i5tisar 

               ## match case (switch)

def day_of_week(day):
     match day: ##switch day
            case 1 | 2: ## | is OR
                  return "it is sunday"
            case _:
                  return "its not valid"


         ##  n9dr ndir ***import file***
         # mb3d n3itlha kim kaml file.pi mathlan
         #lmtghirat nbdaw b local-> enclosed->globel->built-in(LEGB)

  ##print row[]
  
  print(" | ".join(row)) 