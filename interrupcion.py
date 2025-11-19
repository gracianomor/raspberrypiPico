import machine #libreria para usar los pines de la rasp
import time    #libreria poara uso de retardos

pinInt = machine.Pin(14, machine.Pin.IN) ##USAMOS EL PIN 14 DE ENTRADA DE INTERRUPCIÓN
ledBlink = machine.Pin(25, machine.Pin.OUT)#usamos el pin 25 del pcb para indicar cuando hay una interrupción


###Se define la función de interrupción para el pin 14
def pinInterrupcion(pinInt):
    print("Se presionón el pin 14")
    ledBlink.on()
    sleep(1)
    ledBlink.off()
    
    
#definimos la configuración de la interrupción
def pin.irq(trigger = machine.Pin.IRQ_RISING, handler = pinInterrupcion)
    

#####este es el loop infinito
while True:
    time.sleep(2)
    
    
    


    
    
    