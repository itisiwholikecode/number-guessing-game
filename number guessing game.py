import random 
choice = input("do you want to guess the number or generate random number?\n1.guess \n2.generate \n")
if choice == "1" :
    print("this is a number guessing game")
    print("you will have a max of 2 hint to guess the number")
    range_guess = input("select the range of number, ex:1-10:\n")

    start_guess,end_guess = range_guess.split("-")
    start_guess = int(start_guess)
    end_guess = int(end_guess)

    guess_num = random.randint(start_guess,end_guess)

    if guess_num % 2 == 0 :
      print("the first hint is:\n it is an even number")
    else :
      print("the first hint is:\n it is an odd number")
    
    player_answer = int(input("your answer:"))

    if player_answer == guess_num :
       print("congrats!!")
       quit()

    if guess_num <= 1 :
       print("second hint is:\n not a prime number ")

    else:
       for i in range (2,int(guess_num**0.5)+1) :
          if guess_num % i == 0 :
             print("second hint is:\n not a prime number")
             break
          
       else:
          print("second hint is:\n it is a prime number")

       player_answer_last = int(input("your answer:"))

       if player_answer_last == guess_num :
          print("Congratss!!")
         
       else:
          print("sorry, the correct number is:",guess_num)

else : 
    choice_generate = input("want the number with decimal place or not?\n 1.yes \n 2.no \n")
    if choice_generate == "1" :
       range_generate = input("select the range of number,ex:1-10:\n")
       start,end = range_generate.split("-")
       start = float(start)
       end = float(end)
       num = random.uniform(start,end)
       print(num)
    else:
       range_generate = input("select the range of number,ex:1-10:\n")
       start,end = range_generate.split("-")
       start = int(start)
       end = int(end)
       num = random.randint(start,end)

       print(num)

     

    

