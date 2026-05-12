clc;
x = [1, 1, 1, 1];

omega = 0:0.01:pi; 

X = zeros(size(omega));
for k = 1:length(x)
    X = X + x(k) * exp(-1j * omega * (k - 1));
end


subplot(4,1,1);
plot(omega,imag(X));
title('DTFT(real)');
xlabel('Freq');
ylabel('R(X)');

subplot(4,1,2);

plot(omega,imag(X));
title('DTFT(imag)');
xlabel('Freq');
ylabel('I(X)');

subplot(4, 1, 3);
plot(omega, abs(X));
title('Magnitude of DTFT');
xlabel('Frequency (\omega)');
ylabel('|X(e^{j\omega})|');

subplot(4, 1, 4);
plot(omega, angle(X));
title('Phase of DTFT');
xlabel('Frequency (\omega)');
ylabel('∠X(e^{j\omega})');







