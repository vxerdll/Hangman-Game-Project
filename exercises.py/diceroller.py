import random

dictionary_dice={1:("┌─────────┐",
                    "│         │",
                    "│    ●    │",
                    "│         │",
                    "└─────────┘"),
                 2:("┌─────────┐",
                    "│  ●      │",
                    "│         │",
                    "│      ●  │",
                    "└─────────┘"),
                 3:("┌─────────┐",
                    "│  ●      │",
                    "│    ●    │",
                    "│      ●  │",
                    "└─────────┘"),
                 4:("┌─────────┐",
                    "│  ●   ●  │",
                    "│         │",
                    "│  ●   ●  │",
                    "└─────────┘"),
                 5:("┌─────────┐",
                    "│  ●   ●  │",
                    "│    ●    │",
                    "│  ●   ●  │",
                    "└─────────┘"),
                 6:("┌─────────┐",
                    "│  ●   ●  │",
                    "│  ●   ●  │",
                    "│  ●   ●  │",
                    "└─────────┘")}

dice=[] ##die=1,2
total=0

number_dice=int(input("how many dice ?"))

for x in range(number_dice) :
  dice.append(random.randint(1,6))
print(dice)

for die in range(number_dice):
  for line in dictionary_dice.get(dice[die]):
    print(line)

for die in dice:
  total=total+die
print(f'your total is: {total}')