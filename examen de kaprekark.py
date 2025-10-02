print("Ingresa una MATRIZ  con 4 numeros diferentes.")
a = int(input("Fila 1, Col 1: "))
b = int(input("Fila 1, Col 2: "))
c = int(input("Fila 2, Col 1: "))
d = int(input("Fila 2, Col 2: "))

x = [a, b, c, d]
iguales = 0
for i in range(4):
    for j in range(i+1, 4):
        if x[i] == x[j]:
            iguales = 1
if iguales == 1:
    print("Deben ser 4 numeros diferentes.")
else:
    n = a*1000 + b*100 + c*10 + d
    print("Numero inicial:", n)
    for paso in range(8):
        if n == 6174:
            print("Llegaste a 6174 en", paso, "setsitos")
            break
        d1 = (n // 1000) % 10
        d2 = (n // 100) % 10
        d3 = (n // 10) % 10
        d4 = n % 10
        v = [d1, d2, d3, d4]
        for i in range(3):
            for j in range(i+1, 4):
                if v[j] < v[i]:
                    sexo = v[i]
                    v[i] = v[j]
                    v[j] = sexo
        asc = v[0]*1000 + v[1]*100 + v[2]*10 + v[3]
        des = v[3]*1000 + v[2]*100 + v[1]*10 + v[0]
        sexo = des - asc
        print(des, "-", asc, "=", sexo)
        n = sexo
    if n != 6174:
        print("No se alcanzo 6174.")
