clc;
clear all;
close all;
N=2*10^5; %no. of data bits
EbN0dB=2:20; %S/N ratio in db
sy_hat=zeros(1,N);
%Signal transmission and detection
for i=1:length(EbN0dB)
 si=(2*(rand(1,N)>0.5)-1); %in phase symbol generation
 sq=(2*(rand(1,N)>0.5)-1); %quadrature symbol generation
 sy=si+1i*sq; %Adding the two symbols
 s=(1/sqrt(2))*sy; %Making variance=0.5 from unit variance due to 
randn()
 n=1/sqrt(2)*(randn(1,N)+1i*randn(1,N)); %Random noise generation
 y=10^(EbN0dB(i)/20)*s+n; %received signal
 si_=real(y);
 sq_=imag(y);
 sy_hat(si_<0&sq_<0)=-1+-1*1i;
 sy_hat(si_>=0&sq_>0)=1+1*1i;
 sy_hat(si_<0&sq_>=0)=-1+1*1i;
 sy_hat(si_>=0&sq_<0)=1-1*1i;
 %BER CALCULATION
 nerr(i)=size(find((sy-sy_hat)),2); %no. of errors
end
simu=nerr/N;
theory=erfc(sqrt(0.5*(10.^(EbN0dB/10)))); % -(1/4)(erfc(sqrt(0.5(10.^(EbN0dB/10))))).^2;
semilogy(EbN0dB,theory,'b-');
hold on
semilogy(EbN0dB,simu,'k +');
axis([2 14 10^-5 1])
grid on
legend ('theory qpsk','simulated qpsk');
xlabel('SNR(dB)');
ylabel('BER');
title('BER for QPSK modulation in AWGN');