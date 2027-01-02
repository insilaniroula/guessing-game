print("*" * 45)
print("LIFE VAULT".center(40))
print("YOUR PERSONAL LIFE TRACKER".center(40))
print("*" * 45)
print("Welcome!track your life.Achieve your goals.".center(40))

print("[1] study tracker")
print("[2] Deadline Manager")
print("[3] Goal Tracker")
print("[4] Achievement Tracker") 
print("[5] Daily Journal")
print("[6] Porgress Report")
print("[7] Exit")

choice = input("enter your choice:")


if choice == "1":
    print("📖welcome to Study Tracker!".center(40))
    Subject = input("enter a subject name:")
    target = float(input("enter your target hours:"))
    while target <= 0:
        print("Invalid target hours! Please enter a positive number.")
        target = float(input("enter your target hours:"))

    completed =float( input("enter completed hour:"))
    while completed < 0 or completed > target:
         print("Invalid completed hours! please enter a number between the targete hours,")
         completed = float(input("enter completed hour:"))
    Remaining = target - completed
    print("Remaining hours:",Remaining)

    Progress = (completed / target)*100 
    print("Progress:",round(Progress, 2),"%")
    if Progress == 100:
        print("🎉Congratulations! target achieved.")
    elif Progress >= 75:
        print("👏Great progress! keep Going.")
    else:
        print("💪keep going! you can do it.")

    print("\n------------STUDY SUMMARY-------------")
    print("Subject:",Subject)
    print("Target hours:",target)
    print("Completed hours:",completed)
    print("Remaining hours:",Remaining)
    print("Progress:",round(Progress, 2),"%")

elif choice == "2":
    print("⌛ Well come to Deadline Manager!")
    Taskname = input("Enter a task name:")
    print("Choose a category:")
    print("1.Coding")
    print("2.Education")
    print("3.Personal")
    print("4.Work")
    print("5.Other")
    select = input("Select a category(1-5):")
    while select not in ["1", "2", "3", "4", "5"]:
        print("Invalid category! Please enter a number between 1 and 5.")
        select = input("Select a category(1-5):")
    if select == "1":
        Category = "Coding"
    elif select == "2":
        Category = "Education"
    elif select == "3":
        Category = "Personal"
    elif select == "4":
        Category = "Work"
    elif select == "5":
        Category = "Other"
    else:
        print("Invalid category!")
   
    
    Description = input("Enter a description:")
    print(Description)
   
        print("choose a deadline:")
        print("1.Today")
        print("2.Tomorrow")
        print("3.Custom date")

        Deadlinedate = input("select deadline (1-3):")

    while Deadlinedate not in["1", "2", "3"]:
        print("Invalid deadline date! Please enter a valid date.")
        Deadlinedate = input("select deadline (1-3):")

       
    if Deadlinedate == "1":
            print("today")
    elif Deadlinedate == "2":
            print("tomorrow")
    elif Deadlinedate == "3":
        Deadlinedate = input("enter a deadlinedate date(YYYY-MM-DD):")
        print("Deadlinedate:", Deadlinedate)
             
    Priority = input("enter task priority (HIGH/MEDIUM/LOW):").upper()
    while Priority not in ["HIGH", "MEDIUM", "LOW"]:
        print("Invalid priority! Please enter HIGH, MEDIUM, or LOW.")
        Priority = input("enter task priority (HIGH/MEDIUM/LOW):").upper()
    if Priority == "HIGH":
        print("🔥URGENT! Get it done Now")
    elif Priority == "MEDIUM":
        print("⚡keep going!Don't miss the deadline.")
    elif Priority == "LOW":
        print("🌴No rush! Complete it when you can.")

    print("PENDING")
    print("IN PROGRESS")
    print("COMPLETED")
    status = input("enter task status (PENDING/IN PROGRESS/COMPLETED):").upper()
    while status not in ["PENDING", "IN PROGRESS", "COMPLETED"]:
        print("Invalid status! Please enter PENDING, IN PROGRESS, or COMPLETED.")
        status = input("enter task status (PENDING/IN PROGRESS/COMPLETED):").upper()

    if status == "PENDING":
        print("⏳Task is pending. Start working on it.")
    elif status == "IN PROGRESS":
        print("🚀Task is in progress. Keep up the good work.")
    elif status == "COMPLETED":
        print("🎉Task is completed. Well done!")

    print("\n-------------TASK SUMMARY-------------")
    print("Task:", Taskname)
    print("Category:", Category)
    print("Description:",Description)
    print("Deadline:",Deadlinedate)
    print("Priority:",Priority)
    print("Status:Pending")

elif choice == "3":
        print("Dream Builder")


elif choice == "4":
        print("Achievement Tracker")

elif choice == "5":
        print("Daily Journal")

elif choice == "6":
        print("Progress Report")

elif choice == "7":
        print("close Today's Journey")

else:
    print(" Invalid Choice! Please try again.")




