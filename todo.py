def task():
    tasks=[]
    print("-----WELCOME TO TODO LIST-----")
    num=int(input("enter the number of tasks="))
    for i in range(1,num+1):
        new_task=input(f"Enter the tasks{i}=")
        tasks.append(new_task)
    print(f"Your todo list is {tasks}")    

    
    while True:
        choice=input("\n1.Add\n2.Update\n3.Delete\n4.View\n5.Stop/Exit//n ")
        # print("choose from above option wnat u want to do")
        if choice=="1":
            add=input("enter the task u want to add=")
            tasks.append(add)
            print(f"your task {add} is added successfully")
            # print(f"after adding new task {tasks} ")
        
        
        elif choice=="2":
            update_val=input("enter the task u want to update=")    
            if update_val in tasks:
                up=input("Enter the new task=")
                ind=tasks.index(update_val)
                tasks[ind]=up
                
                print(f"Your updated task is {up}")
                
                # print(f"after updating new task {tasks}")
        
        elif choice=="3":
            del_val=input("enter the task u want to delete=")        
            if del_val in tasks:
                ind=tasks.index(del_val)
                del tasks[ind]
                print(f"you deleted {del_val} task ")
                # print(f"after deleting your new todo list is {tasks}")
                
        elif choice=="4":
            print(f"Total tasks is {tasks}")  
                  
        elif choice=="5":
            print("closing the todo list successfully")    

        else:
            print("invalid input")

                

    

if __name__=="__main__":
    task()