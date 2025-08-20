
#actividad 1

print ('Hola Mundo');

#actividad 2

nombre = input('Ingrese su nombre: ');
print(f"Hola {nombre}!");

#actividad 3

nombre = input('Ingrese su nombre: ');
apellido = input('Ingrese su apellido: ');
edad = input('Ingrese su edad: ');
residencia = input('Ingrese su lugar de residencia: ');
print(f"Soy {nombre} {apellido}, tengo {edad} años y vivo en {residencia}.");

#actividad 4

radio = float(input('Ingrese el radio del círculo: '));
import math
area = math.pi * (radio ** 2)   
perimetro = 2 * math.pi * radio
print(f"El área del círculo es: {area} y el perímetro es: {perimetro}.");

#actividad 5

segundos = int(input('Ingrese la cantidad de segundos: '));
horas = segundos // 3600;
print(f"{segundos} segundos es igual a {horas}horas.");

#actividad 6

tablaMultiplicar = int(input('Ingrese un número y le diré la tabla de multiplicar'));

uno = tablaMultiplicar * 1;
dos = tablaMultiplicar * 2;
tres = tablaMultiplicar * 3;
cuatro = tablaMultiplicar * 4;
cinco = tablaMultiplicar * 5;
seis = tablaMultiplicar * 6;
siete = tablaMultiplicar * 7;
ocho = tablaMultiplicar * 8;
nueve = tablaMultiplicar * 9;
diez = tablaMultiplicar * 10


print(f"La Tabla de multiplicar del 1 al 10 de {tablaMultiplicar} es igual a {uno}, {dos}, {tres}, {cuatro}, {cinco}, {seis}, {siete}, {ocho}, {nueve}, {diez}");


#actividad 7

num1 = int(input('Ingrese el primer número distinto de cero'));
num2 = int(input('Ingrese el segundo número distinto de cero'));

suma = num1 + num2;
print(f"La suma entre {num1} y {num2} es igual a {suma} ");

resta = num1 - num2;
print(f"La resta entre {num1} y {num2} es igual a {resta}");

multip = num1 * num2;
print (f"La multiplicació entre {num1} y {num2} es igual a {multip}");

division = num1 / num2;
print(f"La división entre {num1} y {num2} es igual a {division}");

#actividad 8

peso = float(input('Ingrese su peso en kilogramos'));
altura = float(input ('Ingrese su altura en metros'));

IMC = (peso)/(altura**2)

print(f"Su IMC (indice de masa corporal) es igual a {IMC})");

#actividad 9

celsius = float(input('Ingrese una temperatura en grados Celsius para pasarla a grados Farenheit'));

farenheit = ((9/5)*celsius) + 32;

print (f"La temperatura {celsius}°C es equivalente a {farenheit}°F");

#actividad 10

primerNumero = float(input('Ingrese el primer número'));
segundoNumero = float(input('Ingrese el segundo número'));
tercerNumero = float(input('Ingrese el tercer número'));

promedio = (primerNumero + segundoNumero + tercerNumero)/3;

print(f"El promedio entre los tres número ingresados es {promedio}"); 