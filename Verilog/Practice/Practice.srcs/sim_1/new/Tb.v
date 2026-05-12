`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 29.09.2024 21:14:46
// Design Name: 
// Module Name: Tb
// Project Name: 
// Target Devices: 
// Tool Versions: 
// Description: 
// 
// Dependencies: 
// 
// Revision:
// Revision 0.01 - File Created
// Additional Comments:
// 
//////////////////////////////////////////////////////////////////////////////////

module tb();

reg[2:0] a,b;
reg cin;

wire [2:0] res;

integer i; 

adder dut (.a(a),.b(b),.cin(cin),.res(res));

initial begin 
a <= 0;
b <=0;
cin <=0;

$monitor ("a = %d  b = %d  cin = %d  res = %d",a,b,cin,res);

for(i = 0 ;i<5 ;i=i + 1) begin 
#10 a<= $random;
b<= $random;
cin <= $random;
end
end
endmodule




