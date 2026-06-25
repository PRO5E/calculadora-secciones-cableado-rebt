# -*- coding: utf-8 -*-
"""
Calculadora de Sección de Cables por Caída de Tensión (Monofásica)
Normativa: REBT (España) - pro5.es
"""

def calcular_seccion_monofasica(potencia_w, longitud_m, tension_v=230, conductividad=56, caida_max_porcentaje=3.0):
    """
    Calcula la sección teórica del cable (Cu) para instalaciones monofásicas.
    Conductividad del Cobre (Cu) estándar: 56 m/(Ohm*mm²) a 20°C.
    """
    intensidad = potencia_w / tension_v
    e_max = (caida_max_porcentaje / 100) * tension_v
    seccion_teorica = (2 * longitud_m * potencia_w) / (conductividad * e_max * tension_v)
    
    secciones_comerciales = [1.5, 2.5, 4, 6, 10, 16, 25, 35, 50, 70, 95]
    seccion_elegida = secciones_comerciales[-1]
    for s in secciones_comerciales:
        if s >= seccion_teorica:
            seccion_elegida = s
            break
            
    return {
        "intensidad_a": round(intensidad, 2),
        "seccion_teorica_mm2": round(seccion_teorica, 2),
        "seccion_comercial_mm2": seccion_elegida
    }

# Ejemplo de uso práctico para una línea común:
resultado = calcular_seccion_monofasica(potencia_w=3500, longitud_m=30)
print(f"Intensidad: {resultado['intensidad_a']} A")
print(f"Sección teórica necesaria: {resultado['seccion_teorica_mm2']} mm²")
print(f"Sección comercial recomendada REBT: {resultado['seccion_comercial_mm2']} mm²")
