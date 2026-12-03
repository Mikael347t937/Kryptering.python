import string

plain_text = input("Skriv din hemmelige melding: ")
shift = int(input("Skriv din hemmelige nøkkel: "))


shift %= 26

alphabet = string.ascii_lowercase

part1 = alphabet[shift:]
part2 = alphabet[:shift]

shifted = part1 + part2

table = str.maketrans(alphabet, shifted)

encrypted = plain_text.translate(table)

print(encrypted)


def decrypt():
    key = int(input("Skriv inn nøkkelen: "))

    if key == shift:
        print(plain_text)
    else:
        print("Feil nøkkel!")

decrypt()