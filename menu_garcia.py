# ------------------------------------------- STARTING SEQUENCE ---------------------------------------------------- #
def startprogram():
    name = input("Good day! What's your name?\t")

    print("Hello!", name)

    start = input(
        "\nThis is a text-based program made for teaching Python Fundamentals.\n"
        "Do you wish to run this program? "
        ).lower().strip()
    
    while True:
        if start == "yes":
            print("\n\n•————————————————————————————————————————————————•\n\n")
            print("Menu_Garcia is now running.\n")
            break
        elif start == "no":
            print("Thank you.")
            exit()
        else:
            print("Invalid Input, Please Try again.")




# ------------------------------------------- SHORTCUTS ---------------------------------------------------- #
def show_menu(menu):
    print(menu, end="")
    choice = input("Choice: ").strip()
    print("•————————————————————————————————————————————————•")
    return choice

def asterisks(line_name):
    max_char_len = max(len(line) for line in line_name)
    if max_char_len % 2 != 0:
        max_char_len += 1

    left_pad = 7
    right_pad = 6
    width = max_char_len + left_pad + right_pad
    height = len(line_name) + 2

    asterisk_box_lines = []

    for y in range(height):
        row = ""
        for x in range(width):
            if y == 0 or y == height - 1:
                if x % 2 == 0:
                    row += "*"
                else:
                    row += " "
            elif x == 0 or x == width - 1:
                row += "*"
            elif x < left_pad or x >= width - right_pad:
                row += " "
            elif 0 <= y - 1 < len(line_name) and (x - left_pad) < len(line_name[y - 1]):
                row += line_name[y - 1][x - left_pad]
            else:
                row += " "
        asterisk_box_lines.append(row)
    return asterisk_box_lines 



def chose():
    return "You chose:\n"

def current():
    return "\n•————————————————————————————————————————————————•\n\n\tYou are currently in:\n"
        

# ------------------------------------------- SUBMENUS ---------------------------------------------------- #
def PrintStatements():
    PS_Submenu = (
        "\n•————————————————————————————————————————————————•\n\n"
        "\tPRINT STATEMENT\n"
        "\t1 - Simple Print Functions\n"
        "\t2 - Concatenate\n"
        "\t3 - End Parameter\n"
        "\t4 - Escape Sequence\n"
        "\t5 - Return to Main Menu\n"
        "\n•————————————————————————————————————————————————•\n"
    )

    def PS1_SimplePrint():
        PS1_Line1 = [
            "",
            "",
            "                  I====================================================================================I",
            "                    I-----------I------------>                              <------------I-----------I",
            "                    I===> I <===I===============> SIMPLE PRINT FUNCTIONS <===============I===> I <===I",
            "                    I-----------I------------>                              <------------I-----------I",
            "                  I====================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                    The print() function is Python's built-in way of displaying output in the Terminal.",
            "        Python evaluates whatever you place inside its parentheses, displays the result, then moves to the next line.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                              1. Displaying Text and Numbers",
            "",
            "         Text must be wrapped inside a pair of quotation marks (single or double) so Python treats it as a string.",
            "             Numbers and math expressions are written without quotes, and Python displays the computed result.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PS1_Example1 = [
            "",
            "                                       EXAMPLE FOR TEXT AND NUMBERS",
            "",
            "",
            "print(\"Hello, World!\")             # Output: Hello, World!",
            "print(100)                         # Output: 100",
            "print(3.14)                        # Output: 3.14",
            "", 
            "", 
            "# Math expressions are evaluated implicitly; only the answer is displayed",
            "",
            "",
            "print(5 + 5)                       # Output: 10",
            "print(\"5 + 5\")                     # Output: 5 + 5 (quotation marks turns it into plain text)",
            "",
            "",
            "# Numbers in quotes are strings: print(\"5\" + \"5\") gives 55, not 10. Remove the quotes to do math.             ",
            "# (See \"Type Casting\" under \"2 - Variables\")",
            "",
        ]

        PS1_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  2. Displaying Variables",
            "",
            "           A variable stores a value. Put a variable inside print's parentheses and its value would be displayed.",
            "          Python is dynamically typed: the data type of a variable depends on the value currently assigned to it.",
            "                    Use the type() function inside print() to find out what data type a variable holds.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        PS1_Example2 = [
            "",
            "                                        EXAMPLE FOR PRINTING VARIABLES",
            "",
            "",
            "name = \"User\"",
            "welcome = \"Welcome to Python Programming\"",
            "",
            "print(name)                   # Output: User",
            "print(welcome)                # Output: Welcome to Python Programming",
            "print(\"name\")                 # Output: name (quotes print the word, not the value)",
            "",
            "# Using a comma inside print() separates items and adds a space automatically",
            "",
            "print(\"The data type is\", type(welcome))   # Output: The data type is <class 'str'>                          ",
            "",
        ]

        PS1_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  3. New Lines & Comments",
            "",
            "    By default, every print() displays its text and then moves to a new line, so each print() appears on its own line.",
            "                                     An empty print() simply displays a blank line.",
            "",
            "                                 Anything after a \"#\" is a comment: Python ignores it,",
            "                        so you can use it to explain your code without affecting the output.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        PS1_Example3 = [
            "",
            "                                      EXAMPLE FOR NEW LINES AND COMMENTS                                     ",
            "",
            "",
            "# This line is a comment, Python skips it",
            "",
            "print(\"Line 1\")               # Output: Line 1",
            "print(\"Line 2\")               # Output: Line 2",
            "print()                       # Output: (a blank line)",
            "print(\"Line 4\")               # Output: Line 4",
            "",
        ]

        PS1_ExTable1 = [
            "",
            "                                           SIMPLE PRINT REFERENCE",
            "",
            " ============================================================================================================",
            "  I      Type      I            What You Print           I         Example          I        Result        I",
            " ============================================================================================================",
            "  I      Text      I         Words inside quotes         I      print(\"Hello\")      I        Hello         I",
            "  I     Number     I      A whole or decimal number      I        print(25)         I          25          I",
            "  I      Math      I     The answer of an expression     I       print(5 + 5)       I          10          I",
            "  I    Variable    I        The value stored in it       I       print(name)        I        User        I",
            "  I   Blank Line   I     Nothing (empty parentheses)     I         print()          I     (empty line)     I",
            " ============================================================================================================",
            "",
        ]

        PS1_Line5 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Mismatched quotes: Start and end a string with the same kind of quote. print(\"Hi') causes a SyntaxError.",
            "",
            "        - Quoting a variable: print(\"name\") shows the word name, while print(name) shows the value stored in name.",
            "               (See \"Creating & Assigning Variables\" under \"2 - Variables\")",
            "",

            "",
            "        - Joining text and values: Commas in print() add spaces for you; the other ways to combine them are covered next.",
            "               (See \"Concatenate\" under \"1 - Print Statements\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        PS1_box1 = asterisks(PS1_Example1)
        PS1_box2 = asterisks(PS1_Example2)
        PS1_box3 = asterisks(PS1_Example3)
        PS1_box4 = asterisks(PS1_ExTable1)

        PS1_final_box = asterisks(
            PS1_Line1 + PS1_box1 +
            PS1_Line2 + PS1_box2 +
            PS1_Line3 + PS1_box3 +
            [""] + PS1_box4 +
            PS1_Line5
        )

        for PS1line in PS1_final_box:
            print(PS1line)


    def PS2_Concatenate():
        PS2_Line1 = [
            "",
            "",
            "                       I===========================================================================I",
            "                         I------------I------------>                   <------------I------------I",
            "                         I===> II <===I===============> CONCATENATE <===============I===> II <===I",
            "                         I------------I------------>                   <------------I------------I",
            "                       I===========================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                      Concatenate means joining text and values together so they display as one line.",
            "                        Inside print(), you can do this with a comma (,) or with the plus sign (+).",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                   1. Using a Comma (,)",
            "",
            "             A comma separates the items you want to display. print() automatically adds a space between them.",
            "                           It works with any data type, so you can mix text and numbers freely.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PS2_Example1 = [
            "",
            "                                          EXAMPLE FOR USING A COMMA                                           ",
            "",
            "",
            "name = \"User\"",
            "age = 18",
            "",
            "print(\"Hello,\", name)                 # Output: Hello, User",
            "print(\"Name:\", name, \"Age:\", age)    # Output: Name: User Age: 18",
            "",
        ]

        PS2_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                     2. Using Plus (+)",
            "",
            "     The + sign joins strings exactly as they are, so no space is added. Include the space inside the quotes yourself.",
            "                    The + sign only joins strings, and it can be mixed with commas in the same print().",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        PS2_Example2 = [
            "",
            "                                           EXAMPLE FOR USING PLUS                                             ",
            "",
            "",
            "name = \"User\"",
            "",
            "print(\"Hello \" + name)                      # Output: Hello User",
            "print(\"Hello\" + name)                       # Output: HelloUser (no space added)",
            "print(\"Welcome to Python\", name + \".\")      # Output: Welcome to Python User.",
            "",
        ]

        PS2_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                    3. Joining Numbers",
            "",
            "                        A number cannot be joined to a string with +, or Python raises a TypeError.",
            "                     Convert the number to a string first using str(), or simply use a comma instead.",
            "",
            "                                        (See \"Type Casting\" under \"2 - Variables\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        PS2_Example3 = [
            "",
            "                                         EXAMPLE FOR JOINING NUMBERS                                          ",
            "",
            "",
            "x = 5",
            "",
            "print(\"Enter Number \" + str(x))     # Output: Enter Number 5",
            "print(\"Enter Number\", x)            # Output: Enter Number 5 (comma needs no str())",
            "",
            "# This line causes an error because x is an integer:",
            "",
            "print(\"Enter Number \" + x)          # TypeError: can only concatenate str (not \"int\") to str",
            "",
        ]
        
        PS2_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Missing spaces: The + sign adds no space, so print(\"Hello\" + name) shows HelloUser. Write \"Hello \" instead.",
            "",
            "        - Double spaces: A comma already adds a space, so print(\"Hello \", name) shows Hello  User with two spaces.",
            "",
            "        - Forgetting the concatenator: print(\"Hello\" name) causes a SyntaxError. Put a comma or a + between the items.",
            "",
            "        - Numbers with +: print(\"Age: \" + 133) causes a TypeError. Use str(1337) or a comma instead.",
            "               (See \"Type Casting\" under \"2 - Variables\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]
        
        PS2_box1 = asterisks(PS2_Example1)
        PS2_box2 = asterisks(PS2_Example2)
        PS2_box3 = asterisks(PS2_Example3)

        PS2_final_box = asterisks(
            PS2_Line1 + PS2_box1 +
            PS2_Line2 + PS2_box2 +
            PS2_Line3 + PS2_box3 + 
            PS2_Line4 +
            [""]
        )

        for PS2line in PS2_final_box:
            print(PS2line)


    def PS3_End():
        PS3_Line1 = [
            "",
            "",
            "                     I===============================================================================I",
            "                       I-------------I------------>                     <------------I-------------I",
            "                       I===> III <===I===============> END PARAMETER <===============I===> III <===I",
            "                       I-------------I------------>                     <------------I-------------I",
            "                     I===============================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                By default, print() finishes every output with a new line (\\n).",
            "                       The end parameter lets you choose what is displayed after the output instead.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                   1. The end Parameter",
            "",
            "      The end parameter sets what print() displays after its output. Its default value is \"\\n\", which is a new line.",
            "             Setting end=\"\" displays nothing after the output, so the next print() continues on the same line.",
            "               It adds no space either, so include the space yourself (notice the space in \"Hello \" below).",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PS3_Example1 = [
            "",
            "                                        EXAMPLE FOR THE END PARAMETER                                         ",
            "",
            "",
            "# Default: each print() ends with a new line",
            "",
            "print(\"Hello\")                  # Output: Hello",
            "print(\"User\")                 # Output: User (on its own line)",
            "",
            "# With end=\"\", the next print() continues on the same line",
            "",
            "print(\"Hello \", end=\"\")",
            "print(\"User\")                 # Output: Hello User",
            "",
        ]

        PS3_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                 2. Using Other Characters",
            "",
            "                          You can assign any character or text to end, not just an empty string.",
            "                    Whatever you assign is displayed right after the output, in place of the new line.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        PS3_Example2 = [
            "",
            "                                      EXAMPLE FOR OTHER END CHARACTERS                                        ",
            "",
            "",
            "print(\"Python\", end=\" | \")",
            "print(\"Java\", end=\" | \")",
            "print(\"C\")                      # Output: Python | Java | C",
            "",
            "print(\"Loading\", end=\"... \")",
            "print(\"Done\")                   # Output: Loading... Done",
            "",
        ]
        
        PS3_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Wrong placement: end belongs inside the print\"s parentheses. print(\"Hi\"), end=\"\" causes a SyntaxError.",
            "",
            "        - Wrong Data Type: end must be a string. end=67 causes a TypeError, so write end=\"67\" instead.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]
        

        PS3_box1 = asterisks(PS3_Example1)
        PS3_box2 = asterisks(PS3_Example2)

        PS3_final_box = asterisks(
            PS3_Line1 + PS3_box1 +
            PS3_Line2 + PS3_box2 +
            PS3_Line3 +
            [""]
        )

        for PS3line in PS3_final_box:
            print(PS3line)


    def PS4_EscapeSequence():
        PS4_Line1 = [
            "",
            "",
            "                     I===============================================================================I",
            "                       I------------I------------>                       <------------I------------I",
            "                       I===> IV <===I===============> ESCAPE SEQUENCE <===============I===> IV <===I",
            "                       I------------I------------>                       <------------I------------I",
            "                     I===============================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "              Some characters, like a new line or a quotation mark, cannot be typed directly inside a string.",
            "                                Python lets you write them using escape sequences instead.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                1. Common Escape Sequences",
            "",
            "      An escape sequence is a backslash (\\) followed by a character. Python reads the pair as one special character.",
            "                                        The table below shows the most common ones.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PS4_Example1 = [
            "",
            "                                           COMMON ESCAPE SEQUENCES                                            ",
            "",
            "",
            " ===========================================================================================================",
            " I Sequence I                   Meaning                    I          Example           I      Output      I",
            " ===========================================================================================================",
            " I          I                                              I                            I                  I",
            " I    \\n    I             Newline (line break)             I   print(\"Hello\\nWorld\")    I      Hello       I",
            " I          I                                              I                            I      World       I",
            " I          I                                              I                            I                  I",
            " I    \\t    I                Horizontal Tab                I   print(\"Name:\\tKerwin\")   I  Name:   Kerwin  I",
            " I          I                                              I                            I                  I",
            " I    \\\\    I              Literal Backslash               I  print(\"C:\\\\Users\\\\Docs\")  I  C:\\Users\\Docs   I",
            " I          I                                              I                            I                  I",
            " I    \\'    I                 Single Quote                 I    print('It\\'s fine')     I    It's fine     I",
            " I          I                                              I                            I                  I",
            " I    \\\"    I                 Double Quote                 I  print(\"He said \\\"Hi\\\"\")   I   He said \"Hi\"   I",
            " I          I                                              I                            I                  I",
            " I    \\r    I Carriage Return (cursor back to line start)  I    print(\"12345\\rABC\")     I      ABC45       I",
            " I          I                                              I                            I                  I",
            " I    \\b    I Backspace (moves cursor back one character)  I     print(\"Hello\\bp\")      I      Hellp       I",
            " ===========================================================================================================",
            "",
        ]

        PS4_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                 2. Using Escape Sequences",
            "",
            "            Escape sequences are written inside the quotes of a string, and you can use several in one string.",
            "               The backslash also lets you display quotation marks and backslashes without confusing Python.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        PS4_Example2 = [
            "",
            "                                        EXAMPLE FOR ESCAPE SEQUENCES                                          ",
            "",
            "",
            "print(\"Hello\\nWorld\")                  # Output: Hello",
            "                                       #         World",
            "print(\"Name:\\tRene\")                   # Output: Name:   Rene",
            "print(\"C:\\\\Users\\\\Docs\")               # Output: C:\\Users\\Docs",
            "print('It\\'s fine')                    # Output: It's fine",
            "print(\"He said \\\"Hi\\\"\")                # Output: He said \"Hi\"",
            "",
            "# Without the backslash, the inner quotation marks end the string early",
            "",
            "print(\"He said \"Hi\"\")                  # SyntaxError",
            "",
        ]

        PS4_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                   3. Moving the Cursor",
            "",
            "                            \\r and \\b do not display a character; they move the cursor instead.",
            "         Characters printed afterward overwrite what is already there. How they look may differ between Terminals.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        PS4_Example3 = [
            "",
            "                                        EXAMPLE FOR MOVING THE CURSOR                                         ",
            "",
            "",
            "print(\"12345\\rABC\")                    # Output: ABC45 (ABC overwrites 123)",
            "print(\"Hello\\bp\")                      # Output: Hellp (p overwrites the o)",
            "",
        ]
        
        PS4_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - File paths: \"C:\\new\\table\" reads \\n and \\t as escape sequences. Write each backslash twice: \"C:\\\\new\\\\table\".",
            "",
            "        - Wrong slash: Escape sequences start with a backslash (\\). /n is not a new line, it displays as /n.",
            "",
            "        - Unescaped quotes: print(\"He said \"Hi\"\") is a SyntaxError. Write \\\" for each inner quote, or use single quotes.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        PS4_box1 = asterisks(PS4_Example1)
        PS4_box2 = asterisks(PS4_Example2)
        PS4_box3 = asterisks(PS4_Example3)

        PS4_final_box = asterisks(
            PS4_Line1 + PS4_box1 +
            PS4_Line2 + PS4_box2 +
            PS4_Line3 + PS4_box3 +
            PS4_Line4 +
            [""]
        )

        for PS4line in PS4_final_box:
            print(PS4line)
            
            
    while True:
        PS_Choice = show_menu(PS_Submenu).lower()

        if PS_Choice in ["1", "simple print functions", "simple print"]:
            print("\n", chose(), "1 - Simple Print Functions\n")
            PS1_SimplePrint()
            print("\n", current(), "\t1 - Simple Print Functions")
            
        elif PS_Choice in ["2", "concatenate"]:
            print("\n", chose(), "2 - Concatenate\n")
            PS2_Concatenate()
            print("\n", current(), "\t2 - Concatenate")
            
        elif PS_Choice in ["3", "end"]:
            print("\n", chose(), "3 - End\n")
            PS3_End()
            print("\n", current(), "\t3 - End")
            
        elif PS_Choice in ["4", "escape sequence"]:
            print("\n", chose(), "4 - Escape Sequence\n")
            PS4_EscapeSequence()
            print("\n", current(), "\t4 - Escape Sequence")
            
        elif PS_Choice in ["5", "return to main menu", "return"]:
            print("\n\nReturning to Main Menu...\n")
            break

        else:
            print("\n\nInvalid Input, Please Try again.\n")
    

