`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 12.07.2024 21:47:21
// Design Name: 
// Module Name: Mod_6_tb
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


module Mod_6_tb(

    );
    reg clk;
    reg reset;
    wire [2:0] q;
    
    mod6 dut(.clk(clk),.reset(reset),.q(q));
    initial begin
    clk=0;
    forever #5 clk = ~clk;
    end
    initial begin
    reset = 1;
    #15;
    reset = 0;
    #100;
    reset = 1;
    #10;
    reset = 0;
    #50;
    $stop;
    end
endmodule
