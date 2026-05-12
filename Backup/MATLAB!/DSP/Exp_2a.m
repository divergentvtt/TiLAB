clc;
x=[1,1,1,1];
N=4;
p=0;
x1=[x,zeros(1,N-1)];
for k=0:1:N-1 
    for n=0:1:N-1
        p=exp(-1j*2*pi*n*k/N);
       
        W(k+1,n+1)=p;
    end
     
end

X=W;


subplot(2,1,1);
stem(k,mag);
title('mag');

subplot(2,1,2);
stem(k,ang);
title('phase');