def Variables():
    Var_Submenu = (
        "\n•————————————————————————————————————————————————•\n\n"
        "\tVARIABLES\n"
        "\t1 - Creating & Assigning Variables\n"
        "\t2 - Variable Naming Rules\n"
        "\t3 - Multiple Assignments\n"
        "\t4 - Data Types\n"
        "\t5 - Type Casting\n"
        "\t6 - Input Function\n"
        "\t7 - Return to Main Menu\n"
        "\n•————————————————————————————————————————————————•\n"
    )
    

    def Var1_Creating():
        CA_Line1 = [
            "",
            "",
            "              I============================================================================================I",
            "                I-----------I------------>                                      <------------I-----------I",
            "                I===> I <===I===============> CREATING & ASSIGNING VARIABLES <===============I===> I <===I",
            "                I-----------I------------>                                      <------------I-----------I",
            "              I============================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                        A variable is a name that stores a value so your program can use it later.",
            "                      You create a variable the moment you assign a value to it with the = operator.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  1. Creating a Variable",
            "",
            "         The name goes on the left of =, and the value goes on the right. Python stores the value under that name.",
            "               No special declaration is needed, and Python decides the data type from the value you assign.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        CA_Example1 = [
            "",
            "                                       EXAMPLE FOR CREATING A VARIABLE                                        ",
            "",
            "",
            "variable_name = value",
            "",
            "welcome = \"Welcome to Python Programming\"",
            "",
            "print(welcome)                # Output: Welcome to Python Programming",
            "print(type(welcome))          # Output: <class 'str'>",
            "",
        ]

        CA_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  2. Changing a Variable",
            "",
            "     Python is dynamically typed: a variable can be given a new value at any time, even one of a different data type.",
            "                              The data type of the variable always matches its current value.",
            "                                         (See \"Data Types\" under \"2 - Variables\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        CA_Example2 = [
            "",
            "                                       EXAMPLE FOR CHANGING A VARIABLE                                        ",
            "",
            "",
            "x = \"Welcome to Python\"",
            "print(type(x))                # Output: <class 'str'>",
            "",
            "x = 123",
            "print(type(x))                # Output: <class 'int'>",
            "print(x)                      # Output: 123",
            "",
        ]

        CA_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                    3. Using Variables",
            "",
            "        Once a variable has a value, you can use its name anywhere that value is needed, such as in a calculation.",
            "                                    (See \"Arithmetic Operators\" under \"3 - Operators\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        CA_Example3 = [
            "",
            "                                         EXAMPLE FOR USING VARIABLES                                          ",
            "",
            "",
            "length = 8",
            "width = 5",
            "",
            "area = length * width",
            "",
            "print(\"The area is\", area)    # Output: The area is 40",
            "",
        ]

        CA_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Using a variable before assigning it: print(score) before score = 10 causes a NameError.",
            "",
            "        - Value on the wrong side: 10 = score causes a SyntaxError. The variable name always goes on the left.",
            "",
            "        - Case matters: score and Score are two different variables, so use the same capitalization every time.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        CA_box_Example1 = asterisks(CA_Example1)
        CA_box_Example2 = asterisks(CA_Example2)
        CA_box_Example3 = asterisks(CA_Example3)

        CA_final_box = asterisks(
            CA_Line1 + CA_box_Example1 +
            CA_Line2 + CA_box_Example2 +
            CA_Line3 + CA_box_Example3 +
            CA_Line4
        )

        for CAline in CA_final_box:
            print(CAline)


    def Var2_NamingRules():
        NR_Line1 = [
            "",
            "",
            "                  I=====================================================================================I",
            "                    I------------I------------>                             <------------I------------I",
            "                    I===> II <===I===============> VARIABLE NAMING RULES <===============I===> II <===I",
            "                    I------------I------------>                             <------------I------------I",
            "                  I=====================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                Python lets you choose the names of your variables, but every name must follow a few rules.",
            "                          A name that breaks a rule causes an error before your program can run.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                       1. The Rules",
            "",
            "                  The table below shows the rules, with names that follow them and names that break them.",
            "                      Names are also case-sensitive: age, Age and AGE are three different variables.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        NR_ExTable1 = [
            "",
            "                                            VARIABLE NAMING RULES                                             ",
            "",
            "",
            " ===========================================================================================================",
            " I                  Rule                  I         Valid Names          I          Invalid Names          I",
            " ===========================================================================================================",
            " I  Start with a letter or an underscore  I      age, _total, name2      I         2age, 1st_place         I",
            " IUse only letters, digits and underscoresI         total_score2         I       total-score, my@name      I",
            " I           No spaces allowed            I          first_name          I            first name           I",
            " I       Cannot be a Python keyword       I     class_name, for_loop     I          class, for, if         I",
            " ===========================================================================================================",
            "",
        ]

        NR_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                   2. Naming Conventions",
            "",
            "      Python programmers usually write variable names in lowercase and separate words with underscores (snake_case).",
            "                      Choose names that describe the value they store, so your code is easy to read.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        NR_Example1 = [
            "",
            "                                        EXAMPLE FOR NAMING VARIABLES                                          ",
            "",
            "",
            "# Valid names",
            "",
            "first_name = \"Arjhay\"             # Clear and follows the convention",
            "_score = 90                       # Starts with an underscore",
            "total2 = 15                       # Digits are fine after the first character",
            "",
            "# Invalid names (each line causes a SyntaxError)",
            "",
            "2total = 15                       # Starts with a digit",
            "first-name = \"Arjhay\"             # Hyphens are not allowed",
            "class = \"A\"                       # class is a Python keyword",
            "",
        ]

        NR_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                    3. Python Keywords",
            "",
            "               Keywords are words Python reserves for its own use, so they cannot be used as variable names.",
            "           Some examples: and, as, break, class, continue, def, elif, else, for, if, in, not, or, return, while.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        NR_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Starting with a digit: 1st_place = 1 causes a SyntaxError. Write first_place instead.",
            "",
            "        - Hyphens and spaces: my-var is read as a subtraction, and my var is a SyntaxError. Use my_var.",
            "",
            "        - Mismatched capitals: After Score = 5, print(score) causes a NameError because score is a different name.",
            "",
            "        - Replacing a built-in name: After print = 5, calling print(\"Hi\") fails. Avoid names like print, type and input.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        NR_box_ExTable1 = asterisks(NR_ExTable1)
        NR_box_Example1 = asterisks(NR_Example1)

        NR_final_box = asterisks(
            NR_Line1 + NR_box_ExTable1 +
            NR_Line2 + NR_box_Example1 +
            NR_Line3 +
            NR_Line4
        )

        for NRline in NR_final_box:
            print(NRline)


    def Var3_MultipleAssignments():
        MA_Line1 = [
            "",
            "",
            "                 I======================================================================================I",
            "                   I-------------I------------>                            <------------I-------------I",
            "                   I===> III <===I===============> MULTIPLE ASSIGNMENTS <===============I===> III <===I",
            "                   I-------------I------------>                            <------------I-------------I",
            "                 I======================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                           Python lets you assign values to several variables in a single line.",
            "                               This keeps your code shorter and is handy for related values.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                              1. Different Values in One Line",
            "",
            "      Write the variable names separated by commas on the left of =, and the values separated by commas on the right.",
            "                  The first name gets the first value, the second name gets the second value, and so on.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        MA_Example1 = [
            "",
            "                                        EXAMPLE FOR DIFFERENT VALUES                                          ",
            "",
            "",
            "name, age, city = \"Arjhay\", 20, \"Manila\"",
            "",
            "print(name)                   # Output: Arjhay",
            "print(age)                    # Output: 20",
            "print(city)                   # Output: Manila",
            "",
        ]

        MA_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                           2. The Same Value for Many Variables",
            "",
            "                          Chain the = operator to give several variables the same starting value.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        MA_Example2 = [
            "",
            "                                         EXAMPLE FOR THE SAME VALUE                                           ",
            "",
            "",
            "x = y = z = 0",
            "",
            "print(x, y, z)                # Output: 0 0 0",
            "",
        ]

        MA_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                    3. Swapping Values",
            "",
            "                 Because Python builds the whole right side first, you can swap two variables in one line.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        MA_Example3 = [
            "",
            "                                         EXAMPLE FOR SWAPPING VALUES                                          ",
            "",
            "",
            "a = 10",
            "b = 20",
            "",
            "a, b = b, a",
            "",
            "print(a, b)                   # Output: 20 10",
            "",
        ]

        MA_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Unequal counts: a, b = 1, 2, 3 causes a ValueError. The names and the values must match in number.",
            "",
            "        - Swapping the long way: a = b and then b = a makes both equal to b, because the first line overwrites a.",
            "               Use a, b = b, a instead.",
            "",
            "        - Order matters: In a, b = 10, 20, a gets 10 and b gets 20, never the other way around.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        MA_box_Example1 = asterisks(MA_Example1)
        MA_box_Example2 = asterisks(MA_Example2)
        MA_box_Example3 = asterisks(MA_Example3)

        MA_final_box = asterisks(
            MA_Line1 + MA_box_Example1 +
            MA_Line2 + MA_box_Example2 +
            MA_Line3 + MA_box_Example3 +
            MA_Line4
        )

        for MAline in MA_final_box:
            print(MAline)

    
    def Var4_DataTypes():
        DT_Line1 = [
            "",
            "",
            "                       I==========================================================================I",
            "                         I------------I------------>                  <------------I------------I",
            "                         I===> IV <===I===============> DATA TYPES <===============I===> IV <===I",
            "                         I------------I------------>                  <------------I------------I",
            "                       I==========================================================================I",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                OVERVIEW OF MAIN DATA TYPES",
            "",
            "===========================================================================================================================",
            " I   Type   I        Name        I                     What It Stores                     I           Example           I",
            "===========================================================================================================================",
            " I   int    I      Integer       I  Whole numbers (positive, negative, or zero)           I         42, -7, 0           I",
            " I  float   I   Floating-Point   I  Numbers with a decimal point or scientific notation   I      3.14, -0.5, 2.0        I",
            " I   str    I       String       I  Text characters wrapped in single or double quotes    I    \"Hello\", '123', \"\"       I",
            " I   bool   I      Boolean       I  Logical truth values: strictly True or False          I       True, False           I",
            "===========================================================================================================================",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                     1. Integers (int)",
            "",
            "                    Integers are exact whole numbers used for counting, indexing, and whole-number math.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        DT_Example1 = [
            "",
            "                                          EXAMPLE FOR INTEGERS (int)                                          ",
            "",
            "",
            "items = 10",
            "temperature = -4",
            "",
            "total_items = items + 5       # 15 (int)",
            "",
            "print(total_items)            # Output: 15",
            "print(type(total_items))      # Output: <class 'int'>",
            "",
        ]

        DT_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                             2. Floating-Point Numbers (float)",
            "",
            "              Floats represent real numbers with decimal places. Even if a number has a .0 decimal part—or comes",
            "                                  from regular division (/)—Python treats it as a float.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        DT_Example2 = [
            "",
            "                                      EXAMPLE FOR FLOATING-POINT (float)                                     ",
            "",
            "",
            "price = 19.99",
            "half = 5 / 2                  # Regular division always produces a float (2.5)",
            "",
            "print(price + half)           # Output: 22.49",
            "print(type(half))             # Output: <class 'float'>",
            "",
        ]

        DT_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                   3. Strings (str)",
            "",
            "               Strings store sequences of characters—letters, numbers, spaces, or symbols—inside quotes.",
            "                           Anything inside quotes is treated as text, even digits like \"25\".",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        DT_Example3 = [
            "",
            "                                        EXAMPLE FOR STRINGS (str)                                            ",
            "",
            "",
            "greeting = \"Welcome\"",
            "zip_code = \"4301\"",
            "",
            "# Adding strings glues (concatenates) them together instead of doing math",
            "",
            "print(greeting + \"!\")         # Output: Welcome!",
            "print(zip_code + \"1\")         # Output: 43011 (text, not 4302)",
            "print(type(greeting))         # Output: <class 'str'>",
            "",
        ]

        DT_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  4. Booleans (bool)",
            "",
            "             Booleans have only two possible values: True or False (always capitalized in Python). They usually",
            "                                         come from comparisons or conditions.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        DT_Example4 = [
            "",
            "                                       EXAMPLE FOR BOOLEANS (bool)                                           ",
            "",
            "",
            "is_logged_in = True",
            "has_permission = False",
            "",
            "is_adult = 18 >= 18           # True",
            "",
            "print(is_adult)               # Output: True",
            "print(type(is_adult))         # Output: <class 'bool'>",
            "",
        ]

        DT_Line5 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                             WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Numbers in quotes are strings: \"100\" + \"50\" gives \"10050\", not 150. Cast with int() first for math.",
            "               (See \"Type Casting\" under \"2 - Variables\")",
            "",
            "        - / vs // division: / returns a float (4 / 2 -> 2.0), while // returns an int (4 // 2 -> 2).",
            "               (See \"Division\" and \"Floor Division\" under \"Arithmetic Operators\" in \"3 - Operators\")",
            "",
            "        - Checking a value's type: Use type(value) anytime you aren't sure what type a variable holds.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        DT_box_Example1 = asterisks(DT_Example1)
        DT_box_Example2 = asterisks(DT_Example2)
        DT_box_Example3 = asterisks(DT_Example3)
        DT_box_Example4 = asterisks(DT_Example4)

        DT_final_box = asterisks(
            DT_Line1 + DT_box_Example1 +
            DT_Line2 + DT_box_Example2 +
            DT_Line3 + DT_box_Example3 +
            DT_Line4 + DT_box_Example4 +
            DT_Line5
        )

        for DTline in DT_final_box:
            print(DTline)


    def Var5_TypeCasting():
        TC_Line1 = [
            "",
            "",
            "                        I========================================================================I",
            "                          I-----------I----------->                    <-----------I-----------I",
            "                          I===> V <===I==============> TYPE CASTING <==============I===> V <===I",
            "                          I-----------I----------->                    <-----------I-----------I",
            "                        I========================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                 Type casting in Python is the process of converting a value from one data type to another.",
            "                                             Python handles this in two ways:",
            "                                                      - Implicitly",
            "                                                      - Explicitly",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            1. Implicit Type Casting (Automatic)",
            "",
            "         Python automatically converts a smaller or lower-precision data type into a larger or higher-precision one",
            "               during an operation to prevent data loss. You do not need to write any special code for this.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        TC_Example1 = [
            "",
            "                                      EXAMPLE FOR IMPLICIT TYPE CASTING                                      ",
            "",
            "",
            "num_int = 5           # int",
            "num_float = 2.5       # float",
            "",
            "# Python automatically converts --> num_int <-- to a float before proceeding with the operation.",
            "",
            "result = num_int + num_float ",
            "",
            "print(result)         # Output: 7.5",
            "print(type(result))   # Output: <class 'float'>",
            "",
        ]

        TC_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                             2. Explicit Type Casting (Manual)",
            "",
            "       Explicit casting happens when you manually convert a data type using Python's built-in constructor functions.",
            "       This is most commonly needed when handling user input—since input() always returns a string—or when combining",
            "                                                     text and numbers.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            ""
        ]

        TC_ExTable1 = [
            "",
            "                                            EXPLICIT TYPE CASTING",
            "",
            "============================================================================================================",
            " I  Function  I         Converts To         I           Example            I            Result            I",                         
            "============================================================================================================",
            " I    int()   I    Integer (whole number)   I    int(\"42\") or int(3.9)     I  42 or 3 (removes decimals)  I",
            " I   float()  I   Floating-point (decimal)  I   float(\"4.2\") or float(5)   I          4.2 or 5.0          I",
            " I    str()   I         String (text)       I     str(100) or str(3.14)    I       \"100\" or \"3.14\"        I",
            " I    bool()  I    Boolean (True or False)  I     bool(0) or bool(\"Hi\")    I        False or True         I",
            "============================================================================================================",
            "",
            "# The bool function can be quite complicated, I personally do not recommend using it, especially if you're a beginner.",
            ""
        ]
            
        TC_box_Example1 = asterisks(TC_Example1)
        TC_box_Example2 = asterisks(TC_ExTable1)
        TC_final_box = asterisks(
            TC_Line1 + TC_box_Example1 + 
            TC_Line2 + TC_box_Example2 + 
            [""] + [""]
            )

        for TCline in TC_final_box:
            print(TCline)
            
            
    def Var6_InputFunction():
        Input_Line1 = [
            "",
            "",
            "                     I==============================================================================I",
            "                       I------------I------------>                      <------------I------------I",
            "                       I===> VI <===I===============> INPUT FUNCTION <===============I===> VI <===I",
            "                       I------------I------------>                      <------------I------------I",
            "                     I==============================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                          The input() function accepts input from the user through the keyboard.",
            "                            Put a message inside its parentheses to tell the user what to type.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  1. The input() Function",
            "",
            "                 The program pauses until the user presses Enter, and then input() returns what was typed.",
            "          It always returns a string, even when the user types digits, so store it in a variable to use it later.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        Input_Example1 = [
            "",
            "                                      EXAMPLE FOR THE input() FUNCTION                                        ",
            "",
            "",
            "name = input(\"Enter your name : \")",
            "",
            "print(\"Welcome to Python\", name + \".\")",
            "print(\"Your name's length is\", len(name))",
            "",
            "# If the user enters Arjhay:",
            "#   Welcome to Python Arjhay.",
            "#   Your name's length is 6",
            "",
        ]

        Input_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  2. Converting the Input",
            "",
            "        To do math with typed numbers, convert the string first: int() for whole numbers and float() for decimals.",
            "                                        (See \"Type Casting\" under \"2 - Variables\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        Input_Example2 = [
            "",
            "                                        EXAMPLE FOR CONVERTING INPUT                                          ",
            "",
            "",
            "gross = float(input(\"Enter Gross Salary : \"))",
            "deduction = float(input(\"Enter Total Deduction : \"))",
            "",
            "net = gross - deduction",
            "",
            "print(\"Your net salary is\", net)",
            "",
            "# If the user enters 25000 and 3500:",
            "#   Your net salary is 21500.0",
            "",
        ]

        Input_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                 3. Converting When Needed",
            "",
            "              You can also keep the typed text as it is and convert it only at the moment you need a number.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        Input_Example3 = [
            "",
            "                                     EXAMPLE FOR CONVERTING WHEN NEEDED                                       ",
            "",
            "",
            "c = input(\"Enter temperature in degree celsius -> \")",
            "f = float(c) * 9 / 5 + 32",
            "",
            "print(c, \"degree celsius is equivalent to\", f, \"fahrenheit\")",
            "",
            "# If the user enters 100:",
            "#   100 degree celsius is equivalent to 212.0 fahrenheit",
            "",
        ]

        Input_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Input is always text: \"25\" + 1 causes a TypeError. Convert with int() or float() before doing math.",
            "",
            "        - Invalid conversion: int(\"abc\") and int(\"2.5\") cause a ValueError. Use float() for decimal numbers.",
            "",
            "        - Not storing the input: A bare input(\"Name : \") shows the prompt, but the typed value is lost.",
            "",
            "        - Using eval(input()): It converts automatically but runs whatever is typed. Prefer int() or float().",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        Input_box_Example1 = asterisks(Input_Example1)
        Input_box_Example2 = asterisks(Input_Example2)
        Input_box_Example3 = asterisks(Input_Example3)

        Input_final_box = asterisks(
            Input_Line1 + Input_box_Example1 +
            Input_Line2 + Input_box_Example2 +
            Input_Line3 + Input_box_Example3 +
            Input_Line4
        )

        for INline in Input_final_box:
            print(INline)


    while True:
        Var_Choice = show_menu(Var_Submenu).lower()

        if Var_Choice in ["1", "creating & assigning variables", "creating and assigning variables"]:
            print("\n", chose(), "1 - Creating & Assigning Variables\n")
            Var1_Creating()
            print("\n", current(), "\t1 - Creating & Assigning Variables")

        elif Var_Choice in ["2", "variable naming rules"]:
            print("\n", chose(), "2 - Variable Naming Rules\n")
            Var2_NamingRules()
            print("\n", current(), "\t2 - Variable Naming Rules")

        elif Var_Choice in ["3", "multiple assignments"]:
            print("\n", chose(), "3 - Multiple Assignments\n")
            Var3_MultipleAssignments()
            print("\n", current(), "\t3 - Multiple Assignments")

        elif Var_Choice in ["4", "data types"]:
            print("\n", chose(), "4 - Data Types\n")
            Var4_DataTypes()
            print("\n", current(), "\t4 - Data Types")

        elif Var_Choice in ["5", "type casting"]:
            print("\n", chose(), "5 - Type Casting\n")
            Var5_TypeCasting()
            print("\n", current(), "\t5 - Type Casting")

        elif Var_Choice in ["6", "input function"]:
            print("\n", chose(), "6 - Input Function\n")
            Var6_InputFunction()
            print("\n", current(), "\t6 - Input Function")

        elif Var_Choice in ["7", "return to main menu", "return"]:
            print("\n\nReturning to Main Menu...\n")
            break

        else:
            print("\n\nInvalid Input, Please Try again.\n")


