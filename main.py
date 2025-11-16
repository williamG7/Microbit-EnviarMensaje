numeroRecibido = 0
miNumero = 0

def on_received_number(receivedNumber):
    global numeroRecibido
    numeroRecibido = receivedNumber
    if numeroRecibido < miNumero:
        basic.show_icon(IconNames.SAD)
    elif numeroRecibido > miNumero:
        basic.show_icon(IconNames.HAPPY)
    else:
        basic.show_icon(IconNames.ANGRY)
radio.on_received_number(on_received_number)

def on_button_pressed_a():
    global miNumero
    miNumero = randint(1, 6)
    basic.show_number(miNumero)
    radio.send_number(miNumero)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_received_string(receivedString):
    basic.show_string(receivedString)
radio.on_received_string(on_received_string)
