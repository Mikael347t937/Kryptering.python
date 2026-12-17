import string

word_list = ["hei", "jeg", "du", "er", "det",
             "en", "som", "har", "ikke", "dette",
             "melding", "hemmelig", "tester"]

alphabet = string.ascii_lowercase

encrypted = input("Skriv inn den krypterte meldingen: ")

message = decrypted.lower().split()





for key in range(1, 26):
    part1 = alphabet[key:]
    part2 = alphabet[:key]

    shifted = part1 + part2

    table = str.maketrans(shifted, alphabet)

    decrypted = encrypted.translate(table)

    
    print(message)

    print("Nøkkel:", key, "Melding:", decrypted)

