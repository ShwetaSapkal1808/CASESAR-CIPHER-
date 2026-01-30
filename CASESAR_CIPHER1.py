# # function with input
# def greet(name):
#     print("hello",name)
# greet("shweta")

# # math's using function
# def multiplication(a,b):
#     return a*b
# result = multiplication(3,5)
# print(f"the result of multiplication is {result}")

# # function with 2 parameters
# def greet1(name,location):
#     print(f"my name is {name}")
#     print(f"i am from {location}")
# greet1("shree","pune")


# def add (a,b):
#     return a+b
# result = add(8,7)
# print(result)


alphabet = ['a','b','c','d','e','f','g','h','i','j','k','l',
            'm','n','o','p','q','r','s','t','u','v','w','x','y','z']




def casesar (original_text,shift_number,encode_or_decode):
     output_text =""
     if encode_or_decode == "decode":
                shift_number *= -1


     for letter in original_text:

        if letter not in alphabet:
            output_text+= letter
        else:
           
            shift_position = alphabet.index(letter)+shift_number
            shift_position %= len(alphabet)
            output_text += alphabet[shift_position]

     print(f"Here is the {encode_or_decode} result  :- \n",output_text)



should_continue = True

while should_continue:
    direction = input("type encode to to encrypt ,type decode to decrypt :\n").lower()
    text = input("enter your message :\n").lower()
    shift =int(input("enter the shift number :\n"))

    casesar(original_text=text,shift_number=shift,encode_or_decode=direction)

    restart= (input("type 'yes'if you want to go again . otherwise ,type 'no' .\n").lower())
    if restart == "no":
        should_continue = False
        print("GOODBYE")