def Operators():
    Operators_Submenu = (
        "\n•————————————————————————————————————————————————•\n\n"
        "\tOPERATORS\n"
        "\t1 - Arithmetic Operators\n"
        "\t2 - Assignment Operators\n"
        "\t3 - Relational Operators\n"
        "\t4 - Logical Operators\n"
        "\t5 - Operator Precedence\n"
        "\t6 - Return to Main Menu\n"
        "\n•————————————————————————————————————————————————•\n"
    )

    def Op1_Arithmetic():
        OP1_Line1 = [
            "",
            "",
            "                   I==================================================================================I",
            "                     I-----------I------------>                            <------------I-----------I",
            "                     I===> I <===I===============> ARITHMETIC OPERATORS <===============I===> I <===I",
            "                     I-----------I------------>                            <------------I-----------I",
            "                   I==================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "             Operators are symbols that tell Python to perform an operation on values. Python has four types:",
            "",
            "                                        Arithmetic Operators - used for computation",
            "                                 Assignment Operators - used to assign values to variables",
            "                                        Relational Operators - used for comparison",
            "                                      Logical Operators - used to combine conditions",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                1. The Arithmetic Operators",
            "",
            "                                       Arithmetic operators perform math on numbers.",
            "                                         The table below uses n1 = 23 and n2 = 5.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        OP1_ExTable1 = [
            "",
            "                                            ARITHMETIC OPERATORS                                              ",
            "",
            "",
            " ===========================================================================================================",
            " I  Operator  I                Name                I          Example           I          Result          I",
            " ===========================================================================================================",
            " I     +      I              Addition              I          n1 + n2           I            28            I",
            " I     -      I            Subtraction             I          n1 - n2           I            18            I",
            " I     *      I           Multiplication           I          n1 * n2           I           115            I",
            " I     /      I              Division              I          n1 / n2           I           4.6            I",
            " I     %      I        Modulus (remainder)         I          n1 % n2           I            3             I",
            " I     **     I           Exponentiation           I          n1 ** n2          I         6436343          I",
            " I     //     I Floor Division (integer division)  I          n1 // n2          I            4             I",
            " ===========================================================================================================",
            "",
        ]

        OP1_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                               2. Using Arithmetic Operators",
            "",
            "                        Each operator takes two values and gives back the result of the operation.",
            "                            The program below uses all seven operators on the same two numbers.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        OP1_Example1 = [
            "",
            "                                      EXAMPLE FOR ARITHMETIC OPERATORS                                        ",
            "",
            "",
            "n1 = 23",
            "n2 = 5",
            "",
            "s = n1 + n2",
            "d = n1 - n2",
            "p = n1 * n2",
            "q = n1 / n2",
            "",
            "print(\"The sum of\", n1, \"and\", n2, \"is\", s)",
            "print(\"The difference of\", n1, \"and\", n2, \"is\", d)",
            "print(\"The product of\", n1, \"and\", n2, \"is\", p)",
            "print(\"The quotient of\", n1, \"and\", n2, \"is\", q)",
            "print(n1, \"exponent by\", n2, \"is\", n1 ** n2)",
            "print(\"The remainder of\", n1, \"and\", n2, \"is\", n1 % n2)",
            "print(\"The floor division of\", n1, \"and\", n2, \"is\", n1 // n2)",
            "",
            "# Output:",
            "# The sum of 23 and 5 is 28",
            "# The difference of 23 and 5 is 18",
            "# The product of 23 and 5 is 115",
            "# The quotient of 23 and 5 is 4.6",
            "# 23 exponent by 5 is 6436343",
            "# The remainder of 23 and 5 is 3",
            "# The floor division of 23 and 5 is 4",
            "",
        ]

        OP1_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                      3. Division (/)",
            "",
            "               The / operator always gives a float (decimal) result, even when the answer is a whole number.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        OP1_Example2 = [
            "",
            "                                            EXAMPLE FOR DIVISION                                              ",
            "",
            "",
            "print(23 / 5)                # Output: 4.6",
            "print(10 / 2)                # Output: 5.0",
            "print(type(10 / 2))          # Output: <class 'float'>",
            "",
        ]

        OP1_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                           4. Floor Division (//) & Modulus (%)",
            "",
            "               The // operator divides and drops the decimal part, so only the whole-number result is kept.",
            "               With whole numbers, // gives an int. If either number is a float, the result is a float too.",
            "                      The % operator gives the remainder, which is what is left over after dividing.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        OP1_Example3 = [
            "",
            "                                   EXAMPLE FOR FLOOR DIVISION AND MODULUS                                     ",
            "",
            "",
            "print(23 // 5)               # Output: 4 (5 goes into 23 four times)",
            "print(4 // 2)                # Output: 2",
            "print(type(4 // 2))          # Output: <class 'int'>",
            "",
            "print(23 % 5)                # Output: 3 (23 = 5 x 4 + 3)",
            "print(10 % 2)                # Output: 0 (no remainder, so 10 is even)",
            "",
        ]

        OP1_Line5 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Dividing by zero: print(5 / 0) causes a ZeroDivisionError. The same goes for // and %.",
            "",
            "        - Wrong exponent symbol: ^ is not the power operator in Python. Use ** instead, like 2 ** 3 for 8.",
            "",
            "        - Missing the multiplication sign: 5 x 5 is an error. Always write 5 * 5.",
            "",
            "        - Numbers in quotes: \"5\" + \"5\" joins the text and gives 55, not 10.",
            "               (See \"Type Casting\" under \"2 - Variables\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        OP1_box_ExTable1 = asterisks(OP1_ExTable1)
        OP1_box_Example1 = asterisks(OP1_Example1)
        OP1_box_Example2 = asterisks(OP1_Example2)
        OP1_box_Example3 = asterisks(OP1_Example3)

        OP1_final_box = asterisks(
            OP1_Line1 + OP1_box_ExTable1 +
            OP1_Line2 + OP1_box_Example1 +
            OP1_Line3 + OP1_box_Example2 +
            OP1_Line4 + OP1_box_Example3 +
            OP1_Line5
        )

        for OP1line in OP1_final_box:
            print(OP1line)

    def Op2_Assignment():
        OP2_Line1 = [
            "",
            "",
            "                  I====================================================================================I",
            "                    I------------I------------>                            <------------I------------I",
            "                    I===> II <===I===============> ASSIGNMENT OPERATORS <===============I===> II <===I",
            "                    I------------I------------>                            <------------I------------I",
            "                  I====================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                     Assignment operators store a value in a variable.",
            "                 The basic one is =, and the others combine it with an arithmetic operation as a shortcut.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                1. The Assignment Operators",
            "",
            "                 Each shortcut changes the variable using its current value, so x += 10 means x = x + 10.",
            "                                    The table below uses x = 10 as the starting value.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        OP2_ExTable1 = [
            "",
            "                                            ASSIGNMENT OPERATORS                                              ",
            "",
            "",
            " ===========================================================================================================",
            " I         Operator        I               Example                I                Same As                 I",
            " ===========================================================================================================",
            " I            =            I                x = 10                I                 x = 10                 I",
            " I            +=           I               x += 10                I               x = x + 10               I",
            " I            -=           I               x -= 10                I               x = x - 10               I",
            " I            *=           I               x *= 10                I               x = x * 10               I",
            " I            /=           I               x /= 10                I               x = x / 10               I",
            " I           //=           I               x //= 10               I              x = x // 10               I",
            " I            %=           I               x %= 10                I               x = x % 10               I",
            " I           **=           I               x **= 10               I              x = x ** 10               I",
            " ===========================================================================================================",
            "",
        ]

        OP2_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                               2. Using Assignment Operators",
            "",
            "            The two programs below give the same result: x += 10 is simply a shorter way of writing x = x + 10.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        OP2_Example1 = [
            "",
            "                                      EXAMPLE FOR ASSIGNMENT OPERATORS                                        ",
            "",
            "",
            "x = 10",
            "print(\"The value of variable x is\", x)      # Output: The value of variable x is 10",
            "",
            "",
            "x = 10",
            "x = x + 10",
            "print(\"The value of variable x is\", x)      # Output: The value of variable x is 20",
            "",
            "",
            "x = 10",
            "x += 10",
            "print(\"The value of variable x is\", x)      # Output: The value of variable x is 20",
            "",
        ]

        OP2_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Confusing = with ==: The = operator stores a value, while == compares two values.",
            "               (See \"Relational Operators\" under \"3 - Operators\")",
            "",
            "        - Using it before creating the variable: x += 5 causes a NameError if x was never assigned.",
            "",
            "        - Spaces inside the operator: Write += with no space. x + = 5 causes a SyntaxError.",
            "",
            "        - Division changes the type: after x = 10, x /= 2 makes x equal to 5.0 (a float), not 5.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        OP2_box_ExTable1 = asterisks(OP2_ExTable1)
        OP2_box_Example1 = asterisks(OP2_Example1)

        OP2_final_box = asterisks(
            OP2_Line1 + OP2_box_ExTable1 +
            OP2_Line2 + OP2_box_Example1 +
            OP2_Line3
        )

        for OP2line in OP2_final_box:
            print(OP2line)

    def Op3_Relational():
        OP3_Line1 = [
            "",
            "",
            "                 I======================================================================================I",
            "                   I-------------I------------>                            <------------I-------------I",
            "                   I===> III <===I===============> RELATIONAL OPERATORS <===============I===> III <===I",
            "                   I-------------I------------>                            <------------I-------------I",
            "                 I======================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                        Relational operators compare two values and always give back True or False.",
            "                                            True and False are boolean values.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                1. The Relational Operators",
            "",
            "       The result of a comparison can be displayed, stored in a variable, or used to make decisions in your program.",
            "                                         (See \"Data Types\" under \"2 - Variables\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        OP3_ExTable1 = [
            "",
            "                                            RELATIONAL OPERATORS                                              ",
            "",
            "",
            " ===========================================================================================================",
            " I   Operator   I                Meaning                 I         Example          I        Result        I",
            " ===========================================================================================================",
            " I      >       I              Greater than              I          10 > 5          I         True         I",
            " I      >=      I        Greater than or equal to        I         10 >= 10         I         True         I",
            " I      <       I               Less than                I          10 < 5          I        False         I",
            " I      <=      I         Less than or equal to          I         10 <= 5          I        False         I",
            " I      ==      I                Equal to                I         10 == 10         I         True         I",
            " I      !=      I              Not equal to              I         10 != 10         I        False         I",
            " ===========================================================================================================",
            "",
        ]

        OP3_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                               2. Using Relational Operators",
            "",
            "                      Math on either side is calculated first, and then the two answers are compared.",
            "                         The == and != operators also work with text, so you can compare strings.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        OP3_Example1 = [
            "",
            "                                      EXAMPLE FOR RELATIONAL OPERATORS                                        ",
            "",
            "",
            "print(5 > 3)                 # Output: True",
            "print(5 >= 5)                # Output: True",
            "print(7 < 3)                 # Output: False",
            "print(2 <= 1)                # Output: False",
            "print(10 == 10)              # Output: True",
            "print(10 != 10)              # Output: False",
            "",
            "print(5 * 5 >= 25)           # Output: True (5 * 5 is calculated first)",
            "",
            "password = \"secret\"",
            "print(password == \"secret\")  # Output: True",
            "print(password != \"secret\")  # Output: False",
            "",
        ]

        OP3_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Using = to compare: x = 5 changes x, while x == 5 asks if x is equal to 5.",
            "",
            "        - Backwards symbols: Write >= and <= with the = last. => and =< cause a SyntaxError.",
            "",
            "        - Numbers in quotes: 5 == \"5\" is False because a number is never equal to text.",
            "               (See \"Type Casting\" under \"2 - Variables\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        OP3_box_ExTable1 = asterisks(OP3_ExTable1)
        OP3_box_Example1 = asterisks(OP3_Example1)

        OP3_final_box = asterisks(
            OP3_Line1 + OP3_box_ExTable1 +
            OP3_Line2 + OP3_box_Example1 +
            OP3_Line3
        )

        for OP3line in OP3_final_box:
            print(OP3line)

    def Op4_Logical():
        OP4_Line1 = [
            "",
            "",
            "                    I=================================================================================I",
            "                      I------------I------------>                         <------------I------------I",
            "                      I===> IV <===I===============> LOGICAL OPERATORS <===============I===> IV <===I",
            "                      I------------I------------>                         <------------I------------I",
            "                    I=================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                   Logical operators combine conditions, which are expressions that give True or False.",
            "                                      They are often used with relational operators.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                 1. The Logical Operators",
            "",
            "                                   Python has three logical operators: and, or, and not.",
            "                                         The table below shows what each one does.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        OP4_ExTable1 = [
            "",
            "                                              LOGICAL OPERATORS                                               ",
            "",
            "",
            " ===========================================================================================================",
            " I  Operator  I                 Description                  I         Example          I      Result      I",
            " ===========================================================================================================",
            " I    and     I   Returns True if both statements are true   I     5 > 3 and 10 > 5     I       True       I",
            " I     or     IReturns True if any of the statements is true I     5 > 3 or 10 < 5      I       True       I",
            " I    not     I             Reverses the result              I        not 5 > 3         I      False       I",
            " ===========================================================================================================",
            "",
        ]

        OP4_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                      2. Truth Tables",
            "",
            "                  A truth table lists every possible combination of True and False and shows the result.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        OP4_ExTable2 = [
            "",
            "                                                TRUTH TABLES                                                  ",
            "",
            "",
            " ===========================================================================================================",
            " I            A            I            B            I         A and B          I          A or B          I",
            " ===========================================================================================================",
            " I          False          I          False          I          False           I          False           I",
            " I           True          I          False          I          False           I           True           I",
            " I          False          I           True          I          False           I           True           I",
            " I           True          I           True          I           True           I           True           I",
            " ===========================================================================================================",
            "",
            " ===========================================================================================================",
            " I                         A                          I                       not A                        I",
            " ===========================================================================================================",
            " I                       False                        I                        True                        I",
            " I                        True                        I                       False                        I",
            " ===========================================================================================================",
            "",
        ]

        OP4_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                3. Using Logical Operators",
            "",
            "          Each side of and / or is a full condition, and the comparisons are worked out before they are combined.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        OP4_Example1 = [
            "",
            "                                        EXAMPLE FOR LOGICAL OPERATORS                                         ",
            "",
            "",
            "print(5 * 5 >= 25 and 13 % 10 == 9 / 3)    # Output: True",
            "print(10 > 100 / 10 and 50 != 5 ** 2)      # Output: False",
            "",
            "print(10 >= 50 or 8 % 5 < 8)               # Output: True",
            "print(30 != 5 + 5 * 5 or 25 == 10 + 5)     # Output: False",
            "",
            "print(not 6 > 3 * 3)                       # Output: True",
            "print(not 50 >= 5 * 5 + 10)                # Output: False",
            "",
        ]

        OP4_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Repeating the variable: x > 5 and < 10 is a SyntaxError. Write the full condition: x > 5 and x < 10.",
            "",
            "        - Capital letters: and, or and not must be lowercase. AND, Or or NOT cause an error.",
            "",
            "        - Mixing and with or: and is checked before or, so use parentheses to make your meaning clear.",
            "               (See \"Operator Precedence\" under \"3 - Operators\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        OP4_box_ExTable1 = asterisks(OP4_ExTable1)
        OP4_box_ExTable2 = asterisks(OP4_ExTable2)
        OP4_box_Example1 = asterisks(OP4_Example1)

        OP4_final_box = asterisks(
            OP4_Line1 + OP4_box_ExTable1 +
            OP4_Line2 + OP4_box_ExTable2 +
            OP4_Line3 + OP4_box_Example1 +
            OP4_Line4
        )

        for OP4line in OP4_final_box:
            print(OP4line)

    def Op5_Precedence():
        OP5_Line1 = [
            "",
            "",
            "                    I=================================================================================I",
            "                      I-----------I------------>                           <------------I-----------I",
            "                      I===> V <===I===============> OPERATOR PRECEDENCE <===============I===> V <===I",
            "                      I-----------I------------>                           <------------I-----------I",
            "                    I=================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "              When an expression has more than one operator, Python must decide which one to evaluate first.",
            "                                         This order is called operator precedence.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                1. Order of Operator Types",
            "",
            "                              Python evaluates the operators in an expression in this order:",
            "",
            "                                                  1. Arithmetic Operators",
            "                                                  2. Relational Operators",
            "                                                   3. Logical Operators",
            "",
            "       The math is done first, then the answers are compared, and finally the logical operators combine the results.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        OP5_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                    2. Precedence Table",
            "",
            "                 The table lists the operators from highest priority (evaluated first) to lowest priority.",
            "                               Operators on the same level are evaluated from left to right.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        OP5_ExTable1 = [
            "",
            "                                             OPERATOR PRECEDENCE                                              ",
            "",
            "",
            " ===========================================================================================================",
            " I   Priority   I                Operator                I                       Name                      I",
            " ===========================================================================================================",
            " I      1       I                  ( )                   I                   Parentheses                   I",
            " I      2       I                   **                   I                  Exponentiation                 I",
            " I      3       I             *   /   //   %             IMultiplication, Division, Floor Division, ModulusI",
            " I      4       I                 +   -                  I              Addition, Subtraction              I",
            " I      5       I       >   >=   <   <=   ==   !=        I               Relational Operators              I",
            " I      6       I                  not                   I                   Logical NOT                   I",
            " I      7       I                  and                   I                   Logical AND                   I",
            " I      8       I                   or                   I                    Logical OR                   I",
            " ===========================================================================================================",
            "",
        ]

        OP5_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  3. Arithmetic Examples",
            "",
            "                           Parentheses always go first, so you can use them to change the order.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        OP5_Example1 = [
            "",
            "                                      EXAMPLE FOR ARITHMETIC PRECEDENCE                                       ",
            "",
            "",
            "print(5 + 5 * 5)                         # Output: 30",
            "# 5 * 5 = 25, then 5 + 25 = 30",
            "",
            "print(100 + 20 * 10 / 2 - 5)              # Output: 195.0",
            "# 20 * 10 = 200, 200 / 2 = 100.0, 100 + 100.0 = 200.0, 200.0 - 5 = 195.0",
            "",
            "print(85 - (12 + 3) + 23 % 10 * 5 / 2)    # Output: 77.5",
            "# (12 + 3) = 15, 23 % 10 = 3, 3 * 5 = 15, 15 / 2 = 7.5, 85 - 15 = 70, 70 + 7.5 = 77.5",
            "",
            "print(5 + 5 ** 3 // 10 * 3 - 15)          # Output: 26",
            "# 5 ** 3 = 125, 125 // 10 = 12, 12 * 3 = 36, 5 + 36 = 41, 41 - 15 = 26",
            "",
        ]

        OP5_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                             4. Relational & Logical Examples",
            "",
            "                         Math is done first, then the comparisons, and last the logical operators.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        OP5_Example2 = [
            "",
            "                                EXAMPLE FOR RELATIONAL AND LOGICAL PRECEDENCE                                 ",
            "",
            "",
            "print(5 * 5 >= 25 and 13 % 10 == 9 / 3)   # Output: True",
            "# 25 >= 25 is True, 3 == 3.0 is True, True and True is True",
            "",
            "print(30 != 5 + 5 * 5 or 25 == 10 + 5)    # Output: False",
            "# 30 != 30 is False, 25 == 15 is False, False or False is False",
            "",
            "print(not 6 > 3 * 3)                      # Output: True",
            "# 6 > 9 is False, not False is True",
            "",
        ]

        OP5_Line5 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Multiplication before addition: 5 + 5 * 5 is 30, not 50. Use (5 + 5) * 5 to get 50.",
            "",
            "        - Same level, left to right: 100 / 10 * 2 is 20.0, not 5.0, because / and * share a level.",
            "",
            "        - When unsure, use parentheses: they always go first and make the order easy to read.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        OP5_box_ExTable1 = asterisks(OP5_ExTable1)
        OP5_box_Example1 = asterisks(OP5_Example1)
        OP5_box_Example2 = asterisks(OP5_Example2)

        OP5_final_box = asterisks(
            OP5_Line1 +
            OP5_Line2 +
            OP5_box_ExTable1 +
            OP5_Line3 +
            OP5_box_Example1 +
            OP5_Line4 +
            OP5_box_Example2 +
            OP5_Line5
        )

        for OP5line in OP5_final_box:
            print(OP5line)

    while True:
        Operators_Choice = show_menu(Operators_Submenu).lower()

        if Operators_Choice in ["1", "arithmetic operators", "arithmetic"]:
            print("\n", chose(), "1 - Arithmetic Operators\n")
            Op1_Arithmetic()
            print("\n", current(), "\t1 - Arithmetic Operators")

        elif Operators_Choice in ["2", "assignment operators", "assignment"]:
            print("\n", chose(), "2 - Assignment Operators\n")
            Op2_Assignment()
            print("\n", current(), "\t2 - Assignment Operators")

        elif Operators_Choice in ["3", "relational operators", "relational"]:
            print("\n", chose(), "3 - Relational Operators\n")
            Op3_Relational()
            print("\n", current(), "\t3 - Relational Operators")

        elif Operators_Choice in ["4", "logical operators", "logical"]:
            print("\n", chose(), "4 - Logical Operators\n")
            Op4_Logical()
            print("\n", current(), "\t4 - Logical Operators")

        elif Operators_Choice in ["5", "operator precedence", "precedence"]:
            print("\n", chose(), "5 - Operator Precedence\n")
            Op5_Precedence()
            print("\n", current(), "\t5 - Operator Precedence")

        elif Operators_Choice in ["6", "return to main menu", "return"]:
            print("\n\nReturning to Main Menu...\n")
            break

        else:
            print("\n\nInvalid Input, Please Try again.\n")


def Conditionals():
    Cond_Submenu = (
        "\n•————————————————————————————————————————————————•\n\n"
        "\tCONDITIONALS\n"
        "\t1 - if Statement\n"
        "\t2 - if-else Statement\n"
        "\t3 - if-elif-else Chain\n"
        "\t4 - Nested Conditionals\n"
        "\t5 - Return to Main Menu\n"
        "\n•————————————————————————————————————————————————•\n"
    )

    def Cond1_If():
        CD1_Line1 = [
            "",
            "",
            "                       I==========================================================================I",
            "                         I-----------I------------>                    <------------I-----------I",
            "                         I===> I <===I===============> IF STATEMENT <===============I===> I <===I",
            "                         I-----------I------------>                    <------------I-----------I",
            "                       I==========================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "               A selection statement lets your program choose which statements to run based on a condition.",
            "                       The if statement runs a block of statements only when its condition is True.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                    1. The if Statement",
            "",
            "      The condition is an expression that gives True or False, such as a comparison or one that uses and / or / not.",
            "                   If the condition is False, Python skips the block and moves on to the next statement.",
            "                        (See \"Relational Operators\" and \"Logical Operators\" under \"3 - Operators\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        CD1_Example1 = [
            "",
            "                                         SYNTAX FOR THE if STATEMENT                                          ",
            "",
            "",
            "if condition:",
            "    statement 1",
            "    statement 2",
            "",
            "# The colon (:) after the condition is required",
            "# The indented statements are the block that runs when the condition is True",
            "",
        ]

        CD1_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                      2. Indentation",
            "",
            "                Indentation is very important in Python: it shows which statements belong to the if block.",
            "        Indented statements run only if the condition is True. A statement at the same level as the if always runs.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        CD1_Example2 = [
            "",
            "                                           EXAMPLE FOR INDENTATION                                            ",
            "",
            "",
            "age = 20",
            "",
            "if age >= 18:",
            "    print(\"You are an adult\")        # Output: You are an adult",
            "    print(\"You may vote\")            # Output: You may vote",
            "",
            "print(\"Thank you\")                   # Output: Thank you (always runs)",
            "",
            "# If age were 15, only Thank you would be displayed",
            "",
        ]

        CD1_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                              3. The in Operator and range()",
            "",
            "         The in operator checks if a value is found in a group of values, and range() creates a group of numbers.",
            "                         range(13, 20) covers 13 up to 19, because the stop value is not included.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        CD1_Example3 = [
            "",
            "                                         EXAMPLE FOR in AND range()                                           ",
            "",
            "",
            "age = 15",
            "",
            "if age in range(13, 20):",
            "    print(\"You are a teenager\")      # Output: You are a teenager",
            "",
            "# The same condition written with a logical operator",
            "",
            "if age >= 13 and age < 20:",
            "    print(\"You are a teenager\")      # Output: You are a teenager",
            "",
        ]

        CD1_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Missing colon: if age >= 18 without the : at the end causes a SyntaxError.",
            "",
            "        - Forgetting to indent: The statements under the if must be indented, or Python raises an IndentationError.",
            "",
            "        - Using = instead of ==: if x = 5: causes a SyntaxError. Use == to compare.",
            "               (See \"Relational Operators\" under \"3 - Operators\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        CD1_box1 = asterisks(CD1_Example1)
        CD1_box2 = asterisks(CD1_Example2)
        CD1_box3 = asterisks(CD1_Example3)

        CD1_final_box = asterisks(
            CD1_Line1 + CD1_box1 +
            CD1_Line2 + CD1_box2 +
            CD1_Line3 + CD1_box3 +
            CD1_Line4
        )

        for CD1line in CD1_final_box:
            print(CD1line)

    def Cond2_IfElse():
        CD2_Line1 = [
            "",
            "",
            "                    I=================================================================================I",
            "                      I------------I------------>                         <------------I------------I",
            "                      I===> II <===I===============> IF-ELSE STATEMENT <===============I===> II <===I",
            "                      I------------I------------>                         <------------I------------I",
            "                    I=================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                     The if-else statement chooses between two paths.",
            "                        If the condition is True the if block runs; otherwise the else block runs.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                 1. The if-else Statement",
            "",
            "                       The else part has no condition: it runs only when the if condition is False.",
            "                The else part is optional. Use it when you want to do something if the condition is False.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        CD2_Example1 = [
            "",
            "                                      SYNTAX FOR THE if-else STATEMENT                                        ",
            "",
            "",
            "if condition:",
            "    statements to run if the condition is True",
            "else:",
            "    statements to run if the condition is False",
            "",
        ]

        CD2_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                     2. Using if-else",
            "",
            "                    A statement at the same level as the if-else runs no matter which block was chosen.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        CD2_Example2 = [
            "",
            "                                      EXAMPLE FOR THE if-else STATEMENT                                       ",
            "",
            "",
            "password = input(\"Enter password : \")",
            "",
            "if password == \"secret\":",
            "    print(\"Access granted\")",
            "    print(\"Enjoy using the system\")",
            "else:",
            "    print(\"Incorrect password, access denied\")",
            "",
            "print(\"Thank you\")",
            "",
            "# If the user enters secret:",
            "#   Access granted",
            "#   Enjoy using the system",
            "#   Thank you",
            "",
            "# If the user enters anything else:",
            "#   Incorrect password, access denied",
            "#   Thank you",
            "",
        ]

        CD2_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  3. Checking Even or Odd",
            "",
            "      The modulus operator (%) is often used in conditions. A number is even if dividing it by 2 leaves no remainder.",
            "                                    (See \"Arithmetic Operators\" under \"3 - Operators\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        CD2_Example3 = [
            "",
            "                                           EXAMPLE FOR EVEN OR ODD                                            ",
            "",
            "",
            "number = 7",
            "",
            "if number % 2 == 0:",
            "    print(\"Even number\")",
            "else:",
            "    print(\"Odd number\")              # Output: Odd number",
            "",
        ]

        CD2_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - A condition on else: else age < 18: causes a SyntaxError. The else part never has a condition.",
            "",
            "        - Misaligned else: The else must line up with its if. An else that is indented differently causes an error.",
            "",
            "        - Missing colon: Both if condition: and else: need a colon at the end.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        CD2_box1 = asterisks(CD2_Example1)
        CD2_box2 = asterisks(CD2_Example2)
        CD2_box3 = asterisks(CD2_Example3)

        CD2_final_box = asterisks(
            CD2_Line1 + CD2_box1 +
            CD2_Line2 + CD2_box2 +
            CD2_Line3 + CD2_box3 +
            CD2_Line4
        )

        for CD2line in CD2_final_box:
            print(CD2line)

    def Cond3_IfElifElse():
        CD3_Line1 = [
            "",
            "",
            "                  I====================================================================================I",
            "                    I-------------I------------>                          <------------I-------------I",
            "                    I===> III <===I===============> IF-ELIF-ELSE CHAIN <===============I===> III <===I",
            "                    I-------------I------------>                          <------------I-------------I",
            "                  I====================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                          Use the if-elif-else chain when there are more than two possible paths.",
            "                            The elif part (short for else if) lets you test another condition.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                 1. The if-elif-else Chain",
            "",
            "          Python checks the conditions from top to bottom and runs only the first block whose condition is True.",
            "         The remaining blocks are skipped. The final else is optional and runs if none of the conditions are True.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        CD3_Example1 = [
            "",
            "                                      SYNTAX FOR THE if-elif-else CHAIN                                       ",
            "",
            "",
            "if condition 1:",
            "    statements to run if condition 1 is True",
            "elif condition 2:",
            "    statements to run if condition 2 is True",
            "elif condition 3:",
            "    statements to run if condition 3 is True",
            "else:",
            "    statements to run if none of the conditions are True",
            "",
        ]

        CD3_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                   2. Using if-elif-else",
            "",
            "             The in operator with range() and the logical operators can both be used to build the conditions.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        CD3_Example2 = [
            "",
            "                                     EXAMPLE FOR THE if-elif-else CHAIN                                       ",
            "",
            "",
            "age = int(input(\"Enter your age : \"))",
            "",
            "if age in range(1, 13):",
            "    print(\"You're a kiddo\")",
            "elif age in range(13, 20):",
            "    print(\"You're a teenager\")",
            "elif age >= 20 and age < 60:",
            "    print(\"You're an adult\")",
            "elif age >= 60:",
            "    print(\"You're a senior citizen\")",
            "else:",
            "    print(\"Invalid age\")",
            "",
            "# If the user enters 8:   You're a kiddo",
            "# If the user enters 25:  You're an adult",
            "# If the user enters 0:   Invalid age",
            "",
        ]

        CD3_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  3. Only One Block Runs",
            "",
            "                 Once a condition is True, Python runs that block and skips every remaining elif and else.",
            "           In the example below, 85 is greater than 75 and also greater than 60, but only the first match runs.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        CD3_Example3 = [
            "",
            "                                     EXAMPLE FOR ONLY ONE BLOCK RUNNING                                       ",
            "",
            "",
            "grade = 85",
            "",
            "if grade >= 90:",
            "    print(\"Excellent\")",
            "elif grade >= 75:",
            "    print(\"You passed\")              # Output: You passed",
            "elif grade >= 60:",
            "    print(\"Almost there\")            # Skipped, even though 85 >= 60 is True",
            "else:",
            "    print(\"You failed\")",
            "",
        ]

        CD3_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Order matters: Checking grade >= 60 before grade >= 90 means the 90 block can never run.",
            "",
            "        - Gaps between conditions: With age < 60 and age > 60, exactly 60 matches neither. Use >= to avoid gaps.",
            "",
            "        - Writing else if: Python uses the single word elif. else if causes a SyntaxError.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        CD3_box1 = asterisks(CD3_Example1)
        CD3_box2 = asterisks(CD3_Example2)
        CD3_box3 = asterisks(CD3_Example3)

        CD3_final_box = asterisks(
            CD3_Line1 + CD3_box1 +
            CD3_Line2 + CD3_box2 +
            CD3_Line3 + CD3_box3 +
            CD3_Line4
        )

        for CD3line in CD3_final_box:
            print(CD3line)

    def Cond4_Nested():
        CD4_Line1 = [
            "",
            "",
            "                   I===================================================================================I",
            "                     I------------I------------>                           <------------I------------I",
            "                     I===> IV <===I===============> NESTED CONDITIONALS <===============I===> IV <===I",
            "                     I------------I------------>                           <------------I------------I",
            "                   I===================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "               A nested conditional is a conditional statement placed inside another conditional statement.",
            "                    The inner statement is checked only when the outer condition lets Python reach it.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  1. Nesting a Statement",
            "",
            "        Each level of nesting is indented further, so the indentation shows which block each statement belongs to.",
            "                        You can nest if, if-else and if-elif-else statements as deeply as you need.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        CD4_Example1 = [
            "",
            "                                       SYNTAX FOR NESTED CONDITIONALS                                         ",
            "",
            "",
            "if outer condition:",
            "    if inner condition:",
            "        statements to run if both conditions are True",
            "    else:",
            "        statements to run if only the outer condition is True",
            "else:",
            "    statements to run if the outer condition is False",
            "",
        ]

        CD4_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                               2. Using Nested Conditionals",
            "",
            "          The password is checked only if the username is correct. Each else lines up with the if it belongs to.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        CD4_Example2 = [
            "",
            "                                       EXAMPLE FOR NESTED CONDITIONALS                                        ",
            "",
            "",
            "username = \"admin\"",
            "password = \"abc\"",
            "",
            "if username == \"admin\":",
            "    if password == \"secret\":",
            "        print(\"Access granted\")",
            "    else:",
            "        print(\"Incorrect password\")  # Output: Incorrect password",
            "else:",
            "    print(\"Unknown user\")",
            "",
        ]

        CD4_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  3. Nested or Combined?",
            "",
            "            When there is only one outcome for several conditions, a logical operator is shorter than nesting.",
            "                          Use nesting when each level needs its own else or a different message.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        CD4_Example3 = [
            "",
            "                                      EXAMPLE FOR COMBINING CONDITIONS                                        ",
            "",
            "",
            "if username == \"admin\" and password == \"secret\":",
            "    print(\"Access granted\")",
            "else:",
            "    print(\"Access denied\")           # Output: Access denied (with the values above)",
            "",
        ]

        CD4_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Indentation levels: Each inner block must be indented further than the statement above it.",
            "",
            "        - Mismatched else: An else belongs to the closest if at the same indentation level.",
            "",
            "        - Too much nesting: Deeply nested code is hard to read. Use and, or or elif when they make it simpler.",
            "               (See \"Logical Operators\" under \"3 - Operators\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        CD4_box1 = asterisks(CD4_Example1)
        CD4_box2 = asterisks(CD4_Example2)
        CD4_box3 = asterisks(CD4_Example3)

        CD4_final_box = asterisks(
            CD4_Line1 + CD4_box1 +
            CD4_Line2 + CD4_box2 +
            CD4_Line3 + CD4_box3 +
            CD4_Line4
        )

        for CD4line in CD4_final_box:
            print(CD4line)

    while True:
        Cond_Choice = show_menu(Cond_Submenu).lower()

        if Cond_Choice in ["1", "if statement", "if"]:
            print("\n", chose(), "1 - if Statement\n")
            Cond1_If()
            print("\n", current(), "\t1 - if Statement")

        elif Cond_Choice in ["2", "if-else statement", "if-else", "if else"]:
            print("\n", chose(), "2 - if-else Statement\n")
            Cond2_IfElse()
            print("\n", current(), "\t2 - if-else Statement")

        elif Cond_Choice in ["3", "if-elif-else chain", "if-elif-else", "if elif else"]:
            print("\n", chose(), "3 - if-elif-else Chain\n")
            Cond3_IfElifElse()
            print("\n", current(), "\t3 - if-elif-else Chain")

        elif Cond_Choice in ["4", "nested conditionals", "nested"]:
            print("\n", chose(), "4 - Nested Conditionals\n")
            Cond4_Nested()
            print("\n", current(), "\t4 - Nested Conditionals")

        elif Cond_Choice in ["5", "return to main menu", "return"]:
            print("\n\nReturning to Main Menu...\n")
            break

        else:
            print("\n\nInvalid Input, Please Try again.\n")


