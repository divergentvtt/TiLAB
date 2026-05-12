k=0:1:3;
N=4;
x=ones(1,4);
w=2*pi*k/N;

X=fft(x);

stem(w,abs(X),'m');
hold off;

xlabel('w/pi')

ylabel('|X(e^jw)|')

title('Magnitude')

legend('DTFT','4 point DFT')

subplot(2,1,2);

w=linspace(0,2*pi,250);

stem(w,angle(Xjw));
grid;
hold on;

w=2*pi*k/N;

stem(w,angle(X),'m');
hold off;