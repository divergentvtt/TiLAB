clc;

x=1;
y=[1,-0.9];
n=0:150;
z=cos(0.05*pi*n);
a=filter(x,y,z);

subplot(3,1,1);
zplane(x,y);

w=0:0.01:pi;

h=freqz(x,y,w);
magH=abs(h);
angH=angle(h);

subplot(3,1,2);
plot(w,magH);
xlabel('freq');
ylabel('|H(e^jw)|');

subplot(3,1,3);
plot(w,angH);
xlabel('freq');
ylabel('∠H(e^jw)');




