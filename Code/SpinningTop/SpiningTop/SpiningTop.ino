
#include <util/delay.h>

#define NUM_LEDS 8  // Number of LEDs in the display
#define LED_PORT PORTB
#define LED_DDR DDRB

// Define patterns for each character (8x8 font)
volatile byte font[][8] = {
  B00000001,     // T
  B00011111,
  B00000001,
  B00000000,
  B00011111,     // E
  B00010101,
  B00010101,
  B00000000,
  B00011111,     // C
  B00010001,
  B00010001,
  B00000000,
  B00011111,     // H
  B00000100,
  B00011111,
  B00000000,
  B00010111,     // y
  B00010100,
  B00011111,
  B00000000,
  B00011111,     // D
  B00010001,
  B00001110,
  B00000000,
  B00011111,     // I
  B00000000,
  B00010111,     // Y
  B00010100,
  B00011111,
};
void setup() {
    LED_DDR = 0xFF;  // Set all PORTB pins as outputs

    // Initialize other necessary configurations here
}

void displayCharacter(uint8_t characterIndex) {
    for (int col = 0; col < 8; col++) {
        LED_PORT = font[characterIndex][col];
        _delay_ms(10);  // Adjust delay to control the display speed
    }
}

void loop(){
    
        for (int i = 0; i < sizeof(font) / sizeof(font[0]); i++) {
            displayCharacter(i);
        }
    return 0;
}
