# ==========================================
# Lamar, Andrew .
# INTERACTIVE LEARNING SYSTEM
# ITCS102 FINAL PROJECT
# ==========================================


#OPENING MENU
#LIST OF TOPICS AND ACTIVITIES
while True:

    print("\n======================================")
    print("======================================")
    print("1. Print Statements\n2. Variables and Data Types\n3. User Input\n4. Operators\n5. Conditional Statements\n6. Loops\n7. Lists\n8. Activities\n9. Code Challenges\n10. Exit")
    print("======================================")

    choice = input("Choose a topic: ")

    # ======================================
    # 1. PRINT STATEMENTS
    #START OF PRINT STATEMENTS MENU
    # ======================================

    if choice == "1":

        while True:
            print("\n===== PRINT STATEMENTS =====")
            print("1. Description and Instructions\n2. Examples\n3. Practice\n4. Back to Main Menu")

            sub = input("Choose: ")

            if sub == "1":
                print("\nDESCRIPTION:")
                print("The print() statement is used to display")
                print("text, numbers, and other information")
                print("on the screen.")

                print("\nHOW TO DO IT:")
                print('Use print() and put your message')
                print('inside quotation marks.')

                print('\nSyntax: print("message")')

            elif sub == "2":
                print("\nEXAMPLE FROM GITHUB:")
                print('andrew = "\\"kamote sa lupa.\\"')
                print('ang pogi mo"')
                print("print(andrew)")

                print("\nOUTPUT:")
                print('"kamote sa lupa." ang pogi mo')
                print("=======================================")
                print("lamar github account link: ")
                print("https://github.com/tilapiadestroyerr/ITCS102-Codes-Repository")

            elif sub == "3":
                print("\nPRACTICE TAYM!")
                print('Write the message: "Hello, Python!"')

                answer = input("Enter your answer: ")

                if answer.replace(" ", "") == 'print("Hello,Python!")' or answer.replace(" ", "") == "print('Hello,Python!')":
                    print("CORRECT! hacker ka na!")
                else:
                    print("mali haha! ulitin mo.")
                    print('Correct answer: print("Hello, Python!")')

            elif sub == "4":
                break

            else:
                print("Invalid choice!")

    # ======================================
    # 2. VARIABLES AND DATA TYPES
    #START OF VARIABLES AND DATA TYPES MENU
    # ======================================

    elif choice == "2":

        while True:
            print("\n===== VARIABLES AND DATA TYPES =====")
            print("1. Description and Instructions")
            print("2. Examples")
            print("3. Practice")
            print("4. Back to Main Menu")

            sub = input("Choose: ")

            if sub == "1":
                print("\nDESCRIPTION:")
                print("Variables are used to store information")
                print("or data in a program.")

                print("\nDATA TYPES:")
                print("Integer - Whole numbers")
                print("Float - Decimal numbers")
                print("String - Text")
                print("Boolean - True or False")

                print("\nHOW TO DO IT:")
                print("Write a variable name, use an equal sign,")
                print("and assign a value.")

                print("\nExample: age = 18")

            elif sub == "2":
                print("\nEXAMPLE FROM GITHUB:")

                print("male = 18")
                print("myHeight = 150.2")
                print('myName = "andrew"')
                print("isInlove = True")

                print("\nOUTPUT:")
                print("Hi, my name is andrew")

            elif sub == "3":
                print("\nPRACTICE TAYM!")
                print("What data type is kamay?")
                print("1. Integer")
                print("2. Float")
                print("3. String")
                print("4. Boolean")

                answer = input("Your answer: ")

                if answer == "1":
                    print("CORRECT! 25 is an String.")
                else:
                    print("INCORRECT. The answer is String.")

            elif sub == "4":
                break

            else:
                print("Invalid choice!")

    # ======================================
    # 3. USER INPUT
    #START OF USER INPUT MENU
    # ======================================

    elif choice == "3":

        while True:
            print("\n===== USER INPUT =====")
            print("1. Description and Instructions")
            print("2. Examples")
            print("3. Practice")
            print("4. Back to Main Menu")

            sub = input("Choose: ")

            if sub == "1":
                print("\nDESCRIPTION:")
                print("The input() statement allows users")
                print("to enter information into a program.")

                print("\nHOW TO DO IT:")
                print("Use input() to ask the user for information.")

                print('\nExample: name = input("Enter your name: ")')

            elif sub == "2":
                print("\nEXAMPLE FROM YOUR ACTIVITY 6:")

                print('name = input("What is your name? ")')
                print('print("Hi,", name, ", how was your day?")')

                print("\nTRY THE EXAMPLE:")

                name = input("What is your name? ")
                print("Hi,", name, ", kumusta ka?")

            elif sub == "3":
                print("\nPRACTICE TAYM!")
                print("Enter your favorite color.")

                answer = input("Your favorite color: ")

                print("Your favorite color is", answer)
                print("GOOD JOB! You successfully used input().")

            elif sub == "4":
                break

            else:
                print("Invalid choice!")

    # ======================================
    # 4. OPERATORS
    #START OF OPERATORS MENU
    # ======================================

    elif choice == "4":

        while True:
            print("\n===== OPERATORS =====")
            print("1. Description and Instructions")
            print("2. Examples")
            print("3. Practice")
            print("4. Back to Main Menu")

            sub = input("Choose: ")

            if sub == "1":
                print("\nDESCRIPTION:")
                print("Operators are symbols used to perform")
                print("mathematical operations and comparisons.")

                print("\nARITHMETIC OPERATORS:")
                print("+ Addition")
                print("- Subtraction")
                print("* Multiplication")
                print("/ Division")
                print("// Floor Division")
                print("** Exponentiation")
                print("% Modulus")

                print("\nRELATIONAL OPERATORS:")
                print("> Greater than")
                print("< Less than")
                print(">= Greater than or equal")
                print("<= Less than or equal")
                print("== Equal")
                print("!= Not equal")

                print("\nLOGICAL OPERATORS:")
                print("and, or, not")

            elif sub == "2":
                print("\nEXAMPLE FROM YOUR ACTIVITY 5:")

                print("a = 34")
                print("b = 35")
                print("sum = a + b")
                print("diff = a - b")
                print("product = a * b")
                print("quotient = a / b")

                print("\nOUTPUT:")
                print("The sum is:", 34 + 35)
                print("The difference is:", 34 - 35)
                print("The product is:", 34 * 35)
                print("The quotient is:", 34 / 35)

                print("\nEXAMPLE FROM ACTIVITY 10:")
                print("a = 27")
                print("b = 5")
                print("print(a > b or 26 < a)")

                print("OUTPUT:")
                print(27 > 5 or 26 < 27)

            elif sub == "3":
                print("\nPRACTICE TAYM!")
                print("What is the result of 15 % 4?")

                answer = input("Your answer: ")

                if answer == "3":
                    print("CORRECT! The remainder is 3.")
                else:
                    print("INCORRECT. The correct answer is 3.")

            elif sub == "4":
                break

            else:
                print("Invalid choice!")

    # ======================================
    # 5. CONDITIONAL STATEMENTS
    #START OF CONDITIONAL STATEMENTS MENU
    # ======================================

    elif choice == "5":

        while True:
            print("\n===== CONDITIONAL STATEMENTS =====")
            print("1. Description and Instructions")
            print("2. Examples")
            print("3. Practice")
            print("4. Back to Main Menu")

            sub = input("Choose: ")

            if sub == "1":
                print("\nDESCRIPTION:")
                print("Conditional statements allow a program")
                print("to make decisions based on conditions.")

                print("\nHOW TO DO IT:")
                print("if - checks the first condition")
                print("elif - checks another condition")
                print("else - runs when previous conditions are false")

                print("\nRemember to use a colon (:)")
                print("and indentation inside each condition.")

            elif sub == "2":
                print("\nEXAMPLE FROM YOUR ACTIVITY 13:")

                print("age = 18")
                print("if age >= 1 and age <= 5:")
                print('    print("INFANT")')
                print("elif age >= 13 and age <= 19:")
                print('    print("TEENAGER")')
                print("else:")
                print('    print("OTHER AGE GROUP")')

                print("\nOUTPUT:")
                age = 18

                if age >= 1 and age <= 5:
                    print("INFANT")
                elif age >= 13 and age <= 19:
                    print("TEENAGER")
                else:
                    print("OTHER AGE GROUP")

            elif sub == "3":
                print("\nPRACTICE TIME!")
                age = int(input("Enter your age: "))

                if age >= 18:
                    print("You are an adult.")
                else:
                    print("You are a minor.")

            elif sub == "4":
                break

            else:
                print("Invalid choice!")

    # ======================================
    # 6. LOOPS
    #START OF LOOPS MENU
    # ======================================

    elif choice == "6":

        while True:
            print("\n===== LOOPS =====")
            print("1. Description and Instructions")
            print("2. Examples")
            print("3. Practice")
            print("4. Back to Main Menu")

            sub = input("Choose: ")

            if sub == "1":
                print("\nDESCRIPTION:")
                print("Loops are used to repeat a block of code")
                print("multiple times.")

                print("\nTYPES OF LOOPS:")
                print("For Loop - Repeats code using a sequence")
                print("While Loop - Repeats while a condition is True")
                print("Nested Loop - A loop inside another loop")

                print("\nOTHER LOOP STATEMENTS:")
                print("break - Stops the loop")
                print("continue - Skips to the next iteration")

            elif sub == "2":
                print("\nEXAMPLE FROM YOUR ACTIVITY 17:")

                print("for dog in range(1,11,1):")
                print('    print(dog, end=" >.< ")')

                print("\nOUTPUT:")
                for dog in range(1, 11, 1):
                    print(dog, end=" >.< ")

                print("\n\nEXAMPLE FROM YOUR ACTIVITY 19:")

                print("for cat in range(1,5):")
                print("    for ako in range(1, angsaet + 1):")
                print('        print("*", end=" ")')
                print("    print()")

                print("\nOUTPUT:")
                for cat in range(1, 5):
                    for ako in range(1, cat + 1):
                        print("*", end=" ")
                    print()

            elif sub == "3":
                print("\nPRACTICE TAYM!")
                print("What loop is used when you want to")
                print("repeat code using range()?")

                print("1. For loop")
                print("2. While loop")

                answer = input("Your answer: ")

                if answer == "1":
                    print("CORRECT! A for loop uses range().")
                else:
                    print("INCORRECT. The answer is For Loop.")

            elif sub == "4":
                break

            else:
                print("Invalid choice!")

    # ======================================
    # 7. LISTS
    #START OF LISTS MENU
    # ======================================

    elif choice == "7":

        while True:
            print("\n===== LISTS =====")
            print("1. Description and Instructions")
            print("2. Examples")
            print("3. Practice")
            print("4. Back to Main Menu")

            sub = input("Choose: ")

            if sub == "1":
                print("\nDESCRIPTION:")
                print("A list is used to store multiple items")
                print("in one variable.")

                print("\nHOW TO DO IT:")
                print("Use square brackets [] to create a list.")

                print("\nLIST OPERATIONS:")
                print("append() - Adds an item")
                print("insert() - Adds an item at a specific position")
                print("pop() - Removes an item using its index")
                print("remove() - Removes a specific item")
                print("reverse() - Reverses the list")

            elif sub == "2":
                # EXAMPLES FROM YOUR ACTIVITY 22
                print("\nEXAMPLE FROM YOUR ACTIVITY 22:")

                print('fruit_basket = ["saging", "mansanas", "kamatis"]')
                print('fruit_basket.append("grapes")')
                print('fruit_basket.insert(1, "orange")')
                print("print(fruit_basket)")

                print("\nOUTPUT:")

                fruit_basket = ["saging", "mansanas", "kamatis"]
                fruit_basket.append("grapes")
                fruit_basket.insert(1, "orange")
                print(fruit_basket)

            elif sub == "3":
                print("\nPRACTICE TAYM!")
                print("Create a list of three favorite foods.")

                food1 = input("Food 1: ")
                food2 = input("Food 2: ")
                food3 = input("Food 3: ")

                foods = [food1, food2, food3]

                print("\nYOUR LIST:")
                print(foods)

                print("GREAT JOB! You created a list!")

            elif sub == "4":
                break

            else:
                print("Invalid choice!")

    # ======================================
    # 8. ACTIVITIES
    #START OF ACTIVITIES MENU
    # ======================================

    elif choice == "8":

        activity_files = [
            "activity1.txt",
            "activity2.py",
            "activity3.py",
            "activity4.py",
            "activity5.py",
            "activity6.py",
            "activity7.py",
            "activity8.py",
            "activity9.py",
            "activity10.py",
            "activity11.py",
            "activity12.py",
            "activity13.py",
            "activity14.py",
            "activity15.py",
            "activity16.py",
            "activity17.py",
            "activity18.py",
            "activity19.py",
            "activity20.py",
            "activity21.py",
            "activity22.py",
            "activity23.py",
            "activity24.py",
            "activity25.py",
            "activity26.py"
        ]

        while True:
            print("\n===== ACTIVITIES =====")
            print("1. Activity 1\n2. Activity 2\n3. Activity 3\n4. Activity 4\n5. Activity 5\n6. Activity 6\n7. Activity 7\n8. Activity 8\n9. Activity 9\n10. Activity 10\n11. Activity 11\n12. Activity 12\n13. Activity 13\n14. Activity 14\n15. Activity 15\n16. Activity 16\n17. Activity 17\n18. Activity 18\n19. Activity 19\n20. Activity 20\n21. Activity 21\n22. Activity 22\n23. Activity 23\n24. Activity 24\n25. Activity 25\n26. Activity 26\n27. Back to Main Menu")

            activity_choice = int(input("Choose an activity: "))

            if activity_choice >= 1 and activity_choice <= 26:
                activity_file = activity_files[activity_choice - 1]
                print("\nOpen this GitHub file:")
                print("https://github.com/tilapiadestroyerr/ITCS102-Codes-Repository" + activity_file)

            elif activity_choice == 27:
                break

            else:
                print("Invalid choice!")

    # ======================================
    # 9. CODE CHALLENGES
    #START OF CODE CHALLENGES MENU
    # ======================================

    elif choice == "9":

        challenge_files = [
            "Code_challenge1.py",
            "Code_challenge2.py",
            "code_challenge3.py",
            "code_challenge4.py",
            "code_challenge5.py",
            "code_challenge6.py",
            "code_challenge7.py"
        ]

        while True:
            print("\n===== CODE CHALLENGES =====")
            print("1. Code Challenge 1")
            print("2. Code Challenge 2")
            print("3. Code Challenge 3")
            print("4. Code Challenge 4")
            print("5. Code Challenge 5")
            print("6. Code Challenge 6")
            print("7. Code Challenge 7")
            print("8. Back to Main Menu")

            challenge_choice = int(input("Choose a code challenge: "))

            if challenge_choice >= 1 and challenge_choice <= 7:
                challenge_file = challenge_files[challenge_choice - 1]
                print("\nOpen this GitHub file:")
                print("https://github.com/tilapiadestroyerr/ITCS102-Codes-Repository" + challenge_file)

            elif challenge_choice == 8:
                break

            else:
                print("Invalid choice!")

    # ======================================
    # 10. EXIT
    # ======================================

    elif choice == "10":
        print("\nThank you for using")
        print("Keep learning and practicing!")
        break

    else:
        print("\nINVALID CHOICE!")
        print("Please choose from 1 to 10.")
