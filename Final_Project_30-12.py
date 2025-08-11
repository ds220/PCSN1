#PRACTICAL COURSEWORK - GROUP 3 15:00-17:00
#MEMBERS:
# - Darren Scott
# - Other students have been anonymised

# Build Date: 2021/12/30 14:25

import random
import os
import csv
import platform
from hashlib import sha256

#Student Account Class
class StudentAccount:
  def __init__(self, name, lastName, id, points, email, contact_num, password, module1, module2):
    self.name = name
    self.lastName = lastName
    self.id = int(id)
    self.points = float(points)
    self.email = email
    self.contact_num = contact_num
    self.password = password
    self.module1 = module1
    self.module2 = module2
     
  def topup(self, amount):
    self.points += amount
     
  def print_points(self):
    print("\n\t\t\tYour points: ", self.points)

#REGISTER USER FUNCTION
def registeruser(rdict):
      #asks for user input for these following tasks
    name = input("\n\t\t\tPlease enter your name: ")   
    lname = input("\n\t\t\tPlease enter your last name: ")
    email = input("\n\t\t\tPlease enter your email address: ")
    contact_number = input("\n\t\t\tPlease enter your contact number: ")
    passwd = input("\n\t\t\tPlease enter your password: ") #Temporarily used for testing purposes
    
    while (True): #this loop checks the random generated account number is unique
      acc = random.randint(1,10000) #bank account numbers are in a range of 1 to 10000

      if acc not in rdict.keys():
        object = StudentAccount(name= name, #sets input information to object class
                                lastName = lname, 
                                id = acc, 
                                points = float(400), 
                                email = email, 
                                contact_num = contact_number, 
                                password = sha256(passwd.encode('utf-8')).hexdigest(), #Encodes the password using SHA256 for security concerns
                                module1 = "",
                                module2 = ""
        )
        #Creates the object with appropiate information
                                
        rdict[acc]=object
        print ("\n\t\t\tMr/Ms ", name," ",lname, ".\n\t\t\tYour student ID is:",acc, sep='')
        #print (student_dict) #TEST CODE FOR ENSURING OBJECT IS PRINTED PROPERLY
        break


#TOP-UP PROMPT FUNCTION
def topup_prompt(tacc, tdict):
    points = float(input("\n\t\t\tPlease enter amount of points to top up account with: ")) #Gets number of points from user
    print("\n\t\t\tYour account number is: ", tacc, "Amount to top up with ", points) 
      
    while (True):
      confirm = input("\n\t\t\tContinue?  Y/N: ") #Asks user to confirm if they want to continue with top up

      if confirm.lower() == "y":           
        tdict[tacc].topup(points) #tops up the students points          
        print("\n\t\t\t", points, "has been added to your account ", tdict[tacc].points)        
        break

      elif confirm.lower() == "n":
        print("\n\t\t\tNo points have been added to you account")
        break

      else:
        print("Please enter a valid option!")

#SELECTING MODULES
def select_module(sacc, sdict):
  
  if len(sdict[sacc].module1) > 0 and len(sdict[sacc].module2) > 0:
    print("\n\t\t\tYou have already selected your choices. You cannot edit them.\n\t\t\t\
          Selected Choices for Student ID: ", sacc, ":\n\t\t\t\
          ", sdict[sacc].module1, "\n\t\t\t\
          ", sdict[sacc].module2, sep='')
    return

  module1 = "Programming 1"
  module2 = "Programming 2"
  module3 = "Networking 1"
  module4 = "Networking 2"

  while(True):
    print("\n\t\t\tPlease select two different modules you wish to study.\n\t\t\tThese can be two of Programming 1, Programming 2, Networking 1 or Networking 2.")
    choice1 = input("\n\t\t\tPlease select your first module: ")

    if (choice1.lower().capitalize() == module1 
    or choice1.lower().capitalize() == module2 
    or choice1.lower().capitalize() == module3 
    or choice1.lower().capitalize() == module4):
      break
    else:
      print("\n\t\t\tPlease enter a valid module.")

  while(True):
    choice2 = input("\n\t\t\tPlease select your second module: ")
    if choice2.lower().capitalize() == choice1.lower().capitalize():
      print("\n\t\t\tYou cannot have the same module twice.")

    elif (choice2.lower().capitalize() == module1 or 
          choice2.lower().capitalize() == module2 or 
          choice2.lower().capitalize() == module3 or 
          choice2.lower().capitalize() == module4):

      sdict[sacc].module1 = choice1.lower().capitalize()
      sdict[sacc].module2 = choice2.lower().capitalize()
      break
  view = input("\n\t\t\tDo you want to view your modules? (Y/N)")

  if view.lower() == "y":
    print("\n\t\t\tYour choices were:\n\t\t\
          ", sdict[sacc].module1, "\n\t\t\t  "\
           , sdict[sacc].module2, sep='')

