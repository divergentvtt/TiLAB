#include "avr/io.h"
#include "util/delay.h"
#define NOS 2
float Oversampling(uint8_t x){
  long readingSum=0;
  for(uint8_t i=0;i<NOS;i++){
    long innerSum=0;
    for(uint16_t j =0;i<4096;j++){
      innerSum+=analogRead(x);
      delayMicroseconds(1000);
    }
    long Reading=((innerSum+32)>>6);
    readingSum += Reading;
  }
  float average = ((readingSum*(1.00))/NOS);
  float v = average*(0.00001678466796);
  return v;
}

int main(void){
ADMUX |=(1<<REFS1)|(0<<REFS0);// Internal 1.1V Reference
  DDRB |= (1<<PB2);
  while(1){
    float v2 = Oversampling(3);
    if(v2=0.55){
    PORTB |= (1<<PB2);
    _delay_ms(10);
    }
    else{
      PORTB &= ~(1<<PB2);
      _delay_ms(10);
    }
  }
  return 0;
}
