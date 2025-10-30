# wap to create calculator which task 2 input at a time from user operation like(+,-,*,/):
def  operation(x,num_1,num_2 ):
    try:
        if x =="+":
            r= num_1 + num_2
            print("RESULT:",r)
        

        elif x =="-":
            r= num_1 - num_2
            print("RESULT:",r)
        
        elif x =="*":
            r= num_1 * num_2
            print("RESULT:",r) 
            
        elif x =="/":
            r= num_1 / num_2
            print("RESULT:",r)
        else:
            print("invalid operator ::")
            return False
    except ZeroDivisionError:
        print("divison with zero is not allowed::")
        return False
        
    return r

print("OPERATION menu:")
print("** Enter new for  calculating new no.:: ")
print("** Enter P for proceed /continue operation with result::")
print("** Enter exit to stop further oprations:")
print(" Enter Plus(+) for addition:")
print(" Enter Minus(-) for subtraction:")
print(" Enter Asterisk(*) for multiplication:")
print(" Enter Forward slash (/) for divison:")

result=[0] # store value in case of proceed 

ch=0
while(ch>=0):
    y=input("Enter  choose new / p/ exit ::")
    if y.lower()=="exit" :
        print("task end::")
        break
    
    if y.lower()=="new" : 
        result.clear()
        result.append(0)
        x=input("Enter operator:: ")
        num_1=float(input("enter the first number:"))
        num_2=float(input("enter the second number:"))
        r=operation(x,num_1,num_2)
        if r != False:
            result.append(r)          
      
    elif y.lower()=="p":
        x=input("Enter operator:: ")
        
        if result[-1] == 0 and (x == "*" or x=="/"):
            result[-1]=1
            print("result current value is:",result[-1])
            z=float(input("Enter the number:"))
            r=operation(x,result[-1],z)

        else:
            print("result current value is:",result[-1])
            z=float(input("Enter the number:"))
            r=operation(x,result[-1],z)

        if r != False:
            result.append(r)    
        
    
    else:
        print("invalid choose! enter p or new or exit")
    
    ch+=1

     
                
