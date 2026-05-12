clc;
A = [1, 2, 3, 4, 5;
     6, 7, 8, 9, 10;
     11, 12, 13, 14, 15;
     16, 17, 18, 19, 20;
     21, 22, 23, 24, 25];

B = [0, 1, 0;
     1, -4, 1;
     0, 1, 0];


[mA, nA] = size(A);
[mB, nB] = size(B);


result = zeros(mA, nA);


for i = 1:mA
   
    for j = 1:nA
        sum = 0;
       
        for m = 1:mB
            for n = 1:nB
                ri = i - m + ceil(mB / 2);
                ci = j - n + ceil(nB / 2);
               
                if ri >= 1 && ri <= mA && ci >= 1 && ci <= nA
                  
                    sum = sum + A(ri, ci) * B(m, n);
                end
            end
        end
        result(i, j) = sum;
    end
end


disp('A:');
disp(A);

disp(' B:');
disp(B);

disp('Convolution:');
disp(result);
