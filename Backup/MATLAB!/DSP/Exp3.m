clc;
clear;
close all;
x=linspace(-5,5);
y=(1/sqrt(2*pi)) * exp(-(x.^2)/2);
prompt = 'Enter sampling frequency: ';
fs=input(prompt);
prompt2 = 'Enter number of quantization levels: ';
q=input(prompt2);
int =1/fs;
xalt= -5:int:5;
ysampled = (1/sqrt(2*pi)) * exp(-(xalt.^2)/2);
[m,n] =size(ysampled);

ss=(max(y)-min(y))/q;
ydig=[];

for d = 1:n
    for e = (min(y)+ss):ss:max(y)
        if(ysampled(d) >= e-ss)
            ydig(d)=e;
        else
            ydig(d)= e-ss;
            break;
        end
    end
end
t=max(y)/ss;
a=0:q;
s1= linspace(0,floor(t));
s2= floor(s1) + 1/2;
subplot(2,2,1);
plot(x,y);
hold on;
stem(xalt,ysampled);
hold off;
subplot(1,2,2);
stem(xalt,ydig);
yticks(min(y):ss:max(y));
yticklabels(0:q);
subplot(2,2,3);
plot(s2,s1);
yticks(0:1:q);
xticks(0:1:q);
