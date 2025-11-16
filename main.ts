let numeroRecibido = 0
let miNumero = 0
radio.onReceivedNumber(function on_received_number(receivedNumber: number) {
    
    numeroRecibido = receivedNumber
    if (numeroRecibido < miNumero) {
        basic.showIcon(IconNames.Sad)
    } else if (numeroRecibido > miNumero) {
        basic.showIcon(IconNames.Happy)
    } else {
        basic.showIcon(IconNames.Angry)
    }
    
})
input.onButtonPressed(Button.A, function on_button_pressed_a() {
    
    miNumero = randint(1, 6)
    basic.showNumber(miNumero)
    radio.sendNumber(miNumero)
})
radio.onReceivedString(function on_received_string(receivedString: string) {
    basic.showString(receivedString)
})
