from machine import ADC, Pin
import time

##Se crea un objeto ADC para el pin 21 canal cero del ADC
adc = ADC(26)

##definimos la resolución del ADC (12 bits, de 0  a 4096)
#adc.with(ADC.WIDTH_12BIT)

while True:
    #lectura analogica convertida en digital del ADC
    valorAdc = adc.read_u16()# si se usa este valor que extiende a 16 bit, entonces hay que dividir entre 65535
    print("Valor leido es: ", valorAdc, "\n")
    print("Valor real del ADC es: ", ((valorAdc* 3.3) /4095), "\n")
    print("Otro valor : ", ((valorAdc*3.3)/65535), "\n\n")
    time.sleep(0.5)