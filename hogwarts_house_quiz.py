# HOGWARTS HOUSE QUIZ
print("~" * 50)
print("🏰 WELCOME TO THE HOGWARTS SORTING HAT QUIZ! 🏰")
print("~" * 50)
print("\nAnswer the questions to discover your house!")
print("Gryffindor 🦁 | Ravenclaw 🦅 | Hufflepuff 🦡 | Slytherin 🐍")
print("~" * 50)


g = 0
r = 0 
h = 0
s = 0
print("Q1) Do you like Dawn or Dusk?")
print("    1) Dawn")
print("    2) Dusk")
q1 = int(input(": "))
if q1 == 1:
  g += 1
  r += 1
elif q1 == 2:
  h += 1
  s += 1
else:
  print("Wrong input.")

print("Q2) When I’m dead, I want people to remember me as:")
print("    1) The Good")
print("    2) The Great")
print("    3) The Wise")
print("    4) The Bold")
q2 = int(input(" :"))
if q2 == 1:
  h += 2
elif q2 == 2:
  s += 2
elif q2 == 3:
  r += 2
elif q2 == 4:
  g += 2
else:
  print("Wrong input.")

print("Q3) Which kind of instrument most pleases your ear?")
print("    1) The violin")
print("    2) The trumpet")
print("    3) The piano")
print("    4) The drum")
q3 = int(input(" :"))
if q3 == 1:
  s += 4
elif q3 == 2:
  h += 4
elif q3 == 3:
  r += 4
elif q3 == 4:
  g += 4
else:
  print("Wrong input.")

print("Gryffindor:" , g)
print("Ravenclaw:" , r)
print("Hufflepuff:" , h)
print("Slytherin:" , s)
