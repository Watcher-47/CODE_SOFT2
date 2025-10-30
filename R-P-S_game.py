#WAP TO CREATE ROCK PAPER SCISSOR GAME :
import random as r


     
def match(opt):
    score_user=0
    score_com=0
    flag=True
    while(flag):
        if opt== 1:
            n=1
            try:
                while (n!=4):
                            print("ROUND",n)
                            ch=input("ENTER YOUR CHOICE:::")
                            user=choice[ch.upper()]
                            com=choice[key[r.randint(0,2)]]
                            x,y= user,com
                            
                            if  x == y :
                                print("computer choose :",y,"user choose",x)
                                print("Tie both choose same :")
                                continue
                        
                            if (x=="\U0001FAA8" and y=="\U0001F4C4") or (x== "\U0001F4C4" and y=="\u2702" ) or( x=="\u2702" and y=="\U0001FAA8") :
                            
                                print("computer choose :",y,"user choose",x)
                                print(y,"wins computer")
                                score_com +=1
                            elif x=="\U0001F4C4" and y=="\U0001FAA8" or (x== "\u2702" and y=="\U0001F4C4" ) or( x=="\U0001FAA8" and y=="\u2702") :
                                print("computer choose :",y,"user choose",x)
                                print(x,"wins user")
                                score_user +=1
                            print("SCORE->> USER :",score_user,"  COMPUTER::",score_com)
                            n+=1
            except Exception as e:
                 print("Invalid choice ",e) 
            if score_com > score_user:
                print("FINAL WINNER IS \n computer 🏆🏆::",score_com)
                flag=False

            else:
                print("FINAL WINNER IS \n User  🏆🏆::",score_user)
                flag=False

        if opt== 2: 

            n=1
            try:
                while (n!=4):
                            print("ROUND",n)
                            us_1=input("ENTER YOUR CHOICE USER 1:::")
                            us_2=input("ENTER YOUR CHOICE USER 2:::")

                            user_1=choice[us_1.upper()]
                            user_2=choice[us_2.upper()]
                            x,y= user_1,user_2
                            
                            if  x == y :
                                print("computer choose :",y,"user choose",x)
                                print("Tie both choose same :")
                                continue
                        
                            if (x=="\U0001FAA8" and y=="\U0001F4C4") or (x== "\U0001F4C4" and y=="\u2702" ) or( x=="\u2702" and y=="\U0001FAA8") :
                            
                                print("computer choose :",y,"user choose",x)
                                print(y,"wins user_2")
                                score_com +=1
                            elif x=="\U0001F4C4" and y=="\U0001FAA8" or (x== "\u2702" and y=="\U0001F4C4" ) or( x=="\U0001FAA8" and y=="\u2702") :
                                print("computer choose :",y,"user choose",x)
                                print(x,"wins user_1")
                                score_user +=1
                            print("SCORE->> USER_1 :",score_user,"  user_2::",score_com)
                            n+=1
            except Exception as e:
                print("Invalid choice ",e)    
            if score_com > score_user:
                print("FINAL WINNER IS \n user_2  🏆🏆::",score_com)
                flag=False

            else:
                print("FINAL WINNER IS \n User_1  🏆🏆 ::",score_user)
                flag=False        

    if flag == False:
         print("game is over ##")             
                 
                 


choice={"ROCK":"\U0001FAA8","PAPER":"\U0001F4C4","SCISSOR":"\u2702" }# use unicode of rock paper and scisssor for emoji:
key=list(choice.keys())
print("🎮 ROCK PAPER SCISSORS 🎮")
print("Enter 1 → Player vs Computer")
print("Enter 2 → Player vs Player")
print("Enter 0 → Quit")
opt=int(input("Enter Option::"))


if(opt!=0):
    print(" *:: MATCH OF 3 Rounds::*")
    print(" YOU GOT THREE CHOICE: ROCK : PAPER : SCISSOR : ")
    match(opt)

elif opt== 0:
    print("YOU HAVE QUIT THE GAME::") 