def Loops():
    Loops_Submenu = (
        "\n•————————————————————————————————————————————————•\n\n"
        "\tLOOPS\n"
        "\t1 - while Loop\n"
        "\t2 - for Loop\n"
        "\t3 - Nested Loops\n"
        "\t4 - Loop Control (break/continue)\n"
        "\t5 - Return to Main Menu\n"
        "\n•————————————————————————————————————————————————•\n"
    )

    def Loops1_While():
        LP1_Line1 = [
            "",
            "",
            "                        I========================================================================I",
            "                          I-----------I------------>                  <------------I-----------I",
            "                          I===> I <===I===============> WHILE LOOP <===============I===> I <===I",
            "                          I-----------I------------>                  <------------I-----------I",
            "                        I========================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                 A loop repeats a block of statements. The while loop bases the repetition on a condition.",
            "                                  It keeps looping for as long as the condition is True.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                     1. The while Loop",
            "",
            "        Python checks the condition before every pass. If it is True, the block runs and then Python checks again.",
            "                When the condition becomes False, the loop ends and the program continues after the block.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        LP1_Example1 = [
            "",
            "                                          SYNTAX FOR THE while LOOP                                           ",
            "",
            "",
            "while condition:",
            "    statement 1",
            "    statement 2",
            "",
            "# Something inside the block must eventually make the condition False, or the loop never ends",
            "",
        ]

        LP1_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  2. Counting with while",
            "",
            " A common pattern is a counter variable: set it before the loop, test it in the condition, and change it inside the loop.",
            "                                    (See \"Assignment Operators\" under \"3 - Operators\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        LP1_Example2 = [
            "",
            "                                            EXAMPLE FOR COUNTING                                              ",
            "",
            "",
            "count = 1",
            "",
            "while count <= 5:",
            "    print(\"Count is\", count)",
            "    count += 1",
            "",
            "print(\"Done\")",
            "",
            "# Output:",
            "#   Count is 1",
            "#   Count is 2",
            "#   Count is 3",
            "#   Count is 4",
            "#   Count is 5",
            "#   Done",
            "",
        ]

        LP1_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                           3. Repeating Until the Input Is Right",
            "",
            "                      The while loop is ideal when you do not know how many times the loop will run.",
            "                            Here, the loop repeats until the user enters the correct password.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        LP1_Example3 = [
            "",
            "                                     EXAMPLE FOR REPEATING UNTIL CORRECT                                      ",
            "",
            "",
            "password = \"\"",
            "",
            "while password != \"secret\":",
            "    password = input(\"Enter password : \")",
            "",
            "print(\"Access granted\")",
            "",
            "# If the user enters abc and then secret:",
            "#   Enter password : abc",
            "#   Enter password : secret",
            "#   Access granted",
            "",
        ]

        LP1_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Infinite loops: If nothing makes the condition False, the loop never ends. Press Ctrl + C to stop it.",
            "",
            "        - Forgetting to update: Leaving out count += 1 above keeps count at 1 forever.",
            "",
            "        - A False start: If the condition is False the first time Python checks it, the block never runs.",
            "",
            "        - Off by one: count < 5 stops after 4, while count <= 5 stops after 5.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        LP1_box_Example1 = asterisks(LP1_Example1)
        LP1_box_Example2 = asterisks(LP1_Example2)
        LP1_box_Example3 = asterisks(LP1_Example3)

        LP1_final_box = asterisks(
            LP1_Line1 +
            LP1_box_Example1 +
            LP1_Line2 +
            LP1_box_Example2 +
            LP1_Line3 +
            LP1_box_Example3 +
            LP1_Line4
        )

        for LP1line in LP1_final_box:
            print(LP1line)

    def Loops2_For():
        LP2_Line1 = [
            "",
            "",
            "                        I========================================================================I",
            "                          I------------I------------>                <------------I------------I",
            "                          I===> II <===I===============> FOR LOOP <===============I===> II <===I",
            "                          I------------I------------>                <------------I------------I",
            "                        I========================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                  The for loop is used when the number of loops is known.",
            "                                 On every pass, the current value is stored in a variable.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                      1. The for Loop",
            "",
            "                            The range() function creates the series of numbers to loop through.",
            "                              range(5) gives the numbers 0 to 4, so the loop runs five times.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        LP2_Example1 = [
            "",
            "                                          EXAMPLE FOR THE for LOOP                                            ",
            "",
            "",
            "for i in range(5):",
            "    print(\"Some text\")",
            "",
            "# Output: Some text (displayed five times)",
            "",
            "",
            "for x in range(5):",
            "    print(\"The value of variable is\", x)",
            "",
            "# Output:",
            "#   The value of variable is 0",
            "#   The value of variable is 1",
            "#   The value of variable is 2",
            "#   The value of variable is 3",
            "#   The value of variable is 4",
            "",
        ]

        LP2_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  2. Start, Stop and Step",
            "",
            "                              range() can take up to three values: range(start, stop, step).",
            "              The loop stops before the stop value, and the step is how much the number changes on each pass.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        LP2_ExTable1 = [
            "",
            "                                                RANGE() FORMS                                                 ",
            "",
            "",
            " ===========================================================================================================",
            " I             Form             I                Meaning                 I         Numbers Produced        I",
            " ===========================================================================================================",
            " I           range(5)           I       Start at 0, stop before 5        I          0, 1, 2, 3, 4          I",
            " I         range(1, 6)          I       Start at 1, stop before 6        I          1, 2, 3, 4, 5          I",
            " I       range(1, 10, 2)        I         Start at 1, step of 2          I          1, 3, 5, 7, 9          I",
            " I       range(10, 0, -2)       I      Start at 10, count down by 2      I          10, 8, 6, 4, 2         I",
            " ===========================================================================================================",
            "",
        ]

        LP2_Example2 = [
            "",
            "                                      EXAMPLE FOR START, STOP AND STEP                                        ",
            "",
            "",
            "for x in range(1, 10, 2):",
            "    print(x)",
            "",
            "# Output: 1, 3, 5, 7, 9 (one number per line)",
            "",
        ]

        LP2_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                    3. Sum and Average",
            "",
            "          A for loop is perfect for repeating something a fixed number of times, such as accepting five numbers.",
            "                                   The variable total collects the sum as the loop runs.",
            "                                        (See \"Type Casting\" under \"2 - Variables\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        LP2_Example3 = [
            "",
            "                                         EXAMPLE FOR SUM AND AVERAGE                                          ",
            "",
            "",
            "total = 0",
            "",
            "for x in range(1, 6):",
            "    n = int(input(\"Enter number \" + str(x) + \" : \"))",
            "    total += n",
            "",
            "print(\"Sum is\", total)",
            "print(\"Average is\", total / 5)",
            "",
            "# If the user enters 10, 20, 30, 40 and 50:",
            "#   Sum is 150",
            "#   Average is 30.0",
            "",
        ]

        LP2_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - The stop value is excluded: range(5) ends at 4. Use range(1, 6) to reach 5.",
            "",
            "        - Whole numbers only: range(2.5) causes a TypeError. Convert input with int() first.",
            "",
            "        - Missing colon or indent: for x in range(5) needs a colon, and the loop block must be indented.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        LP2_box_Example1 = asterisks(LP2_Example1)
        LP2_box_ExTable1 = asterisks(LP2_ExTable1)
        LP2_box_Example2 = asterisks(LP2_Example2)
        LP2_box_Example3 = asterisks(LP2_Example3)

        LP2_final_box = asterisks(
            LP2_Line1 +
            LP2_box_Example1 +
            LP2_Line2 +
            LP2_box_ExTable1 +
            LP2_box_Example2 +
            LP2_Line3 +
            LP2_box_Example3 +
            LP2_Line4
        )

        for LP2line in LP2_final_box:
            print(LP2line)

    def Loops3_Nested():
        LP3_Line1 = [
            "",
            "",
            "                     I==============================================================================I",
            "                       I-------------I------------>                    <------------I-------------I",
            "                       I===> III <===I===============> NESTED LOOPS <===============I===> III <===I",
            "                       I-------------I------------>                    <------------I-------------I",
            "                     I==============================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                    A nested loop is a loop placed inside another loop.",
            "                            The inner loop runs completely every time the outer loop runs once.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                     1. Nesting Loops",
            "",
            "      If the outer loop runs 3 times and the inner loop runs 4 times, the inner block runs 3 x 4 = 12 times in total.",
            "                             The inner loop is indented one level further than the outer loop.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        LP3_Example1 = [
            "",
            "                                           SYNTAX FOR NESTED LOOPS                                            ",
            "",
            "",
            "for outer in range(...):",
            "    for inner in range(...):",
            "        statements that run on every inner pass",
            "    statements that run once per outer pass",
            "",
        ]

        LP3_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                 2. A Multiplication Table",
            "",
            "                     The row loop runs three times, and for each row the column loop runs three times.",
            "                    end=\" \" keeps the numbers on one line, and the empty print() then starts a new row.",
            "                                         (See \"End\" under \"1 - Print Statements\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        LP3_Example2 = [
            "",
            "                                     EXAMPLE FOR A MULTIPLICATION TABLE                                       ",
            "",
            "",
            "for row in range(1, 4):",
            "    for col in range(1, 4):",
            "        print(row * col, end=\" \")",
            "    print()",
            "",
            "# Output:",
            "#   1 2 3",
            "#   2 4 6",
            "#   3 6 9",
            "",
        ]

        LP3_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                   3. Building a Pattern",
            "",
            "             The inner loop can depend on the outer loop's variable, so each row can have a different length.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        LP3_Example3 = [
            "",
            "                                       EXAMPLE FOR BUILDING A PATTERN                                         ",
            "",
            "",
            "for row in range(1, 5):",
            "    for star in range(row):",
            "        print(\"*\", end=\"\")",
            "    print()",
            "",
            "# Output:",
            "#   *",
            "#   **",
            "#   ***",
            "#   ****",
            "",
        ]

        LP3_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Indentation decides the loop: A print() lined up with the inner loop runs on every inner pass, not per row.",
            "",
            "        - Reusing a variable name: Using i for both loops makes the inner loop overwrite the outer one. Use two names.",
            "",
            "        - Too many passes: Two loops of 100 run 10,000 times, so large nested loops can take a long time.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        LP3_box_Example1 = asterisks(LP3_Example1)
        LP3_box_Example2 = asterisks(LP3_Example2)
        LP3_box_Example3 = asterisks(LP3_Example3)

        LP3_final_box = asterisks(
            LP3_Line1 +
            LP3_box_Example1 +
            LP3_Line2 +
            LP3_box_Example2 +
            LP3_Line3 +
            LP3_box_Example3 +
            LP3_Line4
        )

        for LP3line in LP3_final_box:
            print(LP3line)

    def Loops4_Control():
        LP4_Line1 = [
            "",
            "",
            "                      I============================================================================I",
            "                        I------------I------------>                    <------------I------------I",
            "                        I===> IV <===I===============> LOOP CONTROL <===============I===> IV <===I",
            "                        I------------I------------>                    <------------I------------I",
            "                      I============================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                 Loop control statements change the normal flow of a loop.",
            "                        Python has two: break and continue. They work in both while and for loops.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  1. The break Statement",
            "",
            "            The break statement ends the loop immediately and skips the remaining statements in the loop block.",
            "             It is often used with while True, a loop that is always True, to stop it once a condition is met.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        LP4_Example1 = [
            "",
            "                                              EXAMPLE FOR break                                               ",
            "",
            "",
            "total = 0",
            "",
            "while True:",
            "    n = input(\"Enter a number (press Enter to stop) : \")",
            "    if n == \"\":",
            "        break",
            "    total += int(n)",
            "",
            "print(\"Total is\", total)",
            "",
            "# If the user enters 10, 20 and 5, and then presses Enter:",
            "#   Total is 35",
            "",
        ]

        LP4_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                 2. The continue Statement",
            "",
            "    The continue statement jumps straight back to the top of the loop and skips the remaining statements in the block.",
            "                                        Unlike break, the loop itself keeps going.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        LP4_Example2 = [
            "",
            "                                            EXAMPLE FOR continue                                              ",
            "",
            "",
            "for x in range(1, 6):",
            "    if x == 3:",
            "        continue",
            "    print(x)",
            "",
            "# Output: 1, 2, 4, 5 (the number 3 is skipped)",
            "",
        ]

        LP4_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  3. Putting It Together",
            "",
            "              This program uses both statements: an empty input ends the loop, and an input of 0 is skipped.",
            "             It then displays the count, the total, the highest number, and how many numbers were even or odd.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        LP4_Example3 = [
            "",
            "                                       EXAMPLE FOR break AND continue                                         ",
            "",
            "",
            "x = 1",
            "total = 0",
            "high = 0",
            "even = 0",
            "odd = 0",
            "",
            "while True:",
            "    n = input(\"Enter Number \" + str(x) + \" -> \")",
            "    if n == \"\":",
            "        break",
            "    elif int(n) == 0:",
            "        continue",
            "    total = total + int(n)",
            "    if int(n) % 2 == 0:",
            "        even += 1",
            "    else:",
            "        odd += 1",
            "    if int(n) > high:",
            "        high = int(n)",
            "    x += 1",
            "",
            "print(\"\\nNumber of input is\", x - 1)",
            "print(\"Total input is\", total)",
            "print(\"Highest input is\", high)",
            "print(\"Count of even number inputs\", even)",
            "print(\"Count of odd number inputs\", odd)",
            "",
            "# Sample run:",
            "#   Enter Number 1 -> 6",
            "#   Enter Number 2 -> 78",
            "#   Enter Number 3 -> 43",
            "#   Enter Number 4 -> 10",
            "#   Enter Number 5 -> 33",
            "#   Enter Number 6 -> 0        (skipped by continue)",
            "#   Enter Number 6 ->          (Enter pressed, break ends the loop)",
            "#",
            "#   Number of input is 5",
            "#   Total input is 170",
            "#   Highest input is 78",
            "#   Count of even number inputs 3",
            "#   Count of odd number inputs 2",
            "",
        ]

        LP4_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Skipping the update: In a while loop, change the counter before continue, or the loop can repeat forever.",
            "",
            "        - Only the nearest loop: break ends just the loop it is inside. An outer loop keeps going.",
            "",
            "        - Outside a loop: break or continue used outside a loop causes a SyntaxError.",
            "",
            "        - Mixing them up: break ends the whole loop, while continue only skips to the next pass.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        LP4_box_Example1 = asterisks(LP4_Example1)
        LP4_box_Example2 = asterisks(LP4_Example2)
        LP4_box_Example3 = asterisks(LP4_Example3)

        LP4_final_box = asterisks(
            LP4_Line1 +
            LP4_box_Example1 +
            LP4_Line2 +
            LP4_box_Example2 +
            LP4_Line3 +
            LP4_box_Example3 +
            LP4_Line4
        )

        for LP4line in LP4_final_box:
            print(LP4line)

    while True:
        Loops_Choice = show_menu(Loops_Submenu).lower()

        if Loops_Choice in ["1", "while loop", "while"]:
            print("\n", chose(), "1 - while Loop\n")
            Loops1_While()
            print("\n", current(), "\t1 - while Loop")

        elif Loops_Choice in ["2", "for loop", "for"]:
            print("\n", chose(), "2 - for Loop\n")
            Loops2_For()
            print("\n", current(), "\t2 - for Loop")

        elif Loops_Choice in ["3", "nested loops", "nested"]:
            print("\n", chose(), "3 - Nested Loops\n")
            Loops3_Nested()
            print("\n", current(), "\t3 - Nested Loops")

        elif Loops_Choice in ["4", "loop control (break/continue)", "loop control", "break/continue", "break", "continue"]:
            print("\n", chose(), "4 - Loop Control (break/continue)\n")
            Loops4_Control()
            print("\n", current(), "\t4 - Loop Control (break/continue)")

        elif Loops_Choice in ["5", "return to main menu", "return"]:
            print("\n\nReturning to Main Menu...\n")
            break

        else:
            print("\n\nInvalid Input, Please Try again.\n")


