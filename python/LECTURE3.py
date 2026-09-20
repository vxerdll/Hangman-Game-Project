class car:

  company="samsung"           ## hada kaml yst5dmoh 
  num_cars=0
  def __init__(self,module,color,year,is_sale):
    self.module=module
    self.color=color  #hado var yst5dmo lda5l brk
    self.year=year
    self.is_sale=is_sale

    car.num_cars+=1  ## hna nktb car mashi self psc num_cars is global

  def drive(self):
    print(f"you drive the {self.module}")



car1=car("BMW","red",2035,False) ##hn n3itt ll class 

car1.drive()                     ## hna n3it l functhion li rahi da5l class

print(car1.module)                ## yprinti l var module

print(car.company)               ##yprinti l global var ntbhi l afdl nktb name 
                                 ##of calss rather than the subject!!
print(car.num_cars)




class animals:
  def __init__(self,name):
    self.name=name
    self.is_alive=True

  def eating(self):
    print(f"{self.name} is eating")

class dog(animals):               ## hada the SON (DOG) for the FATHER (ANIMALS)
  def speaking(self):
    print("WOOF")

Dog=dog("scopido")

print(Dog.name)
Dog.eating()    ## mn l FAYHER function

Dog.speaking()  ## mn l SON function

## son 9adr ykon 3ndh kthr mn father w father 9adr ykon 3ndo grandfather