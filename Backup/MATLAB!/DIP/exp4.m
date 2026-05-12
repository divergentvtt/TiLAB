clc;
I = imread('cameraman.jpg');

figure;
imshow(I);
title('Original Image');

noise_level = 0.02;
J = I;

salt_and_pepper_noise = rand(size(I));
J(salt_and_pepper_noise <= noise_level/2) = 0; 
J(salt_and_pepper_noise > 1 - noise_level/2) = 255; 

figure;
imshow(uint8(J));
title('Salt and Pepper Noise');

filter_size = 3;
kernel = ones(filter_size) / filter_size^2;
Kaverage = conv2(J, kernel, 'same');

figure;
imshow(uint8(Kaverage));
title('Averaging Filter Noise Reduction');