def List():
    List_Submenu = (
        "\n•————————————————————————————————————————————————•\n\n"
        "\tLISTS\n"
        "\t1 - Creating & Accessing Lists\n"
        "\t2 - Modifying Lists (append, insert, remove)\n"
        "\t3 - List Slicing\n"
        "\t4 - List Methods & Sorting\n"
        "\t5 - Return to Main Menu\n"
        "\n•————————————————————————————————————————————————•\n"
    )
    
    def List1_CreatingAndAccessing():
        L1_Line1 = [
            "",
            "",
            "                I========================================================================================I",
            "                  I-----------I------------>                                  <------------I-----------I",
            "                  I===> I <===I===============> CREATING & ACCESSING LISTS <===============I===> I <===I",
            "                  I-----------I------------>                                  <------------I-----------I",
            "                I========================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "              A list in Python is a built-in data structure used to store multiple items in a single variable",
            "",
            "                  Lists are:",
            "                  - ordered, ",
            "                  - changeable (mutable), and",
            "                  - allow duplicate values inside square brackets [].",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                   1. Creating a List",
            "",
            "                        You create a list by placing comma-separated items inside square brackets [].",
            "           A list can hold strings, numbers, booleans, or even a mix of different data types all at the same time.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        L1_Example1 = [
            "",
            "                                         EXAMPLE FOR CREATING LISTS                                           ",
            "",
            "",
            "fruits = [\"apple\", \"banana\", \"cherry\"]        # List of strings",
            "numbers = [10, 20, 30, 40]                    # List of integers",
            "mixed = [\"Hello\", 42, True, 3.14]             # Mixed data types",
            "empty_list = []                               # Empty list",
            "",
            "print(fruits)                                 # Output: ['apple', 'banana', 'cherry']",
            "print(type(fruits))                           # Output: <class 'list'>",
            "",
        ]

        L1_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            2. Accessing List Items (Indexing)",
            "",
            "           List items are indexed, meaning each item has a numbered position. Python uses zero-based indexing,",
            "              so the first item is always at index 0. You can also use negative indexing to count backward",
            "                                                 from the end of the list.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        L1_ExTable1 = [
            "",
            "                                           LIST INDEXING REFERENCE                                            ",
            "",
            "",
            "                                   fruits = [\"apple\", \"banana\", \"cherry\"]",
            "",
            "============================================================================================================",
            " I   Index    I        Position         I            Example             I             Result             I",
            "============================================================================================================",
            " I     0      I       First item        I          fruits[0]             I             \"apple\"            I",
            " I     1      I       Second item       I          fruits[1]             I             \"banana\"           I",
            " I    -1      I        Last item        I          fruits[-1]            I             \"cherry\"           I",
            " I    -2      I      Second to last     I          fruits[-2]            I             \"banana\"           I",
            "============================================================================================================",
            "",
            "# Accessing an index that does not exist (like fruits[5]) will raise an IndexError.",
            "",
        ]

        L1_box1 = asterisks(L1_Example1)
        L1_box2 = asterisks(L1_ExTable1)
        L1_final_box = asterisks(L1_Line1 + L1_box1 + L1_Line2 + L1_box2 + [""] + [""])

        for L1line in L1_final_box:
            print(L1line)


    def List2_ModifyingLists():
        L2_Line1 = [
            "",
            "",
            "                    I===============================================================================I",
            "                      I------------I------------>                       <------------I------------I",
            "                      I===> II <===I===============> MODIFYING LISTS <===============I===> II <===I",
            "                      I------------I------------>                       <------------I------------I",
            "                    I===============================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                   Because lists in Python are mutable (changeable), you can update existing items, add",
            "                new elements, or remove items after a list has been created without making a whole new list.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                              1. Updating & Adding List Items",
            "",
            "               You can change an item directly using its index number, or use built-in methods like append()",
            "                      and insert() to add new values to the end or at a specific position in the list.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        L2_Example1 = [
            "",
            "                                    EXAMPLE FOR UPDATING & ADDING ITEMS                                       ",
            "",
            "",
            "fruits = [\"apple\", \"banana\", \"cherry\"]",
            "",
            "fruits[1] = \"mango\"                           # Changes item at index 1 ('banana' -> 'mango')",
            "fruits.append(\"orange\")                       # Adds 'orange' to the very end of the list",
            "fruits.insert(1, \"grape\")                     # Inserts 'grape' at index 1 (shifts others right)",
            "",
            "print(fruits)                                 # Output: ['apple', 'grape', 'mango', 'cherry', 'orange']",
            "",
        ]

        L2_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                   2. Removing List Items",
            "",
            "             Python provides multiple ways to delete items from a list depending on whether you know the item's",
            "                exact value or its index position. You can also clear every item out of a list all at once.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        L2_ExTable1 = [
            "",
            "                                          LIST MODIFICATION METHODS                                           ",
            "",
            "============================================================================================================",
            " I   Method     I            Action             I          Example           I            Result          I",
            "============================================================================================================",
            " I  append(x)   I     Adds item to the end      I    fruits.append(\"kiwi\")   I   Added at last position   I",
            " I insert(i, x) I   Inserts item at index i     I  fruits.insert(0, \"pear\")  I     Added at index 0       I",
            " I  remove(x)   I  Removes first matching item  I   fruits.remove(\"apple\")   I   Deletes \"apple\" value    I",
            " I    pop(i)    I  Removes & returns at index i I        fruits.pop(1)       I   Deletes item at index 1  I",
            " I   clear()    I    Empties the entire list    I       fruits.clear()       I   Becomes an empty list [] I",
            "============================================================================================================",
            "",
            "        # Calling pop() with no index—fruits.pop()—automatically removes and returns the last item.",
            "",
        ]

        L2_box1 = asterisks(L2_Example1)
        L2_box2 = asterisks(L2_ExTable1)
        L2_final_box = asterisks(L2_Line1 + L2_box1 + L2_Line2 + L2_box2 + [""] + [""])

        for L2line in L2_final_box:
            print(L2line)


    def List3_ListSlicing():
        L3_Line1 = [
            "",
            "",
            "                    I================================================================================I",
            "                      I-------------I------------->                    <-------------I-------------I",
            "                      I===> III <===I================> LIST SLICING <================I===> III <===I",
            "                      I-------------I------------->                    <-------------I-------------I",
            "                    I================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                    List slicing lets you extract a section (sub-list) of items from an existing list",
            "                using colon notation inside square brackets: list[start:stop:step]. Slicing returns a new",
            "                                        list without changing your original list.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                               1. Basic Slicing [start:stop]",
            "",
            "               The 'start' index is included in the slice, while the 'stop' index is NOT included (it stops",
            "                 just before 'stop'). Leaving either side blank defaults to the start or end of the list.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        L3_Example1 = [
            "",
            "                                       EXAMPLE FOR BASIC & STEP SLICING                                       ",
            "",
            "",
            "numbers = [10, 20, 30, 40, 50, 60]",
            "",
            "print(numbers[1:4])                           # Output: [20, 30, 40] (indices 1, 2, 3)",
            "print(numbers[:3])                            # Output: [10, 20, 30] (from start to index 2)",
            "print(numbers[3:])                            # Output: [40, 50, 60] (from index 3 to end)",
            "print(numbers[::2])                           # Output: [10, 30, 50] (every 2nd item)",
            "print(numbers[::-1])                          # Output: [60, 50, 40, 30, 20, 10] (reversed copy)",
            "",
        ]

        L3_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                              2. Step Values & Negative Slices",
            "",
            "             The optional third value ('step') controls how many steps Python jumps between items. A negative",
            "               step moves backward through the list, making [::-1] a quick shortcut to reverse a list copy.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        L3_ExTable1 = [
            "",
            "                                            LIST SLICING REFERENCE                                            ",
            "",
            "============================================================================================================",
            " I    Slice       I            Meaning              I       Example        I             Result           I",
            "============================================================================================================",
            " I     [a:b]      I     Index a up to b (excl.)     I     numbers[1:3]     I           [20, 30]           I",
            " I      [:b]      I     Start up to b (excl.)       I     numbers[:2]      I           [10, 20]           I",
            " I      [a:]      I     Index a to the very end     I     numbers[4:]      I           [50, 60]           I",
            " I     [::s]      I     Every s-th item in list     I     numbers[::2]     I         [10, 30, 50]         I",
            " I     [::-1]     I     Full list in reverse        I     numbers[::-1]    I   [60, 50, 40, 30, 20, 10]   I",
            "============================================================================================================",
            "",
            "# Out-of-range slice boundaries (like numbers[1:99]) do NOT raise an error—Python just stops at the end.",
            "",
        ]

        L3_box1 = asterisks(L3_Example1)
        L3_box2 = asterisks(L3_ExTable1)
        L3_final_box = asterisks(L3_Line1 + L3_box1 + L3_Line2 + L3_box2 + [""] + [""])

        for L3line in L3_final_box:
            print(L3line)


    def List4_ListMethods():
        L4_Line1 = [
            "",
            "",
            "                    I=====================================================================================I",
            "                      I------------I----------->                              <------------I------------I",
            "                      I===> IV <===I==============> LIST METHODS & SORTING <===============I===> IV <===I",
            "                      I------------I----------->                              <------------I------------I",
            "                    I=====================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                      Python includes built-in methods and functions that make it easy to sort items,",
            "                   reverse order, count occurrences, find index positions, and check the length of a list",
            "                                                 without writing manual loops.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                 1. Sorting & Reversing Lists",
            "",
            "                   The sort() method arranges items in ascending order (A-Z or lowest to highest) directly",
            "                     inside the original list. Use reverse=True inside sort() to sort in descending order.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        L4_Example1 = [
            "",
            "                                       EXAMPLE FOR SORTING & REVERSING                                        ",
            "",
            "",
            "scores = [45, 12, 89, 33, 70]",
            "",
            "scores.sort()                                 # Sorts ascending: [12, 33, 45, 70, 89]",
            "scores.sort(reverse=True)                     # Sorts descending: [89, 70, 45, 33, 12]",
            "scores.reverse()                              # Flips current list order in place",
            "",
            "print(scores)                                 # Output: [12, 33, 45, 70, 89]",
            "print(len(scores))                            # Output: 5 (total number of items)",
            "",
        ]

        L4_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                              2. Searching, Counting & Copying",
            "",
            "                 Besides sorting, you can count how many times a value appears, locate its first index, or",
            "                       create an independent copy of a list so changes to one do not affect the other.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        L4_ExTable1 = [
            "",
            "                                        COMMON LIST METHODS REFERENCE                                         ",
            "",
            "=============================================================================================================",
            " I   Method     I            Action              I          Example          I            Result           I",
            "=============================================================================================================",
            " I   sort()     I  Sorts list ascending in-place I       scores.sort()        I    [12, 33, 45, 70, 89]    I",
            " I  reverse()   I  Reverses current list order   I      scores.reverse()      I    Flips item positions    I",
            " I   count(x)   I  Counts how often x appears    I      scores.count(45)      I    1 (number of matches)   I",
            " I   index(x)   I  Finds first index of x        I      scores.index(89)      I    2 (position in list)    I",
            " I   copy()     I  Returns a separate list copy  I   backup = scores.copy()   I    Independent duplicate   I",
            "=============================================================================================================",
            "",
            "# Using sorted(scores) returns a new sorted list while leaving the original list unchanged.",
            "",
        ]

        L4_box1 = asterisks(L4_Example1)
        L4_box2 = asterisks(L4_ExTable1)
        L4_final_box = asterisks(L4_Line1 + L4_box1 + L4_Line2 + L4_box2 + [""] + [""])

        for L4line in L4_final_box:
            print(L4line)
    
    while True:
        List_Choice = show_menu(List_Submenu).lower()

        if List_Choice in ["1", "creating & accessing lists", "creating and accessing lists"]:
            print("\n", chose(), "1 - Creating & Accessing Lists\n")
            List1_CreatingAndAccessing()
            print("\n", current(), "\t1 - Creating & Accessing Lists")
            
        elif List_Choice in ["2", "modifying lists", "modifying lists (append, insert, remove)"]:
            print("\n", chose(), "2 - Modifying Lists\n")
            List2_ModifyingLists()
            print("\n", current(), "\t2 - Modifying Lists")
            
        elif List_Choice in ["3", "list slicing"]:
            print("\n", chose(), "3 - List Slicing\n")
            List3_ListSlicing()
            print("\n", current(), "\t3 - List Slicing")

        elif List_Choice in ["4", "list methods & sorting", "list methods and sorting"]:
            print("\n", chose(), "4 - List Methods & Sorting\n")
            List4_ListMethods()
            print("\n", current(), "\t4 - List Methods & Sorting")

        elif List_Choice in ["5", "return to main menu", "return"]:
            print("\n\nReturning to Main Menu...\n")
            break

        else:
            print("\n\nInvalid Input, Please Try again.\n")


def Dictionaries():
    Dict_Submenu = (
        "\n•————————————————————————————————————————————————•\n\n"
        "\tDICTIONARIES\n"
        "\t1 - Creating & Accessing Dictionaries\n"
        "\t2 - Modifying Dictionaries\n"
        "\t3 - Dictionary Methods\n"
        "\t4 - Looping Through Dictionaries\n"
        "\t5 - Finding the Highest & Lowest\n"
        "\t6 - Return to Main Menu\n"
        "\n•————————————————————————————————————————————————•\n"
    )

    def Dict1_Creating():
        DC1_Line1 = [
            "",
            "",
            "             I===============================================================================================I",
            "               I-----------I------------>                                         <------------I-----------I",
            "               I===> I <===I===============> CREATING & ACCESSING DICTIONARIES <===============I===> I <===I",
            "               I-----------I------------>                                         <------------I-----------I",
            "             I===============================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                    A dictionary is a collection of unordered, changeable and indexed key-value pairs.",
            "                            Each value is reached through its unique key, not an index number.",
            "                 Dictionaries are written with curly brackets {}, and each pair is written as key : value.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                 1. Creating a Dictionary",
            "",
            "          Separate the pairs with commas. Each key must be unique, and text and numbers are the most common keys.",
            "             A dictionary keeps its pairs in the order they were added. An empty dictionary is written as {}.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        DC1_Example1 = [
            "",
            "                                      EXAMPLE FOR CREATING A DICTIONARY                                       ",
            "",
            "",
            "grades = {\"John\": 90, \"Jim\": 87, \"Jel\": 85}",
            "",
            "print(grades)                 # Output: {'John': 90, 'Jim': 87, 'Jel': 85}",
            "",
            "empty = {}",
            "print(empty)                  # Output: {}",
            "",
        ]

        DC1_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                    2. Accessing Values",
            "",
            "           Put the key inside square brackets to get its value. The get() method does the same, but it is safer.",
            "         If the key does not exist, get() returns None, or a default value that you provide as a second argument.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        DC1_Example2 = [
            "",
            "                                        EXAMPLE FOR ACCESSING VALUES                                          ",
            "",
            "",
            "grades = {\"John\": 90, \"Jim\": 87, \"Jel\": 85}",
            "",
            "print(grades[\"Jel\"])          # Output: 85",
            "print(grades.get(\"Jim\"))      # Output: 87",
            "",
            "print(grades.get(\"Joe\"))      # Output: None (Joe is not in the dictionary)",
            "print(grades.get(\"Joe\", 0))   # Output: 0 (the default value)",
            "print(grades.get(\"Jim\", 0))   # Output: 87 (the key exists, so the default is ignored)",
            "",
        ]

        DC1_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Not a key: grades[\"Joe\"] causes a KeyError when Joe is not a key. Use grades.get(\"Joe\") instead.",
            "",
            "        - Case matters: \"john\" and \"John\" are two different keys.",
            "",
            "        - Repeated keys: In {\"John\": 90, \"John\": 70}, only the last value (70) is kept.",
            "",
            "        - Wrong brackets: grades(\"Jel\") causes a TypeError. Use square brackets: grades[\"Jel\"].",
            "                          Similarly, grades.get[\"Jel\"] causes a TypeError. Use parentheses: grades.get(\"Jel\").",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        DC1_box_Example1 = asterisks(DC1_Example1)
        DC1_box_Example2 = asterisks(DC1_Example2)

        DC1_final_box = asterisks(
            DC1_Line1 + DC1_box_Example1 +
            DC1_Line2 + DC1_box_Example2 +
            DC1_Line3
        )

        for DC1line in DC1_final_box:
            print(DC1line)

    def Dict2_Modifying():
        DC2_Line1 = [
            "",
            "",
            "                 I======================================================================================I",
            "                   I------------I------------>                              <------------I------------I",
            "                   I===> II <===I===============> MODIFYING DICTIONARIES <===============I===> II <===I",
            "                   I------------I------------>                              <------------I------------I",
            "                 I======================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "            Dictionaries are changeable: you can update, add and remove pairs after the dictionary is created.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                               1. Changing and Adding Pairs",
            "",
            "                 Assign a value to a key inside square brackets. If the key exists, its value is replaced.",
            "                           If the key is new, a new pair is added at the end of the dictionary.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        DC2_Example1 = [
            "",
            "                                       EXAMPLE FOR CHANGING AND ADDING                                        ",
            "",
            "",
            "grades = {\"John\": 90, \"Jim\": 87, \"Jel\": 85}",
            "",
            "grades[\"John\"] = 95           # The value represented by John will be changed to 95",
            "print(grades.get(\"John\"))     # Output: 95",
            "",
            "grades[\"Juan\"] = 97           # A new pair, Juan with the value 97, will be added",
            "print(grades)                 # Output: {'John': 95, 'Jim': 87, 'Jel': 85, 'Juan': 97}",
            "",
        ]

        DC2_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                     2. Removing Pairs",
            "",
            "                      The pop() method removes a pair by its key and also returns the removed value.",
            "                              The del keyword removes a pair too, but it gives nothing back.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        DC2_Example2 = [
            "",
            "                                         EXAMPLE FOR REMOVING PAIRS                                           ",
            "",
            "",
            "# pop() removes the pair and gives back the removed value",
            "",
            "pop_removed = grades.pop(\"Jel\")",
            "print(pop_removed)            # Output: 85",
            "print(grades)                 # Output: {'John': 95, 'Jim': 87, 'Juan': 97}",
            "",
            "",
            "# del removes the pair, but it gives nothing back",
            "",
            "del grades[\"Jim\"]",
            "print(grades)                 # Output: {'John': 95, 'Juan': 97}",
            "",
            "",
            "# del is a statement, so its result cannot be stored in a variable",
            "",
            "del_removed = del grades[\"Juan\"]        # SyntaxError",
            "print(del_removed)                      # NameError: name 'del_removed' is not defined",
            "",
            "# The variable del_removed is never created, because there is nothing for del to give back",
            "",
        ]

        DC2_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                              3. Adding Pairs from User Input",
            "",
            "                       Start with an empty dictionary and add a pair for every value the user types.",
            "                                       (See \"Input Function\" under \"2 - Variables\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        DC2_Example3 = [
            "",
            "                                        EXAMPLE FOR ADDING FROM INPUT                                         ",
            "",
            "",
            "students = {}",
            "",
            "name = input(\"Enter student name : \")",
            "grade = int(input(\"Enter grade : \"))",
            "",
            "students[name] = grade",
            "",
            "print(students)",
            "",
            "# If the user enters Rovelyn and 99:",
            "#   {'Rovelyn': 99}",
            "",
        ]

        DC2_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Silent replacement: Assigning a value to a key that already exists replaces its old value without any warning.",
            "",
            "        - Forgetting to create it: students[name] = grade causes a NameError if students = {} was never written.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        DC2_box_Example1 = asterisks(DC2_Example1)
        DC2_box_Example2 = asterisks(DC2_Example2)
        DC2_box_Example3 = asterisks(DC2_Example3)

        DC2_final_box = asterisks(
            DC2_Line1 + DC2_box_Example1 +
            DC2_Line2 + DC2_box_Example2 +
            DC2_Line3 + DC2_box_Example3 +
            DC2_Line4
        )

        for DC2line in DC2_final_box:
            print(DC2line)

    def Dict3_Methods():
        DC3_Line1 = [
            "",
            "",
            "                  I====================================================================================I",
            "                    I-------------I------------>                          <------------I-------------I",
            "                    I===> III <===I===============> DICTIONARY METHODS <===============I===> III <===I",
            "                    I-------------I------------>                          <------------I-------------I",
            "                  I====================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "         Dictionaries come with built-in tools for counting pairs, listing keys and values, and checking for keys.",
            "                    The table below uses a dictionary with two pairs: grades = {\"John\": 90, \"Jim\": 87}.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                1. Common Dictionary Tools",
            "",
            "        len() gives the number of pairs. keys(), values() and items() give the keys, the values, and both together.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        DC3_ExTable1 = [
            "",
            "                                              DICTIONARY TOOLS                                                ",
            "",
            "",
            " ===========================================================================================================",
            " I    Tool    I        What It Does        I       Example        I                 Result                 I",
            " ===========================================================================================================",
            " I   len()    I      Counts the pairs      I     len(grades)      I                   2                    I",
            " I   keys()   I      Returns the keys      I    grades.keys()     I       dict_keys(['John', 'Jim'])       I",
            " I  values()  I     Returns the values     I   grades.values()    I         dict_values([90, 87])          I",
            " I  items()   I Returns each key and value I    grades.items()    Idict_items([('John', 90), ('Jim', 87)]) I",
            " I   get()    IReturns a value or a defaultI grades.get(\"Joe\", 0) I                   0                    I",
            " I     in     I   Checks if a key exists   I   \"Jim\" in grades    I                  True                  I",
            " ===========================================================================================================",
            "",
        ]

        DC3_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                   2. Using the Methods",
            "",
            "           keys(), values() and items() return special views. Wrap them in list() if you need an ordinary list.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        DC3_Example1 = [
            "",
            "                                       EXAMPLE FOR DICTIONARY METHODS                                         ",
            "",
            "",
            "grades = {\"John\": 90, \"Jim\": 87, \"Jel\": 85}",
            "",
            "print(len(grades))            # Output: 3",
            "print(grades.keys())          # Output: dict_keys(['John', 'Jim', 'Jel'])",
            "print(grades.values())        # Output: dict_values([90, 87, 85])",
            "print(grades.items())         # Output: dict_items([('John', 90), ('Jim', 87), ('Jel', 85)])",
            "",
            "print(list(grades.keys()))    # Output: ['John', 'Jim', 'Jel']",
            "",
        ]

        DC3_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                3. Checking if a Key Exists",
            "",
            "                 Use the in operator to find out if a key exists. It checks the keys only, not the values.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        DC3_Example2 = [
            "",
            "                                          EXAMPLE FOR CHECKING KEYS                                           ",
            "",
            "",
            "print(\"Jim\" in grades)                # Output: True",
            "print(\"Jen\" in grades)                # Output: False",
            "",
            "# 87 is a value, not a key, so look for it in values()",
            "",
            "print(87 in grades)                   # Output: False",
            "print(87 in grades.values())          # Output: True",
            "",
        ]

        DC3_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Checking values with in: 87 in grades is False because in only looks at keys. Use grades.values().",
            "",
            "        - Missing parentheses: grades.keys without () shows the method itself instead of the keys.",
            "",
            "        - Indexing a view: grades.keys()[0] causes a TypeError. Use list(grades.keys())[0] instead.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        DC3_box_ExTable1 = asterisks(DC3_ExTable1)
        DC3_box_Example1 = asterisks(DC3_Example1)
        DC3_box_Example2 = asterisks(DC3_Example2)

        DC3_final_box = asterisks(
            DC3_Line1 +
            DC3_box_ExTable1 +
            DC3_Line2 +
            DC3_box_Example1 +
            DC3_Line3 +
            DC3_box_Example2 +
            DC3_Line4
        )

        for DC3line in DC3_final_box:
            print(DC3line)

    def Dict4_Looping():
        DC4_Line1 = [
            "",
            "",
            "              I============================================================================================I",
            "                I------------I------------>                                    <------------I------------I",
            "                I===> IV <===I===============> LOOPING THROUGH DICTIONARIES <===============I===> IV <===I",
            "                I------------I------------>                                    <------------I------------I",
            "              I============================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                            A for loop can go through the pairs of a dictionary one at a time.",
            "                                            (See \"for Loop\" under \"5 - Loops\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                1. Looping Through the Keys",
            "",
            "                         Looping directly over a dictionary gives you its keys, one on each pass.",
            "                                    Use each key to look up its value inside the loop.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        DC4_Example1 = [
            "",
            "                                      EXAMPLE FOR LOOPING THROUGH KEYS                                        ",
            "",
            "",
            "grades = {\"John\": 90, \"Jim\": 87, \"Jel\": 85}",
            "",
            "for name in grades:",
            "    print(name, \"grade is\", grades[name])",
            "",
            "# Output:",
            "#   John grade is 90",
            "#   Jim grade is 87",
            "#   Jel grade is 85",
            "",
        ]

        DC4_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  2. Looping with items()",
            "",
            "            The items() method gives the key and the value together, so you can store each in its own variable.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        DC4_Example2 = [
            "",
            "                                      EXAMPLE FOR LOOPING WITH items()                                        ",
            "",
            "",
            "for name, grade in grades.items():",
            "    print(name, \"scored\", grade)",
            "",
            "# Output:",
            "#   John scored 90",
            "#   Jim scored 87",
            "#   Jel scored 85",
            "",
        ]

        DC4_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                               3. Looping Through the Values",
            "",
            "                     When you only need the values, loop through values(), for example to add them up.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        DC4_Example3 = [
            "",
            "                                     EXAMPLE FOR LOOPING THROUGH VALUES                                       ",
            "",
            "",
            "total = 0",
            "",
            "for grade in grades.values():",
            "    total += grade",
            "",
            "print(\"Total is\", total)      # Output: Total is 262",
            "print(sum(grades.values()))   # Output: 262 (sum() gives the same answer)",
            "",
        ]

        DC4_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - The loop variable is the key: In \"for grade in grades\", grade holds each name/key, not the value for each grade.",
            "",
            "        - Forgetting items(): \"for name, grade in grades:\" causes an error. Write grades.items() to get both.",
            "",
            "        - Changing the size: Adding or removing pairs while looping over the same dictionary causes a RuntimeError.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        DC4_box_Example1 = asterisks(DC4_Example1)
        DC4_box_Example2 = asterisks(DC4_Example2)
        DC4_box_Example3 = asterisks(DC4_Example3)

        DC4_final_box = asterisks(
            DC4_Line1 + DC4_box_Example1 +
            DC4_Line2 + DC4_box_Example2 +
            DC4_Line3 + DC4_box_Example3 +
            DC4_Line4
        )

        for DC4line in DC4_final_box:
            print(DC4line)

    def Dict5_HighLow():
        DC5_Line1 = [
            "",
            "",
            "               I==========================================================================================I",
            "                 I-----------I------------>                                    <------------I-----------I",
            "                 I===> V <===I===============> FINDING THE HIGHEST & LOWEST <===============I===> V <===I",
            "                 I-----------I------------>                                    <------------I-----------I",
            "               I==========================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "            A common task is finding the key that has the highest or the lowest value, such as the top student.",
            "                The max() and min() functions find the values, and a loop finds the keys that go with them.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                 1. Using max() and min()",
            "",
            "                Give max() and min() the values of the dictionary to get the highest and the lowest value.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        DC5_Example1 = [
            "",
            "                                         EXAMPLE FOR max() AND min()                                          ",
            "",
            "",
            "grades = {\"John\": 90, \"Jim\": 87, \"Jel\": 85}",
            "",
            "print(max(grades.values()))   # Output: 90",
            "print(min(grades.values()))   # Output: 85",
            "",
        ]

        DC5_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                    2. Finding the Name",
            "",
            "                To find who has the highest or lowest grade, loop through the pairs and compare each grade.",
            "                               If two students share the highest grade, both are displayed.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        DC5_Example2 = [
            "",
            "                                        EXAMPLE FOR FINDING THE NAME                                          ",
            "",
            "",
            "highest = max(grades.values())",
            "lowest = min(grades.values())",
            "",
            "for name, grade in grades.items():",
            "    if grade == highest:",
            "        print(\"Highest:\", name, grade)     # Output: Highest: John 90",
            "    if grade == lowest:",
            "        print(\"Lowest:\", name, grade)      # Output: Lowest: Jel 85",
            "",
        ]

        DC5_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  3. Putting It Together",
            "",
            "             This program accepts names and grades until the user presses Enter, then displays the dictionary",
            "                                   and the students with the highest and lowest grades.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        DC5_Example3 = [
            "",
            "                                       EXAMPLE FOR HIGHEST AND LOWEST                                         ",
            "",
            "",
            "students = {}",
            "",
            "while True:",
            "    name = input(\"Enter student name (press Enter to stop) : \")",
            "    if name == \"\":",
            "        break",
            "    students[name] = int(input(\"Enter grade : \"))",
            "",
            "if len(students) == 0:",
            "    print(\"No students entered\")",
            "else:",
            "    print(\"\\nStudents:\", students)",
            "    highest = max(students.values())",
            "    lowest = min(students.values())",
            "    for name, grade in students.items():",
            "        if grade == highest:",
            "            print(\"Highest:\", name, grade)",
            "        if grade == lowest:",
            "            print(\"Lowest:\", name, grade)",
            "",
            "# If the user enters Ana 92, Ben 78, Cara 85, and then presses Enter:",
            "#   Students: {'Ana': 92, 'Ben': 78, 'Cara': 85}",
            "#   Highest: Ana 92",
            "#   Lowest: Ben 78",
            "",
        ]

        DC5_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - An empty dictionary: max() and min() cause a ValueError when there are no values, so check len() first.",
            "",
            "        - Forgetting values(): max(grades) compares the keys, not the grades. Use max(grades.values()).",
            "",
            "        - Ties: Several keys can share the highest or lowest value, and the loop displays all of them.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        DC5_box_Example1 = asterisks(DC5_Example1)
        DC5_box_Example2 = asterisks(DC5_Example2)
        DC5_box_Example3 = asterisks(DC5_Example3)

        DC5_final_box = asterisks(
            DC5_Line1 + DC5_box_Example1 +
            DC5_Line2 +
            DC5_box_Example2 +
            DC5_Line3 +
            DC5_box_Example3 +
            DC5_Line4
        )

        for DC5line in DC5_final_box:
            print(DC5line)

    while True:
        Dict_Choice = show_menu(Dict_Submenu).lower()

        if Dict_Choice in ["1", "creating & accessing dictionaries", "creating and accessing dictionaries"]:
            print("\n", chose(), "1 - Creating & Accessing Dictionaries\n")
            Dict1_Creating()
            print("\n", current(), "\t1 - Creating & Accessing Dictionaries")

        elif Dict_Choice in ["2", "modifying dictionaries"]:
            print("\n", chose(), "2 - Modifying Dictionaries\n")
            Dict2_Modifying()
            print("\n", current(), "\t2 - Modifying Dictionaries")

        elif Dict_Choice in ["3", "dictionary methods"]:
            print("\n", chose(), "3 - Dictionary Methods\n")
            Dict3_Methods()
            print("\n", current(), "\t3 - Dictionary Methods")

        elif Dict_Choice in ["4", "looping through dictionaries"]:
            print("\n", chose(), "4 - Looping Through Dictionaries\n")
            Dict4_Looping()
            print("\n", current(), "\t4 - Looping Through Dictionaries")

        elif Dict_Choice in ["5", "finding the highest & lowest", "finding the highest and lowest"]:
            print("\n", chose(), "5 - Finding the Highest & Lowest\n")
            Dict5_HighLow()
            print("\n", current(), "\t5 - Finding the Highest & Lowest")

        elif Dict_Choice in ["6", "return to main menu", "return"]:
            print("\n\nReturning to Main Menu...\n")
            break

        else:
            print("\n\nInvalid Input, Please Try again.\n")
            max
            
            
