from machine import Pin, ADC, PWM  # módulo que permite al hardware acceder a los pines
from time import sleep              # para hacer delays

##https://pstcdypisr.clouda.sat.gob.mx/Declaracion/PerfilDeclaracion
#########################################
## Configuración de pines ADC y PWM
led    = Pin(25, Pin.OUT)               # PIN 25 COMO SALIDA
sensor = ADC(26)                        # Pin 26 como sensor analógico ADC
boton  = Pin(14, Pin.IN, Pin.PULL_DOWN)  # PIN 14 COMO ENTRADA

#########################################

##############################################################
######## DECLARACIÓN DE FUNCIONES

################################
##### FUNCIÓN BLINK EN EL PIN 25
def blink(veces, retardo):
    for _ in range(veces):  # corregir 'for_in' a 'for _ in'
        led.toggle()         # Cambia el estado del LED (encender o apagar)
        sleep(retardo)       # Retardo entre cada cambio del LED

## Fin de la función de retardo
################################

#############################################################################
##### Inicio del while infinito
while True:  # Cambiar 'true' por 'True'
    
    if boton.value() == 1:  # Si el botón está presionado (valor 1)
        print("Se presionó el pin 14\n")
        blink(5, 1)  # Llama a la función blink 5 veces con retardo de 0.25 segundos
    else:
        led.off()  # Si el botón no está presionado, apaga el LED
        print("NO hay botón presionado\n")
    sleep(0.5)  # Retardo general para evitar lecturas continuas del botón
######## Fin del while infinito
###########################################################################