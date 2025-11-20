from art import logo
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
end_game = False

print(logo)
while end_game == False:
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))
    def caesar(original_text, shift_amount, encode_or_decode):
        output_text = ""
        for letter in original_text:
            if letter not in alphabet:
                output_text += letter
            else:
                if encode_or_decode == "decode":
                    shift_amount *= -1

                shifted_position = alphabet.index(letter) + shift_amount
                shifted_position %= len(alphabet)  # Making sure we don't get an error when we reach the end of the list
                output_text += alphabet[shifted_position]
        print(f"Here is an {encode_or_decode}d result: '{output_text}'")
    caesar(text, shift, direction)
    finish = input("Type 'yes' if you want to go again. Otherwise type 'no'.\n")
    if finish == "yes":
        end_game = False
    elif finish == "no":
        end_game = True