maths=["charlie","kevin","alice","bob","leo"]
physics=["jack","paolo","alex","bob","charlie"]
mathname=input("enter new student name:")
maths.append(mathname)
phyname=input("enter new student name:")
physics.insert(2,phyname)
maths.sort()
physics.sort()
mathremove=input("enter a student name to remove:")
if mathremove in maths:
    print("true")
    maths.remove(mathremove)

else:
    print("false")

phyremove=input("enter a student name to remove:")
if phyremove in physics:
    print("true")
    physics.remove(phyremove)
else:
      print("false")
print(maths)
print(physics)
