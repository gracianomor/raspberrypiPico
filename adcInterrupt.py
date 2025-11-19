###no se usa interrupción directamente en micropython directamente, ahora es de poleo pero se puede en c/c++

from machine import ADC, Pin
import time

# Configuración del ADC en el pin 26
adc = ADC(Pin(26))  # Configuramos el pin 26 como entrada analógica

# Variable global para almacenar el valor anterior del ADC
valorAdcAnterior = 0

# Umbral para detectar un cambio significativo en el valor del ADC
umbral_cambio = 1000  # Puedes ajustar este valor

# Bucle principal
while True:
    # Leer el valor del ADC (de 0 a 65535)
    valorAdc = adc.read_u16()
    
    # Convertir el valor a 12 bits (desplazar 4 bits a la derecha)
    valor_12bit = valorAdc >> 4
    
    # Convertir el valor a voltaje (3.3V / 4095 es la escala de 12 bits)
    voltaje = (valor_12bit * 3.3) / 4095
    
    # Verificar si el valor ha cambiado significativamente
    if abs(valorAdc - valorAdcAnterior) > umbral_cambio:
        print("Cambio detectado!")
        print("Valor ADC (12 bits):", valor_12bit)
        print("Voltaje: ", voltaje, "[V]\n")
        
        # Actualizar el valor anterior del ADC
        valorAdcAnterior = valorAdc
    
    # Esperar un momento antes de hacer la siguiente lectura
    time.sleep(0.1)  # Espera 100 ms entre lecturas
 
 