def Functions():
    Func_Submenu = (
        "\n•————————————————————————————————————————————————•\n\n"
        "\tFUNCTIONS\n"
        "\t1 - Defining & Calling Functions\n"
        "\t2 - Parameters & Arguments\n"
        "\t3 - Return Values\n"
        "\t4 - The main() Function\n"
        "\t5 - Return to Main Menu\n"
        "\n•————————————————————————————————————————————————•\n"
    )

    def Func1_Defining():
        Func1_Line1 = [
            "",
            "",
            "               I==========================================================================================I",
            "                 I-----------I------------>                                    <------------I-----------I",
            "                 I===> I <===I===============> DEFINING & CALLING FUNCTIONS <===============I===> I <===I",
            "                 I-----------I------------>                                    <------------I-----------I",
            "               I==========================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                              A function is a block of code that only runs when it is called.",
            "                 It works like a mini-program inside your program: define it once, then reuse it anywhere.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  1. Defining a Function",
            "",
            "                      Use the def keyword, then the function name, a pair of parentheses and a colon.",
            "         The indented lines below it are the body of the function, which is the code that runs when it is called.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        Func1_Example1 = [
            "",
            "                                       SYNTAX FOR DEFINING A FUNCTION                                         ",
            "",
            "",
            "def function_name():",
            "    statement 1",
            "    statement 2",
            "",
            "# The colon (:) is required, and the body must be indented",
            "",
        ]

        Func1_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                   2. Calling a Function",
            "",
            "             Defining a function does not run it. Write the function name followed by parentheses to call it.",
            "                    You can call a function as many times as you need, and it runs its body every time.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        Func1_Example2 = [
            "",
            "                                      EXAMPLE FOR DEFINING AND CALLING                                        ",
            "",
            "",
            "def my_function():",
            "    print(\"Hello from a function\")",
            "",
            "# The function is defined above, but nothing is displayed until it is called",
            "",
            "my_function()                 # Output: Hello from a function",
            "my_function()                 # Output: Hello from a function",
            "",
        ]

        Func1_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Forgetting the parentheses: my_function on its own does nothing. Write my_function() to run it.",
            "",
            "        - Calling before defining: Calling my_function() above its def line causes a NameError.",
            "",
            "        - Missing colon or indentation: def my_function() needs a colon, and the body must be indented.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        Func1_box1 = asterisks(Func1_Example1)
        Func1_box2 = asterisks(Func1_Example2)

        Func1_final_box = asterisks(
            Func1_Line1 +
            Func1_box1 +
            Func1_Line2 +
            Func1_box2 +
            Func1_Line3
        )

        for Func1line in Func1_final_box:
            print(Func1line)

    def Func2_Parameters():
        Func2_Line1 = [
            "",
            "",
            "                 I======================================================================================I",
            "                   I------------I------------>                              <------------I------------I",
            "                   I===> II <===I===============> PARAMETERS & ARGUMENTS <===============I===> II <===I",
            "                   I------------I------------>                              <------------I------------I",
            "                 I======================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                  You can pass data into a function so that it can work with different values each time.",
            "  The names inside the parentheses of the definition are parameters, and the values you pass when calling are arguments.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                    1. Passing Data In",
            "",
            "          Write a parameter name inside the parentheses of the def line, and use it like a variable in the body.",
            "                      When you call the function, the argument you pass is stored in that parameter.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        Func2_Example1 = [
            "",
            "                                          EXAMPLE FOR ONE PARAMETER                                           ",
            "",
            "",
            "def greet(name):",
            "    print(\"Hello\", name)",
            "",
            "greet(\"Arjhay\")               # Output: Hello Arjhay",
            "greet(\"Maria\")                # Output: Hello Maria",
            "",
        ]

        Func2_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                2. More Than One Parameter",
            "",
            "               Separate the parameters with commas. The arguments are matched to the parameters by position:",
            "          the first argument goes to the first parameter, the second argument to the second parameter, and so on.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        Func2_Example2 = [
            "",
            "                                         EXAMPLE FOR TWO PARAMETERS                                           ",
            "",
            "",
            "def add_numbers(n1, n2):",
            "    result = n1 + n2",
            "    print(\"The sum of\", n1, \"and\", n2, \"is\", result)",
            "",
            "add_numbers(10, 5)            # Output: The sum of 10 and 5 is 15",
            "",
        ]

        Func2_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Wrong number of arguments: greet() and greet(\"A\", \"B\") cause a TypeError. Pass exactly one.",
            "",
            "        - Order matters: With def subtract(a, b), subtract(10, 5) gives 5, but subtract(5, 10) gives -5.",
            "",
            "        - Parameters stay inside: Using name outside of greet() causes a NameError.",
            "",
            "        - Reusing a built-in name: def sum(n1, n2) replaces Python\\'s own sum(). Use a name like add_numbers.",
            "               (See \"Variable Naming Rules\" under \"2 - Variables\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        Func2_box1 = asterisks(Func2_Example1)
        Func2_box2 = asterisks(Func2_Example2)

        Func2_final_box = asterisks(
            Func2_Line1 +
            Func2_box1 +
            Func2_Line2 +
            Func2_box2 +
            Func2_Line3
        )

        for Func2line in Func2_final_box:
            print(Func2line)

    def Func3_Return():
        Func3_Line1 = [
            "",
            "",
            "                     I===============================================================================I",
            "                       I-------------I------------>                     <------------I-------------I",
            "                       I===> III <===I===============> RETURN VALUES <===============I===> III <===I",
            "                       I-------------I------------>                     <------------I-------------I",
            "                     I===============================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "              A function can send a result back to the place where it was called by using the return keyword.",
            "                 The returned value can then be displayed, stored in a variable, or used in a calculation.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                   1. The return Keyword",
            "",
            "          Write return followed by the value, and the function hands that value back to the code that called it.",
            "              The call itself becomes the value, so you can put it inside print() or assign it to a variable.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        Func3_Example1 = [
            "",
            "                                       EXAMPLE FOR THE return KEYWORD                                         ",
            "",
            "",
            "def difference(n1, n2):",
            "    return n1 - n2",
            "",
            "print(\"The difference of 10 and 4 is\", difference(10, 4))   # Output: The difference of 10 and 4 is 6",
            "",
            "result = difference(20, 5)",
            "print(result)                 # Output: 15",
            "",
        ]

        Func3_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                   2. return vs print()",
            "",
            "            print() only displays a value on the screen, while return gives the value back so it can be reused.",
            "                       A function without a return statement gives back None, which means no value.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        Func3_Example2 = [
            "",
            "                                        EXAMPLE FOR return vs print()                                         ",
            "",
            "",
            "def show_sum(n1, n2):",
            "    print(n1 + n2)",
            "",
            "def get_sum(n1, n2):",
            "    return n1 + n2",
            "",
            "a = show_sum(2, 3)            # Output: 5 (displayed inside the function)",
            "b = get_sum(2, 3)             # Nothing is displayed, 5 is stored in b",
            "",
            "print(a)                      # Output: None (show_sum gives nothing back)",
            "print(b)                      # Output: 5",
            "",
        ]

        Func3_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Using print() instead of return: show_sum(2, 3) + 1 causes a TypeError, because the result is None.",
            "",
            "        - Code after return: A return ends the function, so any lines after it in the same block never run.",
            "",
            "        - Ignoring the result: A bare difference(10, 4) calculates 6 but shows nothing. Store it or print it.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        Func3_box1 = asterisks(Func3_Example1)
        Func3_box2 = asterisks(Func3_Example2)

        Func3_final_box = asterisks(
            Func3_Line1 +
            Func3_box1 +
            Func3_Line2 +
            Func3_box2 +
            Func3_Line3
        )

        for Func3line in Func3_final_box:
            print(Func3line)

    def Func4_Main():
        Func4_Line1 = [
            "",
            "",
            "                   I===================================================================================I",
            "                     I------------I------------>                           <------------I------------I",
            "                     I===> IV <===I===============> THE MAIN() FUNCTION <===============I===> IV <===I",
            "                     I------------I------------>                           <------------I------------I",
            "                   I===================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "         Programs are easier to read when each task has its own function and one function puts them all together.",
            "            Programmers usually name that function main(). It is only a convention, not a special Python word.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                 1. Organizing with main()",
            "",
            "                 The main() function collects the input and calls the other functions in the right order.",
            "                    The last line of the program calls main(), and that single call starts everything.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        Func4_Example1 = [
            "",
            "                                     EXAMPLE FOR ORGANIZING WITH main()                                       ",
            "",
            "",
            "def my_function():",
            "    print(\"Hello from a function\")",
            "",
            "def greet(name):",
            "    print(\"Hello\", name)",
            "",
            "def main():",
            "    my_function()",
            "    n = input(\"Enter your name: \")",
            "    greet(n)",
            "",
            "main()",
            "",
            "# If the user enters Arjhay:",
            "#   Hello from a function",
            "#   Enter your name: Arjhay",
            "#   Hello Arjhay",
            "",
        ]

        Func4_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                   2. A Complete Program",
            "",
            "        This program combines parameters and return values. main() accepts two numbers, then calls both functions.",
            "                                       (See \"Input Function\" under \"2 - Variables\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        Func4_Example2 = [
            "",
            "                                       EXAMPLE FOR A COMPLETE PROGRAM                                         ",
            "",
            "",
            "def add_numbers(n1, n2):",
            "    result = n1 + n2",
            "    print(\"The sum of\", n1, \"and\", n2, \"is\", result)",
            "",
            "def difference(n1, n2):",
            "    return n1 - n2",
            "",
            "def main():",
            "    a = int(input(\"Enter the first number : \"))",
            "    b = int(input(\"Enter the second number : \"))",
            "    add_numbers(a, b)",
            "    print(\"The difference of\", a, \"and\", b, \"is\", difference(a, b))",
            "",
            "main()",
            "",
            "# If the user enters 20 and 8:",
            "#   The sum of 20 and 8 is 28",
            "#   The difference of 20 and 8 is 12",
            "",
        ]

        Func4_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Forgetting to call main(): Defining main() does not run it. Add main() as the last line.",
            "",
            "        - Calling main() too early: If main() is called above the other functions, Python raises a NameError.",
            "",
            "        - Missing parentheses: Writing main without () does nothing. Write main().",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        Func4_box1 = asterisks(Func4_Example1)
        Func4_box2 = asterisks(Func4_Example2)

        Func4_final_box = asterisks(
            Func4_Line1 +
            Func4_box1 +
            Func4_Line2 +
            Func4_box2 +
            Func4_Line3
        )

        for Func4line in Func4_final_box:
            print(Func4line)

    while True:
        Func_Choice = show_menu(Func_Submenu).lower()

        if Func_Choice in ["1", "defining & calling functions", "defining and calling functions"]:
            print("\n", chose(), "1 - Defining & Calling Functions\n")
            Func1_Defining()
            print("\n", current(), "\t1 - Defining & Calling Functions")

        elif Func_Choice in ["2", "parameters & arguments", "parameters and arguments"]:
            print("\n", chose(), "2 - Parameters & Arguments\n")
            Func2_Parameters()
            print("\n", current(), "\t2 - Parameters & Arguments")

        elif Func_Choice in ["3", "return values"]:
            print("\n", chose(), "3 - Return Values\n")
            Func3_Return()
            print("\n", current(), "\t3 - Return Values")

        elif Func_Choice in ["4", "the main() function", "main() function", "main"]:
            print("\n", chose(), "4 - The main() Function\n")
            Func4_Main()
            print("\n", current(), "\t4 - The main() Function")

        elif Func_Choice in ["5", "return to main menu", "return"]:
            print("\n\nReturning to Main Menu...\n")
            break

        else:
            print("\n\nInvalid Input, Please Try again.\n")
            
            
