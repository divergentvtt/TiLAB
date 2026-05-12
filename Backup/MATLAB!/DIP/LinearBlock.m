clc;
clear all;
close all;
G = [1 1 0 1 0 0 0; 0 1 1 0 1 0 0; 1 1 1 0 0 1 0 ; 1 0 1 0 0 0 1];
[K, N] = size(G);

m = dec2bin(0:2^K-1)-'0';
disp('Messages: ');

disp(m);
x = mod((m*G), 2);
disp('Codewords: ');

disp(x);

ham_wgt = zeros(1, N); 
for i=1:N
    s = sum(x(i,:)); 
    if (s > 0)
        ham_wgt (i) = s;
    else
        ham_wgt (i) = 8;
    end
end

dmin =  min(ham_wgt);

error_detection_capability = dmin - 1;

error_correction_capability  = floor((dmin-1)/2);
fprintf('\nDmin %f',dmin);
fprintf('error detection capability %f' ,error_detection_capability);
fprintf('error correction capability %f' ,error_correction_capability);
P = G(:, 1:N -K);

H = [eye(N - K), P'];

Y = [1 0 0 1 0 0 1];

S = mod(Y * H', 2);