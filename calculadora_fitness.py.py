#=========================================
#CALCULADORA DE FITNESS Y SALUD PERSONAL
#=========================================

def calcular_imc(peso_kg, altura_cm):
    """
    calcula el indice de masa corporal (IMC)

    formula: IMC = peso/ (altura^2)

    parametros: 
    peso_kg (float): pesos en kilogramos
    altura_m (float): Altura

    retorna:
    float: el IMC calculado
    """
    imc = peso_kg / (altura_cm ** 2)
    return imc

def peso_saludable(imc):
    """  
    determina si el Imc esta en rango saludable (18.5 - 24.9)
    
    parametros:
    imc(float): indice de masa corporal
    
    retorna:
    bool: True si esta en rango saludable, false si no
    """
    #operadores de comparacion y logicos
    return  imc >= 18.5 and imc <= 24.9
    
def tiene_sobrepeso(imc):
    """
    Determina si una persona tiene sobrepeso segun si imc
    """
    return imc >= 25

def tiene_bajo_peso(imc):
    """
    Determina si una persona tiene bajo de peso imc
    """
    return imc < 18.5

def calcular_calorias_diarias(peso_kg, altura_cm, edad, es_hombre):
    """  
    calcular calorias diarias recomendadas usando la formula harris-benedict
    
    parametros:
    peso_kg
    altura_cm
    edad
    es_hombre
    """
    # Operadores aritméticos y booleanos
    # Fórmula para hombres: 88.362 + (13.397 × peso) + (4.799 × altura) - (5.677 × edad)
    # Fórmula para mujeres: 447.593 + (9.247 × peso) + (3.098 × altura) - (4.330 × edad)
    hombre = 88.362 + (13.397 * peso_kg) + (4.799 * altura_cm) - (5.677 * edad)
    mujer = 447.593 + (9.247 * peso_kg) + (3.098 * altura_cm) - (4.330 * edad)

    return hombre if es_hombre else mujer

def calcular_agua_diaria(peso_kg):
    """
    Retorna los litros de agua tomada al dia
    
    parametros:
    peso_kg(float): peso corporal en kilogramos mayor a 0

    retorna:
    float: litros de agua recomendada al dia
    """
    if peso_kg <= 0:
        raise ValueError("El peso debe ser mayor a 0")

    ml_agua = peso_kg * 35
    litros_agua = ml_agua / 1000
    return litros_agua

def calcular_ritmo_cardiaco_maximo(edad):
    """
    calcula el ritmo cardiaco maximo recomendado durante ejercicio
    
    parametros:
    edad(int): edad en años
    
    retorna:
    int: pulsaciones por minuto maximas recomendadas
    """
    if edad <= 0:
        raise ValueError("La edad debe ser mayor a 0")
    
    ritmo_cardiaco = 220 - edad
    return ritmo_cardiaco

# =====================================
# APLICACION PRINCIPAL
# =====================================

cabecera = """
╔════════════════════════════════════════════════════════════╗
║     💪 CALCULADORA DE FITNESS Y SALUD PERSONAL 💪          ║
║                                                            ║
║        ¡Descubre tus métricas de salud óptimas!            ║
╚════════════════════════════════════════════════════════════╝
"""
print(cabecera)

peso_kg = float(input("¿Cuál es tu peso en kg?: "))
altura_cm = float(input("¿Cuál es tu altura en cm?: "))
edad = int(input("¿Cuál es tu edad?: "))
es_hombre = input("¿Eres hombre? (s/n): ").strip().lower() == "s"

imc = calcular_imc(peso_kg, altura_cm)

print(f"\nTu IMC es: {imc:.2f}")
print(f"¿Peso saludable (18.5-24.9)?: {peso_saludable(imc)}")
print(f"¿Sobrepeso (>=25)?: {tiene_sobrepeso(imc)}")
print(f"¿Bajo peso (<18.5)?: {tiene_bajo_peso(imc)}")

bmr = calcular_calorias_diarias(peso_kg, altura_cm, edad, es_hombre)
print(f"\nTu BMR estimado es: {bmr:.0f} kcal/día")

agua = calcular_agua_diaria(peso_kg)
print(f"Agua recomendada: {agua:.2f} L/día")

rcm = calcular_ritmo_cardiaco_maximo(edad)
print(f"Ritmo cardiaco máximo estimado: {rcm} bpm\n")