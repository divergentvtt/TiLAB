`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 29.09.2024 20:23:39
// Design Name: 
// Module Name: prac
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

module adder(
input wire [2:0]a,b,
input wire cin,
output reg [2:0] res
);
always @(*) begin
res = a+b+cin ;
end


endmodule
