print("welcome to my calculater program")
try:
    print("we have the following operations: ")
    print("addititon")
    print("subtraction")
    print("multiplication")
    print("division")
    choice=input("Please enter one of the operations to use.")
    def one(choice):
        choice=input("Please enter one of the operations to use.")
        return choice
except ValueError:
    print("This is an invalid input")
if choice=="addition":
    try:
        num1=int(input("Enter the first number: "))
        num2=int(input("Enter the second number: "))
        add=num1+num2
        print(add)
    except ValueError:
        print("Those are invalid numbers")
    except:
            print("please enter a valid input")
if choice=="subtraction":
        try:
            numa=int(input("Enter the first number: "))
            numb=int(input("Enter the second number: "))
            sub=numa-numb
            print(sub)
        except ValueError:
            print("Those are invalid numbers")
        except:
            print("please enter a valid input")
if choice=="multiplication":
            try:
                numc=int(input("Enter the first number: "))
                numd=int(input("Enter the second number: "))
                mul=numc*numd
                print(mul)
            except ValueError:
                print("Those are invalid numbers")
            except:
                print("please enter a valid input")
if choice=="division":
            try:
                nume=int(input("Enter the first number: "))
                numf=int(input("Enter the second number: "))
                div=nume/numf
                print(div)
            except ValueError:
                print("Those are invalid numbers")
            except ZeroDivisionError:
                print("You cannot divide zero by zero")
            except:
                print("please enter a valid input")
    
    