def Miscellaneous():
    Misc_Submenu = (
        "\n•————————————————————————————————————————————————•\n\n"
        "\tMISCELLANEOUS\n"
        "\t1 - Built-in Functions\n"
        "\t2 - String Methods\n"
        "\t3 - Tuples & Sets\n"
        "\t4 - enumerate() & List Comprehension\n"
        "\t5 - Importing Modules (including random)\n"
        "\t6 - The pass Statement\n"
        "\t7 - Return to Main Menu\n"
        "\n•————————————————————————————————————————————————•\n"
    )

    def Misc1_BuiltIn():
        BF_Line1 = [
            "",
            "",
            "                    I================================================================================I",
            "                      I-----------I------------>                          <------------I-----------I",
            "                      I===> I <===I===============> BUILT-IN FUNCTIONS <===============I===> I <===I",
            "                      I-----------I------------>                          <------------I-----------I",
            "                    I================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "     Built-in functions are ready-made tools that Python provides, so you can use them without writing any extra code.",
            "                        You already know print(), input() and type(). This lesson covers six more.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                               1. Common Built-in Functions",
            "",
            "                     Each function takes a value (or several), does its job, and gives back a result.",
            "                                         The table below shows what each one does.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        BF_ExTable1 = [
            "",
            "                                             BUILT-IN FUNCTIONS                                               ",
            "",
            "",
            " ===========================================================================================================",
            " I  Function  I              What It Does              I         Example          I         Result         I",
            " ===========================================================================================================",
            " I   len()    I     Counts the characters or items     I      len(\"Python\")       I           6            I",
            " I   min()    I        Finds the smallest value        I       min(4, 9, 2)       I           2            I",
            " I   max()    I        Finds the largest value         I       max(4, 9, 2)       I           9            I",
            " I   sum()    I     Adds all the numbers in a list     I      sum([4, 9, 2])      I           15           I",
            " I   abs()    I         Removes the minus sign         I         abs(-7)          I           7            I",
            " I  round()   I            Rounds a number             I    round(3.14159, 2)     I          3.14          I",
            " ===========================================================================================================",
            "",
        ]

        BF_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  2. Counting with len()",
            "",
            "               len() counts the characters in a string, the items in a list, and the pairs in a dictionary.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        BF_Example1 = [
            "",
            "                                              EXAMPLE FOR len()                                               ",
            "",
            "",
            "name = \"Arjhay\"",
            "numbers = [1, 5, 80, 90]",
            "grades = {\"John\": 90, \"Jim\": 87, \"Jel\": 85}",
            "",
            "print(len(name))              # Output: 6",
            "print(len(numbers))           # Output: 4",
            "print(len(grades))            # Output: 3 (the number of pairs)",
            "",
        ]

        BF_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                       3. Finding Values with min(), max() and sum()",
            "",
            "                 min() and max() find the smallest and largest value, and sum() adds up a list of numbers.",
            "                Combine max() with the index() method of a list to find where the largest value is located.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        BF_Example2 = [
            "",
            "                                     EXAMPLE FOR min(), max() AND sum()                                       ",
            "",
            "",
            "numbers = [1, 7, 5, 80, 90, 100]",
            "",
            "print(max(numbers))                    # Output: 100",
            "print(min(numbers))                    # Output: 1",
            "print(sum(numbers))                    # Output: 283",
            "",
            "print(numbers.index(max(numbers)))     # Output: 5 (the index of the highest number)",
            "print(max(4, 9, 2))                    # Output: 9 (it also works on separate values)",
            "",
        ]

        BF_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            4. Rounding with abs() and round()",
            "",
            "                                       abs() turns negative numbers into positive.",
            "                round() rounds to the nearest whole number, or to the number of decimal places you give it.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        BF_Example3 = [
            "",
            "                                        EXAMPLE FOR abs() AND round()                                         ",
            "",
            "",
            "print(abs(-7))                # Output: 7",
            "print(abs(7))                 # Output: 7",
            "",
            "print(round(7.6))             # Output: 8",
            "print(round(3.14159, 2))      # Output: 3.14",
            "",
        ]

        BF_Line5 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Mixed types: max(1, \"a\") and sum([\"1\", \"2\"]) cause a TypeError. Convert the values to numbers first.",
            "",
            "        - Numbers have no length: len(123) causes a TypeError. Convert it first with len(str(123)).",
            "",
            "        - Halves round to even: round(2.5) gives 2, not 3, because Python rounds .5 to the nearest even number.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        BF_box_ExTable1 = asterisks(BF_ExTable1)
        BF_box_Example1 = asterisks(BF_Example1)
        BF_box_Example2 = asterisks(BF_Example2)
        BF_box_Example3 = asterisks(BF_Example3)

        BF_final_box = asterisks(
            BF_Line1 + BF_box_ExTable1 +
            BF_Line2 + BF_box_Example1 +
            BF_Line3 + BF_box_Example2 +
            BF_Line4 + BF_box_Example3 +
            BF_Line5
        )

        for BFline in BF_final_box:
            print(BFline)

    def Misc2_Strings():
        SM_Line1 = [
            "",
            "",
            "                     I==============================================================================I",
            "                       I------------I------------>                      <------------I------------I",
            "                       I===> II <===I===============> STRING METHODS <===============I===> II <===I",
            "                       I------------I------------>                      <------------I------------I",
            "                     I==============================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "       A method is a function that belongs to a value. You call it by writing the value, a dot, and the method name.",
            "                                Strings have many methods for changing and searching text.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                 1. Common String Methods",
            "",
            "      Methods never change the original string. They give back a new one, so store the result if you want to keep it.",
            "                                      The table below shows the most useful methods.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        SM_ExTable1 = [
            "",
            "                                               STRING METHODS                                                 ",
            "",
            "",
            " ==================================================================================================================",
            "  I    Method    I              What It Does               I          Example           I         Result         I",
            " ==================================================================================================================",
            "  I   upper()    I    Changes all letters to capitals      I      \"python\".upper()      I         PYTHON         I",
            "  I   lower()    I  Changes all letters to small letters   I      \"PYTHON\".lower()      I         python         I",
            "  I   strip()    I      Removes spaces at both ends        I      \"  hi  \".strip()      I           hi           I",
            "  I  replace()   I       Replaces part of the text         I  \"cat\".replace(\"c\", \"b\")   I          bat           I",
            "  I    find()    I  Gives the position, or -1 (not found)  I    \"Python\".find(\"th\")     I           2            I",
            "  I   split()    I      Breaks the text into a list        I      \"a,b\".split(\",\")      I       ['a', 'b']       I",
            " ==================================================================================================================",
            "",
        ]

        SM_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                           2. Changing Case and Removing Spaces",
            "",
            "          strip() is very useful for cleaning up what a user types, and methods can be chained one after another.",
            "                                       (See \"Input Function\" under \"2 - Variables\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        SM_Example1 = [
            "",
            "                                  EXAMPLE FOR upper(), lower() AND strip()                                    ",
            "",
            "",
            "text = \"  Hello Python  \"",
            "",
            "print(text.upper())                   # Output: \"  HELLO PYTHON  \"",
            "print(text.lower())                   # Output: \"  hello python  \"",
            "print(text.strip())                   # Output: \"Hello Python\" (removed the spaces at the start and end)",
            "print(len(text), len(text.strip()))   # Output: 16 12   (16 chars with spaces, 12 without)",
            "",
            "# Chaining: remove the spaces first, then change the case",
            "",
            "answer = \"  YES \"",
            "print(answer.strip().lower() == \"yes\")   # Output: True",
            "",
        ]

        SM_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                      3. Searching, Slicing, Replacing and Splitting",
            "",
            "           A string works like a list of characters, so you can use an index or a slice to pick out part of it.",
            "                                 The in operator checks if text is found inside a string.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        SM_Example2 = [
            "",
            "                                     EXAMPLE FOR SEARCHING AND SPLITTING                                      ",
            "",
            "",
            "x = \"Sample String\"",
            "",
            "print(x[2])                   # Output: m",
            "print(x[2:5])                 # Output: mpl",
            "print(\"i\" in x)               # Output: True",
            "print(len(x))                 # Output: 13",
            "print(x.replace(\"e\", \"i\"))    # Output: Sampli String",
            "print(x.find(\"v\"))            # Output: -1 (not found)",
            "",
            "s = \"China,Indonesia,Philippines\"",
            "",
            "s_list = s.split(\",\")",
            "print(s_list)                 # Output: ['China', 'Indonesia', 'Philippines']",
            "",
        ]

        SM_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Strings do not change: text.upper() alone leaves text as it was. Write text = text.upper() to keep it.",
            "",
            "        - Missing parentheses: text.upper without () shows the method itself instead of the new text.",
            "",
            "        - Case matters: \"Python\".find(\"p\") gives -1 because find() treats p and P as different letters.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        SM_box_ExTable1 = asterisks(SM_ExTable1)
        SM_box_Example1 = asterisks(SM_Example1)
        SM_box_Example2 = asterisks(SM_Example2)

        SM_final_box = asterisks(
            SM_Line1 + SM_box_ExTable1 +
            SM_Line2 + SM_box_Example1 +
            SM_Line3 + SM_box_Example2 +
            SM_Line4
        )

        for SMline in SM_final_box:
            print(SMline)

    def Misc3_TuplesSets():
        TS_Line1 = [
            "",
            "",
            "                     I===============================================================================I",
            "                       I-------------I------------>                     <------------I-------------I",
            "                       I===> III <===I===============> TUPLES & SETS <===============I===> III <===I",
            "                       I-------------I------------>                     <------------I-------------I",
            "                     I===============================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "           Tuples and sets are two more ways to store a group of values, and each one has its own special rule.",
            "                               A tuple cannot be changed, and a set never keeps duplicates.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I"
            "",
            "                                                         1. Tuples",
            "",
            "         A tuple is ordered and unchangeable. It is written with round brackets, and you reach its items by index.",
            "                  Because it cannot be changed, trying to assign a new value to an item causes an error.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        TS_Example1 = [
            "",
            "                                             EXAMPLE FOR TUPLES                                               ",
            "",
            "",
            "fruits = (\"apple\", \"orange\", \"grapes\", \"cherry\")",
            "",
            "print(fruits)                 # Output: ('apple', 'orange', 'grapes', 'cherry')",
            "print(fruits[2])              # Output: grapes",
            "print(len(fruits))            # Output: 4",
            "",
            "# Tuples cannot be changed, so this line causes a TypeError",
            "",
            "fruits[2] = \"banana\"          # TypeError: 'tuple' object does not support item assignment",
            "",
        ]

        TS_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                          2. Sets",
            "",
            "               A set is unordered and has no duplicates. It is written with curly brackets and has no index.",
            "                        Sets are mostly used to remove duplicates and to compare groups of values.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        TS_Example2 = [
            "",
            "                                              EXAMPLE FOR SETS                                                ",
            "",
            "",
            "numbers = {1, 2, 2, 3, 3, 3}",
            "",
            "print(numbers)                # Output: {1, 2, 3} (the duplicates are removed)",
            "print(len(numbers))           # Output: 3",
            "print(2 in numbers)           # Output: True",
            "",
        ]

        TS_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                     3. Set Operations",
            "",
            "                            Sets can be compared with four methods. Each one returns a new set.",
            "                    Sets are unordered, so the items may appear in a different order on your computer.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        TS_Example3 = [
            "",
            "                                         EXAMPLE FOR SET OPERATIONS                                           ",
            "",
            "",
            "fruit1 = {\"apple\", \"orange\", \"banana\"}",
            "fruit2 = {\"guava\", \"apple\", \"orange\"}",
            "",
            "# Items found in both sets",
            "print(fruit1.intersection(fruit2))             # Output: {'apple', 'orange'}",
            "",
            "# Items in the first set only",
            "print(fruit1.difference(fruit2))               # Output: {'banana'}",
            "",
            "# Items found in only one of the two sets",
            "print(fruit1.symmetric_difference(fruit2))     # Output: {'banana', 'guava'}",
            "",
            "# All the items from both sets",
            "print(fruit1.union(fruit2))                    # Output: {'apple', 'orange', 'banana', 'guava'}",
            "",
        ]

        TS_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - One-item tuples: (\"apple\") is just a string. Add a comma to make a tuple: (\"apple\",).",
            "",
            "        - Empty sets: {} creates an empty dictionary, not a set. Write set() for an empty set.",
            "               (See \"Creating & Accessing Dictionaries\" under \"7 - Dictionaries\")",
            "",
            "        - No indexing: fruit1[0] causes a TypeError because sets have no order.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        TS_box_Example1 = asterisks(TS_Example1)
        TS_box_Example2 = asterisks(TS_Example2)
        TS_box_Example3 = asterisks(TS_Example3)

        TS_final_box = asterisks(
            TS_Line1 + TS_box_Example1 +
            TS_Line2 + TS_box_Example2 +
            TS_Line3 + TS_box_Example3 +
            TS_Line4
        )

        for TSline in TS_final_box:
            print(TSline)

    def Misc4_EnumComp():
        EC_Line1 = [
            "",
            "",
            "             I==============================================================================================I",
            "               I------------I------------>                                      <------------I------------I",
            "               I===> IV <===I===============> ENUMERATE & LIST COMPREHENSION <===============I===> IV <===I",
            "               I------------I------------>                                      <------------I------------I",
            "             I==============================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                 Both tools build on the lists and loops you already know.",
            "      enumerate() gives you the index and the item together, and a list comprehension builds a new list in one line.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                1. The enumerate() Function",
            "",
            "                       Use enumerate() with a for loop to get the index and the item on every pass.",
            "             The index comes first and the item comes second, and the count starts at 0 unless you set start.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        EC_Example1 = [
            "",
            "                                           EXAMPLE FOR enumerate()                                            ",
            "",
            "",
            "numbers = [90, 7, 1]",
            "",
            "for x, number in enumerate(numbers):",
            "    print(\"Index\", x, \"value :\", number)",
            "",
            "# Output:",
            "#   Index 0 value : 90",
            "#   Index 1 value : 7",
            "#   Index 2 value : 1",
            "",
            "",
            "# Use start=1 to begin counting at 1",
            "",
            "for x, number in enumerate(numbers, start=1):",
            "    print(\"Number\", x, \"is\", number)",
            "",
            "# Output:",
            "#   Number 1 is 90",
            "#   Number 2 is 7",
            "#   Number 3 is 1",
            "",
        ]

        EC_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                   2. List Comprehension",
            "",
            "           A list comprehension creates a new list from a loop, and an optional if filters which items are kept.",
            "                                  It is a shorter way to write a loop that builds a list.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        EC_Example2 = [
            "",
            "                                       EXAMPLE FOR LIST COMPREHENSION                                         ",
            "",
            "",
            "new_list = [expression for item in list if condition]",
            "",
            "numbers = [1, 7, 5, 80, 90, 100]",
            "",
            "even = [n for n in numbers if n % 2 == 0]",
            "print(even)                   # Output: [80, 90, 100]",
            "",
            "eveni = [i for i in range(6) if numbers[i] % 2 == 0]",
            "print(eveni)                  # Output: [3, 4, 5] (the index numbers of the even numbers)",
            "",
            "squares = [n * n for n in range(1, 6)]",
            "print(squares)                # Output: [1, 4, 9, 16, 25]",
            "",
        ]

        EC_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                              3. The Same Result with a Loop",
            "",
            "                       The first comprehension above does exactly the same job as this longer loop.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        EC_Example3 = [
            "",
            "                                         EXAMPLE FOR THE LONGER LOOP                                          ",
            "",
            "",
            "even = []",
            "",
            "for n in numbers:",
            "    if n % 2 == 0:",
            "        even.append(n)",
            "",
            "print(even)                   # Output: [80, 90, 100]",
            "",
        ]

        EC_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Swapped names: In for x, number in enumerate(numbers), x is the index and number is the item, not the reverse.",
            "",
            "        - Starting at 0: enumerate() counts from 0. Use start=1 when the numbering should begin at 1.",
            "",
            "        - Missing brackets: even = n for n in numbers if n % 2 == 0 causes a SyntaxError. Wrap it in [ ].",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        EC_box_Example1 = asterisks(EC_Example1)
        EC_box_Example2 = asterisks(EC_Example2)
        EC_box_Example3 = asterisks(EC_Example3)

        EC_final_box = asterisks(
            EC_Line1 + EC_box_Example1 +
            EC_Line2 + EC_box_Example2 +
            EC_Line3 + EC_box_Example3 +
            EC_Line4
        )

        for ECline in EC_final_box:
            print(ECline)

    def Misc5_Import():
        IM_Line1 = [
            "",
            "",
            "                     I===============================================================================I",
            "                       I-----------I------------>                         <------------I-----------I",
            "                       I===> V <===I===============> IMPORTING MODULES <===============I===> V <===I",
            "                       I-----------I------------>                         <------------I-----------I",
            "                     I===============================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "          A module is a file of ready-made tools that you can bring into your program with the import statement.",
            "              Python comes with many modules, such as statistics for averages and random for random numbers.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  1. The import Statement",
            "",
            "           Use import module_name to bring in the whole module, then write the module name, a dot, and the tool.",
            "           Use from module_name import tool_name to bring in one tool, which you can then use by its name alone.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        IM_Example1 = [
            "",
            "                                             EXAMPLE FOR import                                               ",
            "",
            "",
            "import module_name",
            "from module_name import tool_name",
            "",
            "from statistics import mean",
            "",
            "no = [80, 95, 75, 44, 88]",
            "",
            "print(mean(no))               # Output: 76.4",
            "",
        ]

        IM_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                   2. The random Module",
            "",
            "          The random module gives your program unpredictable results, which is useful for games and simulations.",
            "                  Because the results are random, your output will be different from the examples below.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        IM_ExTable1 = [
            "",
            "                                              THE random TOOLS                                                ",
            "",
            "",
            " ===========================================================================================================",
            " I             Tool             I                 What It Does                 I      Possible Result      I",
            " ===========================================================================================================",
            " I     random.randint(1, 6)     I  A whole number from 1 to 6, both included   I             4             I",
            " I       random.random()        I A decimal from 0 up to, but not including, 1 I           0.7312          I",
            " I    random.choice(colors)     I         One random item from a list          I           green           I",
            " I    random.shuffle(colors)    I          Mixes up the list in place          I  ['blue', 'red', 'green'] I",
            " ===========================================================================================================",
            "",
        ]

        IM_Example2 = [
            "",
            "                                        EXAMPLE FOR THE random MODULE                                         ",
            "",
            "",
            "import random",
            "",
            "colors = [\"red\", \"green\", \"blue\"]",
            "",
            "print(random.randint(1, 6))   # Possible output: 4",
            "print(random.random())        # Possible output: 0.7312",
            "print(random.choice(colors))  # Possible output: green",
            "",
            "random.shuffle(colors)",
            "print(colors)                 # Possible output: ['blue', 'red', 'green']",
            "",
        ]

        IM_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                    3. A Guessing Game",
            "",
            "                          This small game uses random, input() and an if-else statement together.",
            "                                    (See \"if-else Statement\" under \"4 - Conditionals\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        IM_Example3 = [
            "",
            "                                         EXAMPLE FOR A GUESSING GAME                                          ",
            "",
            "",
            "import random",
            "",
            "secret = random.randint(1, 10)",
            "guess = int(input(\"Guess a number from 1 to 10 : \"))",
            "",
            "if guess == secret:",
            "    print(\"Correct!\")",
            "else:",
            "    print(\"Wrong, the number was\", secret)",
            "",
            "# If the secret number is 7 and the user enters 7:",
            "#   Correct!",
            "",
            "# If the secret number is 7 and the user enters 3:",
            "#   Wrong, the number was 7",
            "",
        ]

        IM_Line4 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Forgetting import: random.randint(1, 6) causes a NameError if import random was never written.",
            "",
            "        - Dropping the module name: After import random, randint(1, 6) causes a NameError. Write random.randint(1, 6).",
            "",
            "        - Both ends included: randint(1, 6) can give 6, unlike range(1, 6), which stops at 5.",
            "",
            "        - Storing shuffle(): colors = random.shuffle(colors) makes colors None. shuffle() changes the list in place.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        IM_box_Example1 = asterisks(IM_Example1)
        IM_box_ExTable1 = asterisks(IM_ExTable1)
        IM_box_Example2 = asterisks(IM_Example2)
        IM_box_Example3 = asterisks(IM_Example3)

        IM_final_box = asterisks(
            IM_Line1 + IM_box_Example1 +
            IM_Line2 + IM_box_ExTable1 + IM_box_Example2 +
            IM_Line3 + IM_box_Example3 +
            IM_Line4
        )

        for IMline in IM_final_box:
            print(IMline)

    def Misc6_Pass():
        PA_Line1 = [
            "",
            "",
            "                   I==================================================================================I",
            "                     I------------I------------>                          <------------I------------I",
            "                     I===> VI <===I===============> THE PASS STATEMENT <===============I===> VI <===I",
            "                     I------------I------------>                          <------------I------------I",
            "                   I==================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "            The pass statement does nothing at all. It is a placeholder for code that you have not written yet.",
            "                Python does not allow an empty block, so pass fills the space and keeps your program valid.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                     1. Why Use pass?",
            "",
            "          After a line that ends with a colon, such as if, else, for or while, Python expects an indented block.",
            "            If the block is empty, Python raises an IndentationError. Writing pass inside the block fixes that.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PA_Example1 = [
            "",
            "                                              EXAMPLE FOR pass                                                ",
            "",
            "",
            "age = 20",
            "",
            "if age >= 18:",
            "    pass                      # To do: add code for adults later",
            "else:",
            "    print(\"Minor\")",
            "",
            "print(\"Program continues\")    # Output: Program continues",
            "",
            "# Without pass, the empty if block above causes an IndentationError",
            "",
        ]

        PA_Line2 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                   2. pass and continue",
            "",
            "                      pass and continue look similar, but they behave very differently inside a loop.",
            "               pass does nothing, so the rest of the block still runs. continue skips the rest of the block.",
            "                                          (See \"Loop Control\" under \"5 - Loops\")",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        PA_Example2 = [
            "",
            "                                        EXAMPLE FOR pass AND continue                                         ",
            "",
            "",
            "for x in range(1, 4):",
            "    if x == 2:",
            "        pass",
            "    print(x)",
            "",
            "# Output: 1, 2, 3 (pass does nothing, so 2 is still displayed)",
            "",
            "",
            "for x in range(1, 4):",
            "    if x == 2:",
            "        continue",
            "    print(x)",
            "",
            "# Output: 1, 3 (continue skips the print for 2)",
            "",
        ]

        PA_Line3 = [
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                            WATCH OUT FOR THESE COMMON MISTAKES",
            "",
            "        - Not a skip: pass does not skip or stop anything. Use continue to skip and break to stop.",
            "",
            "        - An empty block: An if, loop or function with nothing inside causes an IndentationError, so add pass.",
            "",
            "        - Leaving it behind: Remove pass once you write the real code, so no unused placeholders are left.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "",
        ]

        PA_box_Example1 = asterisks(PA_Example1)
        PA_box_Example2 = asterisks(PA_Example2)

        PA_final_box = asterisks(
            PA_Line1 + PA_box_Example1 +
            PA_Line2 + PA_box_Example2 +
            PA_Line3
        )

        for PAline in PA_final_box:
            print(PAline)

    while True:
        Misc_Choice = show_menu(Misc_Submenu).lower()

        if Misc_Choice in ["1", "built-in functions"]:
            print("\n", chose(), "1 - Built-in Functions\n")
            Misc1_BuiltIn()
            print("\n", current(), "\t1 - Built-in Functions")

        elif Misc_Choice in ["2", "string methods"]:
            print("\n", chose(), "2 - String Methods\n")
            Misc2_Strings()
            print("\n", current(), "\t2 - String Methods")

        elif Misc_Choice in ["3", "tuples & sets", "tuples and sets"]:
            print("\n", chose(), "3 - Tuples & Sets\n")
            Misc3_TuplesSets()
            print("\n", current(), "\t3 - Tuples & Sets")

        elif Misc_Choice in ["4", "enumerate() & list comprehension", "enumerate & list comprehension", "enumerate and list comprehension"]:
            print("\n", chose(), "4 - enumerate() & List Comprehension\n")
            Misc4_EnumComp()
            print("\n", current(), "\t4 - enumerate() & List Comprehension")

        elif Misc_Choice in ["5", "importing modules (including random)", "importing modules", "import"]:
            print("\n", chose(), "5 - Importing Modules (including random)\n")
            Misc5_Import()
            print("\n", current(), "\t5 - Importing Modules (including random)")

        elif Misc_Choice in ["6", "the pass statement", "pass statement", "pass"]:
            print("\n", chose(), "6 - The pass Statement\n")
            Misc6_Pass()
            print("\n", current(), "\t6 - The pass Statement")

        elif Misc_Choice in ["7", "return to main menu", "return"]:
            print("\n\nReturning to Main Menu...\n")
            break

        else:
            print("\n\nInvalid Input, Please Try again.\n")


