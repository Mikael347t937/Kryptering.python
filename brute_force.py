import string

alphabet = string.ascii_lowercase

encrypted = input("Skriv inn den krypterte meldingen: ")

for key in range(1, 26):
    part1 = alphabet[key:]
    part2 = alphabet[:key]

    shifted = part1 + part2

    table = str.maketrans(shifted, alphabet)

    decrypted = encrypted.translate(table)

    print("Nøkkel:", key, "Melding:", decrypted)