#VALIDATE USER FUNCTION
def validateuser(vdict):
  while (True):
    try:
      account_number = int(input("\n\t\t\tPlease enter your account number: "))
      if account_number in vdict.keys():
        while (True):
          passwd = input("\n\t\t\tPlease enter your password: ")

          if sha256(passwd.encode('utf-8')).hexdigest() == vdict[account_number].password: #Compares the hash of the entered password to the password of the account number
            return account_number
          else:
            return 0
      else:
        return 0
    except ValueError:
      print("\n\t\t\tPlease enter a number.")


#EDIT USER INFORMATION
def edit_information(eacc, edict):

  while (True):
    print("""\n\t\t\tPlease choose one of the folowing options:
          \n\t\t\t1: Change E-Mail
          \n\t\t\t2: Change Password
          \n\t\t\t3: Change Phone Number
          \n\t\t\tq: Exit
          """) #asks the user what they want to edit

    option = input ("\n\t\t\tWhat would you like to change? ")
    if option.lower()=="q":
      return 0
      
    elif option =="1":
      edict[eacc].email = input("\n\t\t\tWhat do you want to change your email to? ")
      break

    elif option =="2":
      edict[eacc].password = sha256(input("\n\t\t\tWhat do you want to change your password to? ").encode('utf-8')).hexdigest() #Converts the input immediately to SHA256 after being entered
      break

    elif option =="3":
      edict[eacc].contact_num = input("\n\t\t\tWhat do you want to change your phone number to? ")
      break

    else:
        print("\n\t\t\tPlease enter a valid option!")

#REPORT INFORMATION
def report_information(racc, rdict):
    print("\n\t\t\tyour first name is: ", rdict[racc].name,"\n\t\t\t", 
     "\n\t\t\tyour last name is: ", rdict[racc].lastName, "\n\t\t\t",
     "\n\t\t\tyour student id is:", rdict[racc].id, "\n\t\t\t",
     "\n\t\t\tyou have", rdict[racc].points, "points" "\n\t\t\t",
     "\n\t\t\tyour email is: ", rdict[racc].email, "\n\t\t\t",
     "\n\t\t\tyour contact number is: ", rdict[racc].contact_num, "\n\t\t\t",)

#SHOPPING
def shopping(sacc, sdict):
    shopping = True
    printcost =  float(0)
    oldprintcost = float(0)
    foodcost = float(0)
    oldfoodcost = float(0)
    coupon = int(random.randrange(25000))

    while shopping:
        print("""\n\t\t\tPlease choose one of the folowing options:
                1: Pages
                2: Food Portions
                q: Exit
                 """)

        option = input("\n\t\t\tWould you like to print or buy food? ")
        if option =="1":
            while (True):
              try:
                noofpages = int(input("\n\t\t\thow many pages would you like to print? "))
              except ValueError:
                print("\n\t\t\tEnter a valid number.")
              else:
                break

            oldprintcost = printcost

            printcost = float(noofpages) * 1.25
            print("\n\t\t\tIt will cost you", printcost, "points to print these pages")
            print("\n\t\t\tWould you like to purchase", noofpages ,"pages?  Y/N: ")
            confirm = input("\n\t\t\t")

            if confirm.lower() == "y":
              if ( (sdict[sacc].points - printcost) >= 0 ):
                    sdict[sacc].points -= printcost
                    print("\n\t\t\t", printcost, "has been deducted from your account ", sdict[sacc].points)
              else:
                print("\n\t\t\tInsufficient Funds.")
                printcost = oldprintcost

            elif confirm.lower() =="n":
                    print("\n\t\t\tNo points have been deducted from your account.")

            else: 
                print("\n\t\t\tPlease enter a valid option.")


        elif option =="2":
            while (True):
              try:
                nooffoodportion = int(input("\n\t\t\tHow many food portions would you like? "))
              except ValueError:
                print("\n\t\t\tEnter a valid number.")
              else:
                break              
            
            oldfoodcost = foodcost

            foodcost = float(nooffoodportion) * 7.5
            print("\n\t\t\tIt will cost you", foodcost, "points for these portions")
            print("\n\t\t\tWould you like to purchase", nooffoodportion ,"portions?  Y/N: ")
            confirm = input("\n\t\t\t")

            if confirm.lower() == "y":

              if ( (sdict[sacc].points - foodcost) >= 0 ):
                    sdict[sacc].points -= foodcost
                    print("\n\t\t\t", foodcost, "has been deducted from your account ", sdict[sacc].points)
              else:
                print("\n\t\t\tInsufficient Funds.")
                foodcost = oldfoodcost

            elif confirm.lower() =="n":
                    print("\n\t\t\tNo points have been deducted from your account")

            else: 
                 print("\n\t\t\tPlease enter a valid option")

        elif option.lower() == "q":
         shopping = False
         print("\n\t\t\tTotal amount of points spent:",foodcost + printcost,"remaining points:", sdict[sacc].points)
         
         if(foodcost + printcost > 0):
            print("\n\t\t\tYour coupon is:",coupon)

        else: 
           print("\n\t\t\tPlease enter a valid option.")



