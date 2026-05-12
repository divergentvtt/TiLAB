`timescale 1ns / 1ns
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 12.07.2024 16:23:01
// Design Name: 
// Module Name: Half_Adder_tb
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


module Half_Adder_tb();
    reg t_a,t_b;
    wire SUM,Carry;
    
   Half_Adder dut(.a(t_a),.b(t_b),.sum(SUM),.carry(Carry));
     initial begin
     t_a=0 ; t_b =0;
     #10
     t_a=0;t_b=1;
     #10
     t_a=1;t_b=0;
     #10
     t_a=1;t_b=1;
     #10
     $stop;
     end
     
     
endmodule
