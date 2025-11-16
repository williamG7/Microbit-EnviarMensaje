# Proyecto Micro:bit — Enviar mensajes y juego de dados colaborativo

## Descripción

Este proyecto permite **comunicar dos Micro:bit** mediante el módulo de radio integrado y además incluye un juego colaborativo de dados.

### Funcionalidades

1. **Enviar y recibir mensajes de texto**  
   - Al pulsar **Botón A**, la Micro:bit envía un mensaje de texto (string) a otra Micro:bit.  
   - Al recibir un mensaje, la Micro:bit muestra el texto en la pantalla de LEDs.  
   - Esto permite que dos Micro:bit se comuniquen entre sí fácilmente.

2. **Juego colaborativo de dados**  
   - Cada Micro:bit envía un número aleatorio entre 1 y 6 usando radio.  
   - Al recibir el número del otro Micro:bit, se compara con el tuyo:  
     - Si el número recibido es **mayor**, se muestra una **cara triste**.  
     - Si el número recibido es **menor**, se muestra una **cara contenta**.  
   - Esto permite jugar colaborativamente y ver el resultado en la pantalla de LEDs.

---

## **Captura**

![Bloques Micro:bit](microBit-colaborativo.png)
