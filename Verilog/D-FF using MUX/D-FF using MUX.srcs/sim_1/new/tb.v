module tb_dff_using_single_mux;

    reg D;
    reg clk;
    reg reset;
    wire Q;

    // Instantiate the DFF module
    dff_using_single_mux dff (
        .D(D),
        .clk(clk),
        .reset(reset),
        .Q(Q)
    );

    // Clock generation
    always #5 clk = ~clk;

    initial begin
        // Initialize signals
        clk = 0;
        reset = 0;
        D = 0;

        // Apply asynchronous reset
        reset = 1;
        #10;
        reset = 0;
        #10;

        // Test cases
        D = 1;
        #5
        D = 0;
        #5;
        D = 1;
        #5;
        D = 1;
        #5;
        D = 0;
        #5;

        // Finish simulation
        #100;
        $finish;
    end

endmodule
