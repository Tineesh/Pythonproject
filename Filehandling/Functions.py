def liftfloor(currentfloor,targetfloor):
    if currentfloor < targetfloor:
        print(f"Rigt now in {currentfloor} moving to {targetfloor}")
        for i in range(targetfloor):
          currentfloor += 1
          
          if currentfloor < targetfloor:
            print(f"Lift has reached to {currentfloor} floor")
          elif currentfloor == targetfloor:
            print(f"Reached the {targetfloor} floor")
    
     
        
    elif currentfloor > targetfloor:
        print(f"Rigt now in {currentfloor} moving to {targetfloor}")
        n=currentfloor - targetfloor
        for i in range(n):
            if currentfloor > targetfloor:
                currentfloor -= 1
                print(f"Lift has reached to {currentfloor} floor")
            elif curentfloor == targetfloor:
                print(f"Reached the {targetfloor} floor")
        

                


    elif currentfloor == targetfloor:
        print("currently u r in that floor")
    else:
        print("you have enterd x button , Please click the valid button")

currentfloor = 5
targetfloor = int(input("enter the number"))

liftfloor(currentfloor,targetfloor)