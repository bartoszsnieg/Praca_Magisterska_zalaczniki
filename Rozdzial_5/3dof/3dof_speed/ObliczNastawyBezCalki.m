function [G,K] = ObliczNastawyBezCalki(A,B,C,D,Q,R)
sys = ss(A,B,C,D);
K = lqr(A,B,Q,R);
sys2 = ss(A-B*K,B,C,D);
G = (1/dcgain(sys2));
end

