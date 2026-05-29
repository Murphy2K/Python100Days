alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
text = input(str("Type your message:\n")).lower()
shift = int(input("Type the shift number:\n"))

#TODO-1: Create a function called 'encrypt' that takes the 'text' and 'shift' as inputs.

output = []
def encrypt():
    for input_letter in text:
        output_letter = 0
        if input_letter == " ":                             #In case if input is not letter but is space
            output_letter = input_letter
            output.append(output_letter)
        else:
            number = shift + alphabet.index(input_letter)   #will find letter position from [alphabet] and add "shift" to it
            if number > 25:                                 #In case if new letter position is out of range...
                number = number - 26                        #... remove 26 (26 letters in alphabet)
            output_letter = alphabet[number]                #Will find shifted letter fom alphabet
            output.append(output_letter)
    print(f"The encoded text is ", ''.join(output))
            

def decrypt():
    for input_letter in text:
        output_letter = 0
        if input_letter == " ":                             #In case if input is not letter but is space
            output_letter = input_letter
            output.append(output_letter)
        else:
            number = alphabet.index(input_letter) - shift   #will find letter position from [alphabet] and add "shift" to it
            if number < 0:                                 #In case if new letter position is out of range...
                number = number + 26                        #... add 26 (26 letters in alphabet)
            output_letter = alphabet[number]                #Will find shifted letter fom alphabet
            output.append(output_letter)
    print(f"The encoded text is ", ''.join(output))
        
if direction == "encode":
    encrypt()
elif direction == "decode":
    decrypt()


    #TODO-2: Inside the 'encrypt' function, shift each letter of the 'text' forwards in the alphabet by the shift amount and print the encrypted text.  
    #e.g. 
    #plain_text = "hello"
    #shift = 5
    #cipher_text = "mjqqt"
    #print output: "The encoded text is mjqqt"

    ##HINT: How do you get the index of an item in a list:
    #https://stackoverflow.com/questions/176918/finding-the-index-of-an-item-in-a-list

    ##🐛Bug alert: What happens if you try to encode the word 'civilization'?🐛

#TODO-3: Call the encrypt function and pass in the user inputs. You should be able to test the code and encrypt a message. 
