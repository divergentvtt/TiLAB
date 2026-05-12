`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 12.07.2024 21:39:22
// Design Name: 
// Module Name: mod6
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


module mod6(
input clk,
input reset,
output reg [2:0] q
    );
    always@(posedge clk or posedge reset)
    begin
    if(reset)begin
    q<=3'b000;
    end
    else if(q==3'b101) begin
    q <= 3'b000;
    end
    else begin
    q<= q + 3'b001;
    end
    end
    
endmodule
