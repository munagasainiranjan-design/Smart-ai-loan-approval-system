#TItle=Smart ai lon system or credit apporoval system
count = 1
while count <= 3:
  Name=input("What is your name: ")
  Salary=int(input("How much is your salary: "))
  CibilScore=int(input("How much is your cibil score: "))
  if Salary >= 50000 and CibilScore >= 750:
    print("Congrats!",Name,"You will get instant loan approval ")
    print("Thank you")
  elif Salary >= 30000 or CibilScore >= 700:   
    print("congrats!",Name,"Your loan had moved to renewal process ")
    print("Thank you")  
  else:  
    print("You will not eligible for loan ")
    print("Thank you") 
  count = count + 1
