module lfsr (
    input wire clk,
    input wire reset,
    output reg [3:0] lfsr_out
);
    reg [3:0] lfsr_reg;
    wire lfsr_feedback;

    assign lfsr_feedback = lfsr_reg[3] ^ lfsr_reg[2];

    always @(posedge clk or posedge reset) begin
        if (reset) begin
            lfsr_reg <= 4'b0001;
        end else begin
            lfsr_reg <= {lfsr_reg[2:0], lfsr_feedback};
        end
    end

    always @(posedge clk or posedge reset) begin
        if (reset) begin
            lfsr_out <= 4'b0001;
        end else begin
            lfsr_out <= lfsr_reg;
        end
    end
endmodule