def CodePractice():
    Practice_Submenu = (
        "\n•————————————————————————————————————————————————•\n\n"
        "\tCODING PRACTICE\n"
        "\t1 - Practice Print Statements\n"
        "\t2 - Practice Variables\n"
        "\t3 - Practice Operators\n"
        "\t4 - Practice Conditionals\n"
        "\t5 - Practice Loops\n"
        "\t6 - Practice Lists\n"
        "\t7 - Practice Dictionaries\n"
        "\t8 - Practice Functions\n"
        "\t9 - Return to Main Menu\n"
        "\n•————————————————————————————————————————————————•\n"
    )

    def Prac_AskSolution(solutions):
        while True:
            print("")
            print("•————————————————————————————————————————————————•")
            print("")
            print("Enter 1, 2 or 3 to see a possible solution, or press Enter to go back.")
            Prac_Choice = input("Choice: ").strip()
            print("")
            print("•————————————————————————————————————————————————•")
            print("")

            if Prac_Choice == "":
                break
            elif Prac_Choice in ["1", "2", "3"]:
                for Prac_sol in asterisks(solutions[int(Prac_Choice) - 1]):
                    print(Prac_sol)
            else:
                print("\n\nInvalid Input, Please Try again.\n")

    def Prac1_PrintStatements():
        PR1_Task1 = [
            "",
            "",
            "                 I=======================================================================================I",
            "                   I-----------I------------>                                 <------------I-----------I",
            "                   I===> I <===I===============> PRINT STATEMENTS PRACTICE <===============I===> I <===I",
            "                   I-----------I------------>                                 <------------I-----------I",
            "                 I=======================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "            Time to write code on your own. Open your code editor and write a program for each challenge below.",
            "        Compare your output with the sample output. If you get stuck, you can check a possible solution afterwards.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                   CHALLENGE 1: ABOUT ME",
            "",
            "                                         Create the variables: name, age and city.",
            "                                 Display all three in ONE print() statement, using commas.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR1_Output1 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "Name: Arjhay, Age: 18, City: Lucena",
            "",
        ]

        PR1_Solution1 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 1                                            ",
            "",
            "",
            "name = \"Arjhay\"",
            "age = 18",
            "city = \"Lucena\"",
            "",
            "print(\"Name:\", name, \"Age:\", age, \"City:\", city)",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR1_Task2 = [
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                   CHALLENGE 2: ONE LINE",
            "",
            "                            Use three print() statements to display \"Ako pa ba?\" on ONE line.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR1_Output2 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "Ako pa ba?",
            "",
        ]

        PR1_Solution2 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 2                                            ",
            "",
            "",
            "print(\"Ako\", end=\" \")",
            "print(\"pa\", end=\" \")",
            "print(\"ba?\")",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR1_Task3 = [
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  CHALLENGE 3: NAME CARD",
            "",
            "                        Use ONE print() statement to display the three lines in the sample output.",
            "                                  You will need these escape sequences: \\n   \\t   \\\"   \\\\",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR1_Output3 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "Name:   Rene Baterbonia",
            "Quote:  \"MAMAAAAAAAAAAAAAAAAAA!!!\"",
            "Path:   C:\\Rovelyn\\Bituin ng Mindanao",
            "",
        ]

        PR1_Solution3 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 3                                            ",
            "",
            "",
            "print(\"Name:\\tRene Baterbonia\\nQuote:\\t\\MAMAAAAAAAAAAAAAAAAAA!!!\\\\nPath:\\tC:\\\\Rovelyn\")",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR1_box1 = asterisks(PR1_Output1)
        PR1_box2 = asterisks(PR1_Output2)
        PR1_box3 = asterisks(PR1_Output3)

        PR1_final_box = asterisks(
            PR1_Task1 + PR1_box1 + 
            PR1_Task2 + PR1_box2 + 
            PR1_Task3 + PR1_box3 + 
            [""] + [""]
        )

        for PR1line in PR1_final_box:
            print(PR1line)

        PR1_Solutions = [PR1_Solution1, PR1_Solution2, PR1_Solution3]
        Prac_AskSolution(PR1_Solutions)


    def Prac2_Variables():
        PR2_Task1 = [
            "",
            "",
            "                   I==================================================================================I",
            "                     I------------I------------>                          <------------I------------I",
            "                     I===> II <===I===============> VARIABLES PRACTICE <===============I===> II <===I",
            "                     I------------I------------>                          <------------I------------I",
            "                   I==================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "            Time to write code on your own. Open your code editor and write a program for each challenge below.",
            "        Compare your output with the sample output. If you get stuck, you can check a possible solution afterwards.",
            "                       In a sample output, the text that comes after a colon is what the user typed.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                CHALLENGE 1: AGE NEXT YEAR",
            "",
            "                                           Ask the user for their name and age.",
            "                                   Display the name and how old they will be next year.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR2_Output1 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "Enter your name : Edzil",
            "Enter your age : 19",
            "Edzil will be 20 next year.",
            "",
        ]

        PR2_Solution1 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 1                                            ",
            "",
            "",
            "name = input(\"Enter your name : \")",
            "age = int(input(\"Enter your age : \"))",
            "",
            "print(name, \"will be\", age + 1, \"next year.\")",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR2_Task2 = [
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                CHALLENGE 2: RECTANGLE AREA",
            "",
            "                                     Ask for the length and the width of a rectangle.",
            "                                               Compute and display the area.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR2_Output2 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "Enter the length : 8",
            "Enter the width : 5",
            "The area is 40",
            "",
        ]

        PR2_Solution2 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 2                                            ",
            "",
            "",
            "length = int(input(\"Enter the length : \"))",
            "width = int(input(\"Enter the width : \"))",
            "",
            "area = length * width",
            "",
            "print(\"The area is\", area)",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR2_Task3 = [
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  CHALLENGE 3: SWAP NAMES",
            "",
            "                                      Start with first = \"John\" and second = \"Jane\".",
            "                               Swap the two values in ONE line, then display both variables.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR2_Output3 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "first is Jane",
            "second is John",
            "",
        ]

        PR2_Solution3 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 3                                            ",
            "",
            "",
            "first = \"John\"",
            "second = \"Jane\"",
            "",
            "first, second = second, first",
            "",
            "print(\"first is\", first)",
            "print(\"second is\", second)",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR2_box1 = asterisks(PR2_Output1)
        PR2_box2 = asterisks(PR2_Output2)
        PR2_box3 = asterisks(PR2_Output3)

        PR2_final_box = asterisks(
            PR2_Task1 + PR2_box1 +
            PR2_Task2 + PR2_box2 +
            PR2_Task3 + PR2_box3 +
            [""] + [""]
        )

        for PR2line in PR2_final_box:
            print(PR2line)

        PR2_Solutions = [PR2_Solution1, PR2_Solution2, PR2_Solution3]
        Prac_AskSolution(PR2_Solutions)


    def Prac3_Operators():
        PR3_Task1 = [
            "",
            "",
            "                  I====================================================================================I",
            "                    I-------------I------------>                          <------------I-------------I",
            "                    I===> III <===I===============> OPERATORS PRACTICE <===============I===> III <===I",
            "                    I-------------I------------>                          <------------I-------------I",
            "                  I====================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "            Time to write code on your own! Open your code editor and write a program for each challenge below.",
            "        Compare your output with the sample output. If you get stuck, you can check a possible solution afterwards.",
            "                       In a sample output, the text that comes after a colon is what the user typed.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  CHALLENGE 1: PESO COINS",
            "",
            "                                  Ask for the number of 1-peso, 5-peso and 10-peso coins.",
            "                                      Compute and display the total amount of money.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR3_Output1 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "Number of 1-peso coins : 3",
            "Number of 5-peso coins : 2",
            "Number of 10-peso coins : 4",
            "Total amount is 53 pesos",
            "",
        ]

        PR3_Solution1 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 1                                            ",
            "",
            "",
            "one = int(input(\"Number of 1-peso coins : \"))",
            "five = int(input(\"Number of 5-peso coins : \"))",
            "ten = int(input(\"Number of 10-peso coins : \"))",
            "",
            "total = one * 1 + five * 5 + ten * 10",
            "",
            "print(\"Total amount is\", total, \"pesos\")",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR3_Task2 = [
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                              CHALLENGE 2: HOURS AND MINUTES",
            "",
            "                                               Ask for a number of minutes.",
            "                   Display it as hours and minutes. For example, 135 minutes is 2 hours and 15 minutes.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR3_Output2 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "Enter minutes : 135",
            "2 hours and 15 minutes",
            "",
        ]

        PR3_Solution2 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 2                                            ",
            "",
            "",
            "minutes = int(input(\"Enter minutes : \"))",
            "",
            "hours = minutes // 60",
            "left = minutes % 60",
            "",
            "print(hours, \"hours and\", left, \"minutes\")",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR3_Task3 = [
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                 CHALLENGE 3: VALID SCORE",
            "",
            "                                                     Ask for a score.",
            "                            Display True if the score is from 0 to 100, and False if it is not.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR3_Output3 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "Enter score : 85",
            "True",
            "",
        ]

        PR3_Solution3 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 3                                            ",
            "",
            "",
            "score = int(input(\"Enter score : \"))",
            "",
            "print(score >= 0 and score <= 100)",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR3_box1 = asterisks(PR3_Output1)
        PR3_box2 = asterisks(PR3_Output2)
        PR3_box3 = asterisks(PR3_Output3)

        PR3_final_box = asterisks(
            PR3_Task1 + PR3_box1 +
            PR3_Task2 + PR3_box2 +
            PR3_Task3 + PR3_box3 +
            [""] + [""]
        )

        for PR3line in PR3_final_box:
            print(PR3line)

        PR3_Solutions = [PR3_Solution1, PR3_Solution2, PR3_Solution3]
        Prac_AskSolution(PR3_Solutions)


    def Prac4_Conditionals():
        PR4_Task1 = [
            "",
            "",
            "                  I=====================================================================================I",
            "                    I------------I------------>                             <------------I------------I",
            "                    I===> IV <===I===============> CONDITIONALS PRACTICE <===============I===> IV <===I",
            "                    I------------I------------>                             <------------I------------I",
            "                  I=====================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "            Time to write code on your own! Open your code editor and write a program for each challenge below.",
            "        Compare your output with the sample output. If you get stuck, you can check a possible solution afterwards.",
            "                       In a sample output, the text that comes after a colon is what the user typed.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                 CHALLENGE 1: PASS OR FAIL",
            "",
            "                                                  Ask for a final grade.",
            "             Display Congratulations! You passed the course if it is 75 or above, otherwise Sorry, you failed.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR4_Output1 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "Enter final grade : 82",
            "Congratulations! You passed the course",
            "",
        ]

        PR4_Solution1 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 1                                            ",
            "",
            "",
            "grade = int(input(\"Enter final grade : \"))",
            "",
            "if grade >= 75:",
            "    print(\"Congratulations! You passed the course\")",
            "else:",
            "    print(\"Sorry, you failed\")",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR4_Task2 = [
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                          CHALLENGE 2: POSITIVE, NEGATIVE OR ZERO",
            "",
            "                                                     Ask for a number.",
            "                  Display Positive, Negative or Zero. Test your program with all three kinds of numbers.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR4_Output2 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "Enter a number : -5",
            "Negative",
            "",
        ]

        PR4_Solution2 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 2                                            ",
            "",
            "",
            "number = int(input(\"Enter a number : \"))",
            "",
            "if number > 0:",
            "    print(\"Positive\")",
            "elif number < 0:",
            "    print(\"Negative\")",
            "else:",
            "    print(\"Zero\")",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR4_Task3 = [
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                             CHALLENGE 3: POSITIVE EVEN OR ODD",
            "",
            "                          Ask for a number. If it is positive, display whether it is even or odd.",
            "                                   If it is not positive, display Not a positive number.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR4_Output3 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "Enter a number : 7",
            "Positive odd number",
            "",
        ]

        PR4_Solution3 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 3                                            ",
            "",
            "",
            "number = int(input(\"Enter a number : \"))",
            "",
            "if number > 0:",
            "    if number % 2 == 0:",
            "        print(\"Positive even number\")",
            "    else:",
            "        print(\"Positive odd number\")",
            "else:",
            "    print(\"Not a positive number\")",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR4_box1 = asterisks(PR4_Output1)
        PR4_box2 = asterisks(PR4_Output2)
        PR4_box3 = asterisks(PR4_Output3)

        PR4_final_box = asterisks(
            PR4_Task1 + PR4_box1 +
            PR4_Task2 + PR4_box2 +
            PR4_Task3 + PR4_box3 +
            [""] + [""]
        )

        for PR4line in PR4_final_box:
            print(PR4line)

        PR4_Solutions = [PR4_Solution1, PR4_Solution2, PR4_Solution3]
        Prac_AskSolution(PR4_Solutions)


    def Prac5_Loops():
        PR5_Task1 = [
            "",
            "",
            "                      I============================================================================I",
            "                        I-----------I------------>                      <------------I-----------I",
            "                        I===> V <===I===============> LOOPS PRACTICE <===============I===> V <===I",
            "                        I-----------I------------>                      <------------I-----------I",
            "                      I============================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "            Time to write code on your own! Open your code editor and write a program for each challenge below.",
            "        Compare your output with the sample output. If you get stuck, you can check a possible solution afterwards.",
            "                       In a sample output, the text that comes after a colon is what the user typed.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                             CHALLENGE 1: MULTIPLICATION TABLE",
            "",
            "                                                     Ask for a number.",
            "                                      Display its multiplication table from 1 to 10.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR5_Output1 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "Enter a number : 5",
            "5 x 1 = 5",
            "5 x 2 = 10",
            "5 x 3 = 15",
            "5 x 4 = 20",
            "5 x 5 = 25",
            "5 x 6 = 30",
            "5 x 7 = 35",
            "5 x 8 = 40",
            "5 x 9 = 45",
            "5 x 10 = 50",
            "",
        ]

        PR5_Solution1 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 1                                            ",
            "",
            "",
            "number = int(input(\"Enter a number : \"))",
            "",
            "for i in range(1, 11):",
            "    print(number, \"x\", i, \"=\", number * i)",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR5_Task2 = [
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  CHALLENGE 2: FACTORIAL",
            "",
            "                                        Ask for a number and display its factorial.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR5_Output2 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "Enter a number : 5",
            "The factorial of 5 is 120",
            "",
        ]

        PR5_Solution2 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 2                                            ",
            "",
            "",
            "number = int(input(\"Enter a number : \"))",
            "",
            "result = 1",
            "",
            "for i in range(1, number + 1):",
            "    result *= i",
            "",
            "print(\"The factorial of\", number, \"is\", result)",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR5_Task3 = [
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                             CHALLENGE 3: ODD AND EVEN COUNTER",
            "",
            "                                                    Ask for 5 numbers.",
            "                             Count and display how many of them are even and how many are odd.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR5_Output3 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "Enter number 1 : 4",
            "Enter number 2 : 7",
            "Enter number 3 : 10",
            "Enter number 4 : 3",
            "Enter number 5 : 8",
            "Even numbers : 3",
            "Odd numbers : 2",
            "",
        ]

        PR5_Solution3 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 3                                            ",
            "",
            "",
            "even = 0",
            "odd = 0",
            "",
            "for x in range(1, 6):",
            "    n = int(input(\"Enter number \" + str(x) + \" : \"))",
            "    if n % 2 == 0:",
            "        even += 1",
            "    else:",
            "        odd += 1",
            "",
            "print(\"Even numbers :\", even)",
            "print(\"Odd numbers :\", odd)",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR5_box1 = asterisks(PR5_Output1)
        PR5_box2 = asterisks(PR5_Output2)
        PR5_box3 = asterisks(PR5_Output3)

        PR5_final_box = asterisks(
            PR5_Task1 + PR5_box1 +
            PR5_Task2 + PR5_box2 +
            PR5_Task3 + PR5_box3 +
            [""] + [""]
        )

        for PR5line in PR5_final_box:
            print(PR5line)

        PR5_Solutions = [PR5_Solution1, PR5_Solution2, PR5_Solution3]
        Prac_AskSolution(PR5_Solutions)


    def Prac6_Lists():
        PR6_Task1 = [
            "",
            "",
            "                     I==============================================================================I",
            "                       I------------I------------>                      <------------I------------I",
            "                       I===> VI <===I===============> LISTS PRACTICE <===============I===> VI <===I",
            "                       I------------I------------>                      <------------I------------I",
            "                     I==============================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "            Time to write code on your own! Open your code editor and write a program for each challenge below.",
            "        Compare your output with the sample output. If you get stuck, you can check a possible solution afterwards.",
            "                       In a sample output, the text that comes after a colon is what the user typed.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                CHALLENGE 1: SHOPPING LIST",
            "",
            "                                       Start with items = [\"rice\", \"eggs\", \"milk\"].",
            "                           Add bread to the end, add coffee to the front, then display the list.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR6_Output1 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "['coffee', 'rice', 'eggs', 'milk', 'bread']",
            "",
        ]

        PR6_Solution1 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 1                                            ",
            "",
            "",
            "items = [\"rice\", \"eggs\", \"milk\"]",
            "",
            "items.append(\"bread\")",
            "items.insert(0, \"coffee\")",
            "",
            "print(items)",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR6_Task2 = [
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                CHALLENGE 2: SORT AND SLICE",
            "",
            "                                      Start with numbers = [45, 12, 78, 33, 90, 21].",
            "              Sort the list from highest to lowest and display it, then display only the first three numbers.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR6_Output2 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "[90, 78, 45, 33, 21, 12]",
            "[90, 78, 45]",
            "",
        ]

        PR6_Solution2 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 2                                            ",
            "",
            "",
            "numbers = [45, 12, 78, 33, 90, 21]",
            "",
            "numbers.sort(reverse=True)",
            "",
            "print(numbers)",
            "print(numbers[:3])",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR6_Task3 = [
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                               CHALLENGE 3: SEARCH THE LIST",
            "",
            "                           Start with numbers = [90, 77, 56, 1, 2]. Ask for a number to search.",
            "                        Display its index number if it is in the list, otherwise display not found.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR6_Output3 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "Enter number to search : 56",
            "56 found at index 2",
            "",
        ]

        PR6_Solution3 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 3                                            ",
            "",
            "",
            "numbers = [90, 77, 56, 1, 2]",
            "",
            "sn = int(input(\"Enter number to search : \"))",
            "",
            "if sn in numbers:",
            "    print(sn, \"found at index\", numbers.index(sn))",
            "else:",
            "    print(sn, \"not found.\")",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR6_box1 = asterisks(PR6_Output1)
        PR6_box2 = asterisks(PR6_Output2)
        PR6_box3 = asterisks(PR6_Output3)

        PR6_final_box = asterisks(
            PR6_Task1 + PR6_box1 +
            PR6_Task2 + PR6_box2 +
            PR6_Task3 + PR6_box3 + 
            [""] + [""]
        )

        for PR6line in PR6_final_box:
            print(PR6line)

        PR6_Solutions = [PR6_Solution1, PR6_Solution2, PR6_Solution3]
        Prac_AskSolution(PR6_Solutions)


    def Prac7_Dictionaries():
        PR7_Task1 = [
            "",
            "",
            "                 I=======================================================================================I",
            "                   I-------------I------------>                             <------------I-------------I",
            "                   I===> VII <===I===============> DICTIONARIES PRACTICE <===============I===> VII <===I",
            "                   I-------------I------------>                             <------------I-------------I",
            "                 I=======================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "            Time to write code on your own! Open your code editor and write a program for each challenge below.",
            "        Compare your output with the sample output. If you get stuck, you can check a possible solution afterwards.",
            "                       In a sample output, the text that comes after a colon is what the user typed.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  CHALLENGE 1: AGE FINDER",
            "",
            "                        Start with ages = {\"Summer\": 20, \"Autumn\": 22, \"Winter\": 19}. Ask for a name.",
            "                    Display that person's age, or Name not found if the name is not in the dictionary.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR7_Output1 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "Enter a name : Autumn",
            "Age : 22",
            "",
        ]

        PR7_Solution1 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 1                                            ",
            "",
            "",
            "ages = {\"Summer\": 20, \"Autumn\": 22, \"Winter\": 19}",
            "",
            "name = input(\"Enter a name : \")",
            "",
            "print(\"Age :\", ages.get(name, \"Name not found\"))",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR7_Task2 = [
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                              CHALLENGE 2: UPDATE THE GRADES",
            "",
            "                                  Start with grades = {\"John\": 90, \"Jim\": 87, \"Jel\": 85}.",
            "                       Change Jim to 92, add Juan with 97, remove Jel, then display the dictionary.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR7_Output2 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "{'John': 90, 'Jim': 92, 'Juan': 97}",
            "",
        ]

        PR7_Solution2 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 2                                            ",
            "",
            "",
            "grades = {\"John\": 90, \"Jim\": 87, \"Jel\": 85}",
            "",
            "grades[\"Jim\"] = 92",
            "grades[\"Juan\"] = 97",
            "grades.pop(\"Jel\")",
            "",
            "print(grades)",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR7_Task3 = [
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                CHALLENGE 3: STUDENT REPORT",
            "",
            "                         Ask for the name and grade of 3 students and store them in a dictionary.",
            "                                     Then display the name and grade of every student.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR7_Output3 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "Enter student name : Ana",
            "Enter grade : 92",
            "Enter student name : Ben",
            "Enter grade : 78",
            "Enter student name : Cara",
            "Enter grade : 85",
            "Ana grade is 92",
            "Ben grade is 78",
            "Cara grade is 85",
            "",
        ]

        PR7_Solution3 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 3                                            ",
            "",
            "",
            "students = {}",
            "",
            "for x in range(3):",
            "    name = input(\"Enter student name : \")",
            "    grade = int(input(\"Enter grade : \"))",
            "    students[name] = grade",
            "",
            "for name, grade in students.items():",
            "    print(name, \"grade is\", grade)",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR7_box1 = asterisks(PR7_Output1)
        PR7_box2 = asterisks(PR7_Output2)
        PR7_box3 = asterisks(PR7_Output3)

        PR7_final_box = asterisks(
            PR7_Task1 + PR7_box1 +
            PR7_Task2 + PR7_box2 +
            PR7_Task3 + PR7_box3 + 
            [""] + [""]
        )

        for PR7line in PR7_final_box:
            print(PR7line)

        PR7_Solutions = [PR7_Solution1, PR7_Solution2, PR7_Solution3]
        Prac_AskSolution(PR7_Solutions)


    def Prac8_Functions():
        PR8_Task1 = [
            "",
            "",
            "                 I======================================================================================I",
            "                   I--------------I------------>                          <------------I--------------I",
            "                   I===> VIII <===I===============> FUNCTIONS PRACTICE <===============I===> VIII <===I",
            "                   I--------------I------------>                          <------------I--------------I",
            "                 I======================================================================================I",
            "",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "            Time to write code on your own! Open your code editor and write a program for each challenge below.",
            "        Compare your output with the sample output. If you get stuck, you can check a possible solution afterwards.",
            "                       In a sample output, the text that comes after a colon is what the user typed.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                  CHALLENGE 1: SAY HELLO",
            "",
            "            Define a function named greet with one parameter called name. It should display Hello and the name.",
            "                                         Call it twice, with two different names.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR8_Output1 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "Hello Ankle ni Rene",
            "Hello Kapatid ni Rovelyn",
            "",
        ]

        PR8_Solution1 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 1                                            ",
            "",
            "",
            "def greet(name):",
            "    print(\"Hello\", name)",
            "",
            "greet(\"Ankle ni Rene\")",
            "greet(\"Kapatid ni Rovelyn\")",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR8_Task2 = [
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                               CHALLENGE 2: ADD TWO NUMBERS",
            "",
            "                         Define a function named add that takes two numbers and returns their sum.",
            "                                 Call it with 5 and 3 and display The sum of 5 and 3 is 8.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR8_Output2 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "The sum of 5 and 3 is 8",
            "",
        ]

        PR8_Solution2 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 2                                            ",
            "",
            "",
            "def add(n1, n2):",
            "    return n1 + n2",
            "",
            "print(\"The sum of 5 and 3 is\", add(5, 3))",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR8_Task3 = [
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
            "                                                 CHALLENGE 3: EVEN OR ODD",
            "",
            "                    Define a function named is_even that takes a number and returns True if it is even.",
            "                                 Inside main(), ask for a number and display Even or Odd.",
            "",
            "I-------------------------------------------------------------------------------------------------------------------------I",
            "",
        ]

        PR8_Output3 = [
            "",
            "                                                SAMPLE OUTPUT                                                 ",
            "",
            "",
            "Enter a number : 12",
            "Even",
            "",
        ]

        PR8_Solution3 = [
            "",
            "                                          SOLUTION FOR CHALLENGE 3                                            ",
            "",
            "",
            "def is_even(number):",
            "    return number % 2 == 0",
            "",
            "def main():",
            "    n = int(input(\"Enter a number : \"))",
            "    if is_even(n):",
            "        print(\"Even\")",
            "    else:",
            "        print(\"Odd\")",
            "",
            "main()",
            "",
            "# Your code may look different. It is correct if the output is the same.",
            "",
        ]

        PR8_box1 = asterisks(PR8_Output1)
        PR8_box2 = asterisks(PR8_Output2)
        PR8_box3 = asterisks(PR8_Output3)

        PR8_final_box = asterisks(
            PR8_Task1 + PR8_box1 +
            PR8_Task2 + PR8_box2 +
            PR8_Task3 + PR8_box3 +
            [""] + [""]
        )

        for PR8line in PR8_final_box:
            print(PR8line)

        PR8_Solutions = [PR8_Solution1, PR8_Solution2, PR8_Solution3]
        Prac_AskSolution(PR8_Solutions)


    while True:
        Practice_Choice = show_menu(Practice_Submenu).lower()

        if Practice_Choice in ["1", "print statements"]:
            print("\n", chose(), "1 - Practice Print Statements\n")
            Prac1_PrintStatements()
            print("\n", current(), "\t1 - Practice Print Statements")

        elif Practice_Choice in ["2", "variables"]:
            print("\n", chose(), "2 - Practice Variables\n")
            Prac2_Variables()
            print("\n", current(), "\t2 - Practice Variables")

        elif Practice_Choice in ["3", "operators"]:
            print("\n", chose(), "3 - Practice Operators\n")
            Prac3_Operators()
            print("\n", current(), "\t3 - Practice Operators")

        elif Practice_Choice in ["4", "conditionals"]:
            print("\n", chose(), "4 - Practice Conditionals\n")
            Prac4_Conditionals()
            print("\n", current(), "\t4 - Practice Conditionals")

        elif Practice_Choice in ["5", "loops"]:
            print("\n", chose(), "5 - Practice Loops\n")
            Prac5_Loops()
            print("\n", current(), "\t5 - Practice Loops")

        elif Practice_Choice in ["6", "lists"]:
            print("\n", chose(), "6 - Practice Lists\n")
            Prac6_Lists()
            print("\n", current(), "\t6 - Practice Lists")

        elif Practice_Choice in ["7", "dictionaries"]:
            print("\n", chose(), "7 - Practice Dictionaries\n")
            Prac7_Dictionaries()
            print("\n", current(), "\t7 - Practice Dictionaries")

        elif Practice_Choice in ["8", "functions"]:
            print("\n", chose(), "8 - Practice Functions\n")
            Prac8_Functions()
            print("\n", current(), "\t8 - Practice Functions")

        elif Practice_Choice in ["9", "return to main menu", "return"]:
            print("\n\nReturning to Main Menu...\n")
            break

        else:
            print("\n\nInvalid Input, Please Try again.\n")

# ------------------------------------------- MAINMENU ---------------------------------------------------- #
Menu = (
    "\n•————————————————————————————————————————————————•\n\n"
    "\t MAIN MENU\n"
    "\t 1 - PRINT STATEMENTS\n"
    "\t 2 - VARIABLES\n"
    "\t 3 - OPERATORS\n"
    "\t 4 - CONDITIONALS\n"
    "\t 5 - LOOPS\n"
    "\t 6 - LISTS\n"
    "\t 7 - DICTIONARIES\n"
    "\t 8 - FUNCTIONS\n"
    "\t 9 - MISCELLANEOUS\n"
    "\t10 - CODING PRACTICE\n"
    "\t11 - EXIT PROGRAM\n"
    "\n•————————————————————————————————————————————————•\n"
)
def MainMenu():
    while True:
        choice = show_menu(Menu).lower()

        if choice in ["1", "print statements"]:
            print("\n",chose(), "1 - Print Statements")
            PrintStatements()

        elif choice in ["2", "variables"]:
            print("\n",chose(), "2 - Variables")
            Variables()

        elif choice in ["3", "operators"]:
            print("\n",chose(), "3 - Operators")
            Operators()

        elif choice in ["4", "conditionals"]:
            print("\n",chose(), "4 - Conditionals")
            Conditionals()

        elif choice in ["5", "loops"]:
            print("\n",chose(), "5 - Loops")
            Loops()

        elif choice in ["6", "lists"]:
            print("\n",chose(), "6 - Lists")
            List()

        elif choice in ["7", "dictionaries"]:
            print("\n",chose(), "7 - Dictionaries")
            Dictionaries()

        elif choice in ["8", "functions"]:
            print("\n",chose(), "8 - Functions")
            Functions()

        elif choice in ["9", "miscellaneous"]:
            print("\n",chose(), "9 - Miscellaneous")
            Miscellaneous()

        elif choice in ["10", "coding practice", "practice"]:
            print("\n",chose(), "10 - Coding Practice")
            CodePractice()

        elif choice in ["11", "exit", "exit program"]:
            print("\n",chose(), "11 - Exit Program\n\n•————————————————————————————————————————————————•")
            break
        else:
            print("\n\nInvalid Input, Please Try again.\n")

MainMenu()
