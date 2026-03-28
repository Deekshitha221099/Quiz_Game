print("Welcome to my Quiz Game! :)")
#print function prints output/something on the screen as result
#we put something in double quotations, the value we typically put is string is anything encapsulated in double or single quotes
#input asks the user to type something on the console, inside the input is the prompt is kind of what appears before the user can start typing.
#example: prompt- "Name: ", the text we typed inside the input will be stored in the variable if input is assigned to a variable
playing = input("Do you want to play Quiz? ")
#Added space after question mark for the user's input to not get combined with the prompt
#print(playing) value stored in playing will be printed out in this case yes or no
#if statement allows us to conditionally check or compare values together and see if somethingis true or false
if playing.lower() != "yes":
    quit()
# if we use capital YES instead of yes, the statement will exists the loop
#In this case to run the loop if the statement is capital or lower we will use .lower() function in python
#.lower() function takes whatever we typed in and completely makes it to lowercase or we can use .upper() function which makes the input in upper characters.
#the quit function in python immediately terminate the program
#if statement checks the condition and if the input is anything other than yes it will terminate the program
#if user typed is not equal to yes this condition evaluates to a boolean which is known as 'true' and whatever is indented after it will be run
#indented is 4 spaces recommended to run tab.
print("Okay! Let's play :)")
#if the condition is false it doesn't prints the above statement at output
score = 0
# we create the score variable to track the score, everytime the user give the correct answer the score will be incremented.
answer = input("What does CPU stands for? ")
if answer.lower() == "central processing unit":
    print("Correct :)")
    score += 1
#if the user inputs the answer with capital at any place or even single missed single char the answer will be marked as incorrect
else:
    print("Incorrect :(")
#if condition is false then else statement will be evaluated.
#we  add as many print statements we want inside the else block, all will be printed out.
#it is fine to use answer variable for our next question
answer = input("What does GPU stands for? ")
if answer.lower() == "graphics processing unit":
    print("Correct :)")
    score += 1
else:
#if there is colon in the statement, the next statement should be indented.
    print("Incorrect :(")

answer = input("What does PSU stands for? ")
if answer.lower() == "power supply unit":
    print("Correct :)")
    score += 1
else:
    print("Incorrect :(")

answer = input("What does RAM stands for? ")
if answer.lower() == "random access memory":
    print("Correct :)")
    score += 1
else:
    print("Incorrect :(")
#else statement should come only after else statement
#or we can use .lower() function beside the input, so that it converts what ever we type in input statemnt to lower
#answer = input("What does RAM stands for? ").lower()
print("You got " +str(score) +" questions correct!")
#Concatenating strings with "+", score is an integer, so to make sense we will convert int to string using str function to add it to other strings
#to get percentage for the correct answers we will divide the score by 4 and multiply by 100, we added paranthesis to be extra carefull
#eventhough the division will be done before the multiplication in python
print("You got " +str((score/4) * 100) +"%!")
#note: if we change the question, we have the change the no. of questions in the above prompt
