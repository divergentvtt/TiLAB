`timescale 1ns/1ns
`include "lfsr.v"
module tb_lfsr;
    reg clk;
    reg reset;
    wire [3:0] lfsr_out;

    lfsr uut (
        .clk(clk),
        .reset(reset),
        .lfsr_out(lfsr_out)
    );

    initial begin
        clk = 0;
        forever #5 clk = ~clk;
    end

    initial begin
        reset = 1;
        #10;
        reset = 0;
        #100;
        $stop;
    end

    initial begin
        $dumpfile("lfsr.vcd");
        $dumpvars(0, tb_lfsr);
    end
endmodule
