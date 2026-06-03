#questo programma permette di generare una password partendo dal chiedere all'utente la lunghezza di quest'ultima,successivamente viene chiesto all'utente
#quali caratteri obbligatori desidere inserire come minuscole,maiuscole,numeri o simboli,infine genera la password in qualche istante e ne trae il risultato
import string,random
def genera_password(l,minuscole = True,numeri = True,maiuscole = True,simboli = True):
    pool = string.ascii_lowercase
    obbligatori = list()
    if(maiuscole):
        pool += string.ascii_uppercase
        obbligatori.append(random.choice(string.ascii_uppercase))
    if(simboli):
        pool += string.punctuation
        obbligatori.append(random.choice(string.punctuation))
    if(numeri):
        pool += string.digits
        obbligatori.append(random.choice(string.digits))
    if(minuscole):
        obbligatori.append(random.choice(string.ascii_lowercase))
    resto = [random.choice(pool) for _ in range(l-len(obbligatori))]
    password = obbligatori+resto
    random.shuffle(password)
    return "".join(password)
def verifica(frase):
    while True:
        risposta = input(frase)
        if risposta == "y" or risposta == "n":
            return risposta == "y"
        print("inserisci solo y o n,riprovare")
minuscole = True
numeri = True
maiuscole = True
simboli = True
l = -1
while(l<0):
    try:
        l = int(input("inserisci la lunghezza della password : "))
        break;
    except ValueError:
        print("devi inserire un numero valido,riprova")
print(genera_password(l,verifica("vuoi inserire delle minuscole obbligatorie?Y/n"),verifica("vuoi inserire dei numeri obbligatori?y/n"),verifica("vuoi inserire delle maiuscole obbligatorie? y/n"),verifica("vuoi inserire dei simboli obbligatori? y/n")))