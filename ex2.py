def c(n):
    if n == 0:
        return c0
    else:
        return (c(n - 1) + 12 * m) * (1 + t / 100)

print("Calcul du capital acquis et de ses intérêts versés lorsque les intérêts sont calculés une fois par an.")

c0 = float(input("Entrez le placement de départ : "))
m = float(input("Entrez le montant du versement mensuel : "))
t = float(input("Entrez le taux annuel en % : "))
na = int(input("Entrez le nombre d'années : "))

capital = c(na)
capital_sans_interets = c0 + 12 * m * na
interets = capital - capital_sans_interets

print("Le capital acquis avec intérêts est de", round(capital, 2), "euros.")
print("Les intérêts gagnés au taux annuel de", t, "% sont de", round(interets, 2), "euros.")
print("Sans placement avec intérêts le capital acquis serait de", round(capital_sans_interets, 2), "euros.")