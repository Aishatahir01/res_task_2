# CHALLENGE 1:
print("Welcome to Resonance Committee")

# CHALLENGE 2:
your_name="aisha"
print(f"Hello, {your_name}! Ready to code?")

# CHALLENGE 3:
name=input("Enter your name")
language=input("Enter your favorite programming language")
print(f"{name} loves {language} That's awesome")

# CHALLENGE 4,5,6:
members=["ali","ahmed","omer","karam","khalid"]
print(members[0],"\n",members[4])
for member in members:
 print(f"Welcome to the team, {member}")
answer= input("Do you want to join the committee?(yes or no)")
if answer=="yes":
 new_member=input("Enter your name to join:")
members.append(new_member) 
print(members)

# CHALLENGE 7:
def check_eligibility(age):
    if age>=16:
        print("You can join")
    elif age<16:
        print("Sorry, minimum age is 16")   
check_eligibility(18)        
 
# CHALLENGE 8:
def count_members(member_list):
    count=len(member_list)
    if count<5:
        print("Small team")
    elif 5<=count<=10:
        print("Medium team")  
    else :
         print("Large team") 
    return count      

# CHALLENGE 9:
authorized_usernames=["admin", "alice", "bob"]
name=input("Enter your namr:")
if name in authorized_usernames:
 print(f"Access granted,{name}")
 if name=="admin":
  print("You have special privileges")
else :
 print("Access denied")
