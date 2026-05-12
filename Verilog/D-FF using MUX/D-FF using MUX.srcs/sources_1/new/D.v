module dff_using_single_mux (
    input wire D,       // Data input
    input wire clk,     // Clock input
    input wire reset,   // Asynchronous reset
    output reg Q        // Output
);
    wire mux_out;

    
    assign mux_out = clk ? D : Q;

    
    always @(posedge clk or posedge reset) begin
        if (reset)
            Q <= 1'b0;  
        else
            Q <= mux_out; 
    end

endmodule
