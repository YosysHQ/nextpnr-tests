(* blackbox *)
module TRELLIS_COMB #(parameter MODE = "LOGIC", parameter INITVAL = 16'h6996)
    (input A, B, C, D, output F);
endmodule

module top;
    wire link, unused_restricted, unused_anchor;
    (* keep *) TRELLIS_COMB restricted (.F(unused_restricted));
    (* keep *) TRELLIS_COMB unrestricted (.F(link));
    (* keep *) TRELLIS_COMB anchor (.A(link), .F(unused_anchor));
endmodule
