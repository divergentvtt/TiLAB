
#include <Wire.h>

#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

#define SCREEN_WIDTH 128 // OLED display width, in pixels
#define SCREEN_HEIGHT 32 // OLED display height, in pixels

Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, -1);


#define NOS 2

const int buttonPin = 2;  
volatile bool buttonState = LOW;  
volatile bool lastButtonState = LOW; 
volatile unsigned long lastDebounceTime = 0;  
const unsigned long debounceDelay = 5;

int cnt = 0;
bool flag = true;
float x1;
float a = 440.12228838689504, b = 0.0022761981308968937, c = -440.12421524369694; //calibration values

float Oversampling16bit() {
  long readingSum = 0;
  for (uint8_t i = 0; i < NOS; i++) {
    long innerSum = 0;
    for (uint16_t j = 0; j  < 4096; j++) {
      innerSum += analogRead(A6);
      delayMicroseconds(10);
    }
    long Reading = ((innerSum) >> 6);
    readingSum += Reading;
  }
  float average = ((readingSum * (1.00)) / NOS);
  float v = average * (0.000016632080078125);

  v = (log((v - c) * (1.00) / a)) / b;
  v = v - 0.00005;
  float x = roundFloat(v, 5);
  if (isWithin(x, 0.545)) {
    digitalWrite(12, HIGH);
    delay(20);
  }
  else{
    digitalWrite(12,LOW);
  }
}

void setup() {
  Serial.begin(9600);
  if (!display.begin(SSD1306_SWITCHCAPVCC, 0x3C)) {
    Serial.println(F("SSD1306 allocation failed"));

  }
  display.clearDisplay();
  display.setTextSize(1);
  display.setTextColor(WHITE);
  analogReference(INTERNAL);//1.092
  pinMode(12, OUTPUT);
  pinMode(A6, INPUT);
  pinMode(2, INPUT_PULLUP);
  pinMode(3, INPUT_PULLUP);
  attachInterrupt(digitalPinToInterrupt(3), Result , CHANGE);
  attachInterrupt(digitalPinToInterrupt(2), Count , CHANGE);




  display.setCursor(35, 6);
  display.println("Resistor");
  display.setCursor(45, 20);
  display.print("Sorter");
  display.display();
  delay(1000);
  display.clearDisplay();
}

float roundFloat(float value, int digits) {
  float roundedValue = roundf(value * pow(10, digits)) / pow(10, digits);
  return roundedValue;
}


void loop() {


  if (flag==false) {
    Oversampling16bit();
   

  }
  else {
    digitalWrite(12, LOW);
    
  }
  //  if(digitalRead(2)==LOW){
  //    cnt++;
  //    flag=false;
  //    delay(150);
  //  }


  if ( cnt == 1 ) {
    display.clearDisplay();
    display . setCursor (34 , 5) ;
    display . print (" Mode 1(1%) :") ;
    display . display () ;
    x1 = 1.0;
   

  }
  else if ( cnt == 2 ) {
    display.clearDisplay();
    display . setCursor (30 , 5) ;
    display . print (" Mode 2(0.5%) :") ;
    display . display () ;
    x1 = 0.5;
 

  }
  else if ( cnt == 3 ) {
    display.clearDisplay();
    display . setCursor (30 , 5) ;
    display . print (" Mode 3(0.1%) :") ;
    display . display () ;
    x1 = 0.1;
  }
  else {
    cnt = 1;

  }

}

bool isWithin(float inputNumber, float targetNumber) { // Range Justifying Function
  float percentageDifference = abs((inputNumber - targetNumber) / targetNumber) * 100.0;
  return (percentageDifference <= x1);
}
void Result() {
  flag = false;
}
void Count() {
  {
  
  bool reading = digitalRead(buttonPin);

  
  if (millis() - lastDebounceTime > debounceDelay) {
    if (reading != buttonState) {
      buttonState = reading;

      
      if (buttonState == HIGH) {
        flag=true;
        cnt++;
       
      }
    }
  }
  lastDebounceTime = millis();
}
}
