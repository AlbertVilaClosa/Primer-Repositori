from ciutats import ciutats

cp = int(input("Introdueix un codi postal: "))

trobat = False

for ciutat, dades in ciutats.items():
    if dades["cp"] == cp:
        print("La ciutat és:", ciutat)
        trobat = True

if not trobat:
    print("Codi postal no trobat")