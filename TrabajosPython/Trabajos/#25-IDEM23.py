listaAlumnos = []
listaSobresalientes = []
numAlumno = []
num = 0
numCalif = 0
calif = 0
promedio = 0
nombre = ""

while True:
    try:
        numsCalif = int(input("Ingresa la cantidad de números a ingresar (>=1): "))
        while numsCalif < 1 :
            numsCalif = int(input("ERROR: Ingresa la cantidad de números a ingresar (>=1): "))
        break
    except ValueError:
        print("ERROR: Ingresa solo números enteros.")

for i in range(numsCalif):
    while True:
        try:
            nombre = input(f"Ingresa el nombre del alumno {i+1}: ")
            while len(nombre.strip()) < 1:
                nombre = input(f"ERROR: Ingresa el nombre del alumno {i+1}: ")
            
            calif = float(input(f"Ingresa la calificación de {nombre}: "))
            while calif < 0 or calif > 100:
                calif = float(input(f"ERROR: Ingresa una calificación válida (0-100) para {nombre}: "))

            num = i+1
            listaAlumnos.append([num, nombre, calif])
            break 
        except ValueError:
            print("ERROR: Ingresa un número válido para la calificación.")

for l in range(len(listaAlumnos)):
    promedio += listaAlumnos[l][2]

promedio = promedio / numsCalif

for j in range(len(listaAlumnos)):
    if listaAlumnos[j][2] > promedio:
        listaSobresalientes.append(listaAlumnos[j])

if len(listaSobresalientes) > 0:
    print("El promedio es de ", promedio)
    for k in range(len(listaSobresalientes)):
        print(f"Alumno sobresaliente {listaSobresalientes[k][0]}: {listaSobresalientes[k][1]} {listaSobresalientes[k][2]}")
else:
    print("No hubo alumnos sobresalientes.")