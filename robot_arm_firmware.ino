#include <Wire.h>
#include <Adafruit_PWMServoDriver.h>

Adafruit_PWMServoDriver pca = Adafruit_PWMServoDriver(0x40);

#define SERVOMIN 150
#define SERVOMAX 600

// Angoli servo quando il dito è APERTO
int aperto[5] = {
  10,   // Pollice
  10,   // Indice
  10,   // Medio
  50,   // Anulare
  0     // Mignolo
};

// Angoli servo quando il dito è CHIUSO
int chiuso[5] = {
  130,
  130,
  130,
  130,
  130
};


void setServoAngle(int ch, int angle)
{
  angle = constrain(angle, 0, 180);

  int pulse = map(
    angle,
    0,
    180,
    SERVOMIN,
    SERVOMAX
  );

  pca.setPWM(ch, 0, pulse);
}


void setup()
{
  Serial.begin(115200);

  Wire.begin(21,22);

  pca.begin();

  pca.setPWMFreq(50);

  delay(500);


  // Posizione iniziale
  for(int i=0;i<5;i++)
    setServoAngle(i, aperto[i]);

}


void loop()
{

  if(Serial.available())
  {

    String s = Serial.readStringUntil('\n');

    int f0,f1,f2,f3,f4;


    if(sscanf(
        s.c_str(),
        "%d,%d,%d,%d,%d",
        &f0,
        &f1,
        &f2,
        &f3,
        &f4
      ) == 5)
    {

      int stato[5] = {
        f0,
        f1,
        f2,
        f3,
        f4
      };


      for(int i=0;i<5;i++)
      {

        if(stato[i] == 1)
          setServoAngle(i, chiuso[i]);

        else
          setServoAngle(i, aperto[i]);

      }

    }

  }

}