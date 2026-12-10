dinero_ganado = 120
dinero_gastado = 60

if dinero_ganado >= 100:
    if dinero_gastado < 50:
        print("Te queda dinero.")
    else: print ("Deja de gastar tanto.")
elif dinero_ganado >= 50:
    if dinero_gastado <= 25:
        print("Te queda poco.")
else:
    print("eres un pobre")

