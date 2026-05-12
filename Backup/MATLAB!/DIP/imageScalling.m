clc;
I = imread("Lenna.png");
%disp(I);
rotate=imrotate(I,45);
translate=imtranslate(I,[20,25]);
scale=imresize(I,2);
subplot(4,1,1);
imshow(scale);
subplot(4,1,2);
imshow(rotate);
subplot(4,1,3);
imshow(translate);
subplot(4,1,4);
image=rgb2gray(I);
imhist(image);




