function [Ki,K] = ObliczNastawyCalka(A,B,C,Q,R)
% Obliczenia dla sterowania od stanu z działaniem całkującym
n = size(A,1);
A_ext = [A, zeros(n,1); -C, 0];
B_ext = [B; 0];
K_ext = lqr(A_ext, B_ext, Q, R);
K = K_ext(1:n);
Ki = K_ext(n+1);
end