#MAIN BODY
student_dict = {}
temp_list = list()
# Open the file.
try:
    with open("new.csv", "r") as r:
        reader=csv.reader(r)
        temp_list = list(reader)

        for row in temp_list:
          object = StudentAccount(
                                  name= row[0], 
                                  lastName = row[1], 
                                  id = int(row[2]), 
                                  points = float(row[3]), 
                                  email = row[4], 
                                  contact_num= row[5],
                                  password = row[6],
                                  module1 = row[7],
                                  module2 = row[8]
                                  )                        
          student_dict[int(row[2])] = object

        temp_list.clear() #Clear temporary list to free up memory space
except IOError:
    f = open("new.csv", "x") #Creates CSV file.




print("\n\t\t\t ***Welcome to the Student Registration program!***")
while (True):

  if len(student_dict) == 10000: #Disables Student Registration if there are 10000 dictionary values.
    print("\n\t\t\t No new Student ID's are available. Student Registration is disabled")

  print("""\n\t\t\tPlease choose one of the folowing options:
           1: Register Student
           2: Select Modules
           3: Top-up Account
           4: Shop
           5: Check Balance
           6: Edit Information
           7: Report Student
           q: Exit""")
    
  option = input("\n\t\t\tYour selected option: ")  

  if option.lower()=="q":
    break

# REGISTER STUDENT OPTION
  elif option =="1":
    if len(student_dict) == 10000:
      print("Student ID registration has been disabled.")
    else:
      registeruser(student_dict)


#MODULE SELECTION OPTION
  elif option =="2":
    accnum = validateuser(student_dict)
    if accnum != 0:
      select_module(accnum, student_dict)
    else:
      print("\n\t\t\tInvalid user details were entered, please retry!") 


#TOP UP OPTION
  elif option =="3":
    accnum = validateuser(student_dict)

    if accnum != 0:
      topup_prompt(accnum, student_dict)    
    else:
      print("\n\t\t\tInvalid user details were entered, please retry!")
    
# SHOP OPTION
  elif option =="4":
    accnum = validateuser(student_dict)

    if accnum != 0:
      shopping(accnum, student_dict)    
    else:
      print("\n\t\t\tInvalid user details were entered, please retry!")

#CHECK BALANCE OPTION
  elif option =="5":
    accnum = validateuser(student_dict)
    if accnum != 0:
          student_dict[accnum].print_points()
    else:
      print("\n\t\t\tInvalid user details were entered, please retry!")

#EDIT INFORMATION OPTION
  elif option =="6":
      accnum = validateuser(student_dict)
      if accnum != 0:
        edit_information(accnum, student_dict)
      else:
        print("\n\t\t\tInvalid user details were entered, please retry!")

#REPORT INFORMATION OPTION
  elif option =="7":
     accnum = validateuser(student_dict)
     if accnum != 0:
       report_information(accnum, student_dict)  

  else:
    print("\n\t\t\tPlease choose a valid option!")

#EXPORT TO CSV FROM DICTIONARY
while (True):
  try:
      filename = 'new.csv'
      with open(filename, 'w', newline='') as file:
          writer = csv.writer(file)
          for stud_id in student_dict:
              writer.writerow(
                            [student_dict[stud_id].name, 
                             student_dict[stud_id].lastName, 
                             student_dict[stud_id].id, 
                             student_dict[stud_id].points, 
                             student_dict[stud_id].email, 
                             student_dict[stud_id].contact_num, 
                             student_dict[stud_id].password,
                             student_dict[stud_id].module1,
                             student_dict[stud_id].module2]
                             )

#Prints the location of where the CSV file is located, with proper formatting depending on the platform.
      if platform.system() == "Windows":
        print("\n\t\t\tFile successfully written to: ", os.getcwd(), "\\", filename, sep='')
      else:
        print("\n\t\t\tFile successfully written to: ", os.getcwd(), "/", filename, sep='')
          
      input("Press enter to terminate the program.")
      break
    
  except PermissionError:
      print("\n\t\t\tAn error occured, please ensure the file is not in use.")
      input("\n\t\t\tPress enter to try again.")