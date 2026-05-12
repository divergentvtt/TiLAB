#include "sounds.h"
#define SR 4000
#define TM PA8
HardwareTimer timer(1);

void setup() {

  Serial.begin(9600);
  pinMode(TM,PWM);
  pinMode(LED_BUILTIN,OUTPUT);
  
  timer.setPrescaleFactor(1);
  timer.setOverflow(480);
  

}

void loop() {

  digitalWrite(LED_BUILTIN,HIGH);
  digitalWrite(LED_BUILTIN,LOW);
  
   {
    delay(1500);
    outputSoundData(Embedded,10446);
   

  }

}

void outputSoundData(unsigned char * arr , int n) {
  for (int i = 0; i < n ; i++) {
    pwmWrite(TM, arr[i]);  
    delayMicroseconds(1000000/SR); // Wait for the next sample
  }
}
