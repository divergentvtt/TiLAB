#include "TinyWireM.h"
#include "TinyOzOLED.h"
#include "util/delay.h"

float Oversample12bit(uint8_t x) {
  float avg = 0;
  long sum = 0;
  for (uint8_t i = 0; i < 16; i++) {
    for (uint8_t j = 0; j < 16; j++) {
      sum += analogRead(x);
      _delay_ms(2);
    }
  }
  avg = ((sum + 2) >> 2) / 16;

  float vout = (avg * (0.000625));
  if (vout < 2) {
    return (vout) + 0.0037988;
  }
  return vout;
}


float Oversample16bit(uint8_t x) {
  byte NSO = 2;
  long readingSum = 0;
  for (uint8_t i = 0; i < NSO; i++) {
    long inner = 0;
    for (uint16_t j = 0; j < 4096 ; j++) {
      inner += analogRead(x);
      delayMicroseconds(150);
    }
    long reading = ((inner + 32) >> 6);
    readingSum += reading;
  }
  float avg = readingSum / NSO;

  float vout = (avg * (0.0000379371111));

  if ((vout + 0.014130) > 0.1) {
    if ((vout + 0.014130) > 2.4) {
      return vout + 0.01350;
    }
    return vout + 0.012130;
  }
  return (vout > 0.001) ? vout + 0.014130 : 0;

}





void setup() {
  // put your setup code here, to run once:
  analogReference(INTERNAL2V6);
  pinMode(PB1, OUTPUT);
  OzOled.init();
}

void loop() {
  digitalWrite(PB1, HIGH);
  {
    //CH 2
    OzOled.setCursorXY(1, 2);
    OzOled.printString("CH 2:");
    OzOled.setCursorXY(7, 2);
    OzOled.printNumber((float)Oversample16bit(3), 3);
    delayMicroseconds(1500);
    OzOled.printString("              ");

    //CH 1
    OzOled.setCursorXY(1, 5);
    OzOled.printString("CH 1:");
    OzOled.setCursorXY(1, 5);
    OzOled.printNumber((float)Oversample16bit(2), 4);
    delayMicroseconds(150);
    OzOled.printString("                   ");

    digitalWrite(PB1, LOW);
    delay(100);

  }
}
