clc;
m =input ('Enter the number of message symbols: ');
z=[];
h=0;
l=0;
for i=1:m
    fprintf('Ensemble %d\n',i);
    p(i)=input('');
end
p=sort(p,'descend');
a(1)=0;
for j=2:m
    a(j)=a(j-1)+p(j-1);
end
fprintf('\n Alpha matrix');
display(a);
for i=1:m
    n(i)=ceil(-1*(log2(p(i))));
end
fprintf('\n code length matrix');
display(n);
for i = 1:m
    int = a(i)
    for j=1:n(i)
        frac=int*2;
        c=floor(frac);
        frac=frac-c;
        z=[z,c];
        int=frac;
    end
    fprintf('codeword %d',i);
    display(z);
    z=[];
end
fprintf('Avg. Code length');
for i=1:m
    x=p(i)*n(i);
    l=l+x;
    x=p(i)*log2(1/p(i));
    h=h+x;
end
display(l);
fprintf('entropy');
display(h);
fprintf('efficiency');
display(100*h/l);
fprintf('redundancy');
display(100-(100*h/l));
fprintf('compression ratio');
display(h/l);

