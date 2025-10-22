q1 = ["question","option a","option b", "option c", "option d", "a"]
q2 = ["question","option a","option b", "option c", "option d", "a"]
q3 = ["question","option a","option b", "option c", "option d", "a"]
q4 = ["question","option a","option b", "option c", "option d", "a"]
q5 = ["question","option a","option b", "option c", "option d", "a"]
q6 = ["question","option a","option b", "option c", "option d", "a"]
q7 = ["question","option a","option b", "option c", "option d", "a"]
q8 = ["question","option a","option b", "option c", "option d", "a"]
x = [q1,q2,q3,q4,q5,q6,q7,q8]
prize = 10000 #contains prize money value. this is the initial value
infactor = 10 #factor by which prize money increases upon a successful answer
defactor = 0.1 #factor to which prize money decreases upon an incorrect answer 
cont = 0 #determines whether to display next question, display same question or end the game

def question(a):
    '''This function takes a list input (from q1-qn) and displays the question and options which have been formatted into the list.
Then it takes the option selected input from the used and determines if the option is true or not, deriving from the list.
Upon determining whether inputed option is correct or not, it increases or decreases the prize money and updates the 'cont' variable.'''
    global prize
    global infactor
    global defactor
    global cont
    print(a[0])
    print(a[1])
    print(a[2])
    print(a[3])
    print(a[4])
    answer = input("Please choose and enter the correct option: ")
    if answer not in ["a","b","c","d"]:
        print ("Input in invalid. Please try again.")
        cont = -1
    elif answer == a[5]:
        prize *= infactor
        print (f"You have answered correctly. Your prize money has increased to {prize}")
        cont = 1
    else:
        prize *= defactor
        print("You answered incorrectly. Your prize money has been decreased by 90%")
        cont = 0

end = 0 #determines the end message as per reason for ending game
i = 0 #processes questions, refers to the question number
while i in range (0,len(x)):
    question(x[i])
    if cont == 1:
        i = i+1 #move onto the next question
        cont1 = input("Would you like to risk 90% of your earnings for a chance to multiply it by 5 (y/n)?\n")
        if cont1 == "y":
            end = 1
            continue
        else:
            end = 2
            break
    elif cont == -1:
        print("Please enter a valid input.")
    else:
        end = 0
        break
if end == 1:
    print("Congratulations! You have answered all questions correctly!")
elif end == 2:
    print("You have chosen to end the game.")
else:
    print("Unfortunately, the game ends since you answered incorrectly.")
print(f"You walk away with {prize} Rupees.")
