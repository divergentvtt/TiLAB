clc;
close all;

M=21; %Hamming Window Length=21
tau=(M-1)/2;
n=0:M-1;
hd=((cos(pi*(n-tau)))./(n-tau))-((sin(pi*(n-tau)))./(pi*(n-tau).^2));
hd(tau+1)=0;
whamm=hamming(M)';
h=hd.*whamm;
w=0:0.01:pi;
Hw=freqz(h,1,w);
Hrw=exp(-j*(pi/2-10*w)).*Hw;
subplot(3,3,1);
stem(n,hd,'filled');
axis([-1 M -1.2 1.2]);
xlabel('n');
ylabel('hd(n)');
title('Ideal Impulse Response');
subplot(3,3,2);
stem(n,whamm,'filled');
axis([-1 M -0.2 1.2]);
xlabel('n');
ylabel('w(n)');
title('Hamming Window');
subplot(3,3,3);
stem(n,h,'filled');
axis([-1 M -1.2 1.2]);
xlabel('n');
ylabel('h(n)');
title('Practical Impulse Response');
subplot(3,3,4);
plot(w,Hrw);
axis([0 pi 0 pi]);
xlabel('Frequency');
ylabel('Amplitude');
title('Amplitude Response');

%figure(1);
hold on;
subplot(3,3,5);
plot(0:3); %45 degree line.
legend('X-Y Line','45 degree Line','Trend Line');
title('Practical Amplitude Response');