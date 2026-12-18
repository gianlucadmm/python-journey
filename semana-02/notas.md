# Notas de la semana 2

While: es un bloque de codigo que se repetira tantas veces como queramos, lo hace preguntando una y otra vez y se repite mientras la condicion sea verdadera
```python
i = 0
while i < 3:
    print("meow")
    i += 1

# Imprimira "meow" 3 veces
```

For: otro tipo de bucle, que tiene otros usos como iterar sobre una lista, etc.
```python
for i in [0, 1, 2]:
    print(i)
# Imprime
# 0
# 1
# 2
```
Lista: una lista de cosas, como en el mundo real, pero en python
```python
lista = ["Hola", 1, True, None, "Puedes guardar lo que quieras en una lista"]
```
Range: es una funcion de python que te devuelve un rango, necesita un argumento como minimo que es el nummero al que va a llegar, pero es excluyente, es decir, llega hasta el ultimo numero - 1
```python
# Se suele combinar con un bucle for para repetir algo n cantidad de veces
for i in range(3):
    print(i + 1, "Hola", sep=", ")
```
Len: te dira la longitud de una lista y varias cosas mas
Diccionarios: son un tipo de dato donde a llave (key) se le asigna un valor (value), en resumen, un diccionario es una collecion de key, value, pairs, te permite asociar algo, con otra cosa
```python
diccionario = {"clave": "valor"}
print(diccionario["clave"])
# Imprime "valor"
```
None: representa la ausencia de un valor
.pop(): Elimina el ultimo valor de una lista
Excepcion: es un error que ocurre al ejecutar. Si no la capturas, el programa se detiene.
try: Trata de ejecutar un bloque de codigo, si no hay excepciones, se ejecuta con normalidad
except: Si no se ejecuta el bloque de codigo del try, y especificas la excepcion, se ejecuta este bloque
else: se ejecuta si no hubo error
Si capturas todo, escondes errores reales, por eso es bueno especificar el tipo de error
