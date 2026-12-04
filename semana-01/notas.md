# Notas de la semana 1
- Función: una función es un bloque de código que permite hacer algo en específico
```python
print("hello, world") # Imprime hello, world
```

- Variable: una variable es un nombre que apunta a un dato en la memoria
```python
name = "Gianluca"
print(name) # Imprime Gianluca
```
- Argumento: es un dato que se le pasa a una función

- Como redondear a tantos decimales: con round() o con f string en :.2f
- Como separar cifras en coma: con f string :,
```python
x = 10
y = 3
z = round(x / y, 2)
print(Z) # Redondea con round
print(f"{x / y:.2f}) # Redondea con f string
print(f"{1000:,}) # Formatea miles con f string
```

Condicionales:
if: si se cumple la condicion se ejecuta
elif: si no se cumplio la condicion del if, se verifica esta, si se cumple, se ejecuta
else: si no se cumple ninguna de las condiciones se ejecuta
or: si se cumple una de las condiciones, se ejecuta
and: se ejecuta solo si se cumplen todas las condiciones
```python
x = 2
y = 3
if x > 3:
    print("x es mayor que y")
elif x < y:
    print("x es menor que y")
else:
    print("x es igual a y")
```
Operadores:
+ = suma
- = resta
/ = division
// = division entera
% = modulo, se queda con el resto de la division
** = potencia
* = multiplicacion
== = comparador de igualdad
!= = no es igual a

Booleano: es un tipo de dato que puede ser verdadero o falso

Por que importa el orden de las condiciones?
Importa porque python revisa de arriba a abajo, mira el siguiente ejemplo

```python
age = 20
if age >= 13:
    print("Es mayor que 13")
elif age >= 18:
    print("Es mayor que 18")
# Se ejecutara el es mayor que 13, y no se ejecutara el es mayor que 18, ya que apenas se cumple la primera condicion se cierra el bloque del if
```