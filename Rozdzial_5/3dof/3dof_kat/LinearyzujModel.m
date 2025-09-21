function [A,B,C,D] = LinearyzujModel(Ft,R,I,x0)
syms ddX dX X ddZ dZ Z ddTheta dTheta Theta Gamma Fts
syms U
ddtheta(ddTheta, dTheta, Theta, Gamma) = (-Ft*sin(Gamma)*R)/I;
dtheta(ddTheta, dTheta, Theta, Gamma) = (ddTheta);
theta(ddTheta, dTheta, Theta, Gamma) = (dTheta);

X_P(ddTheta, dTheta, Theta, Gamma) = [ddtheta
                   dtheta
                   theta];

A = [diff(X_P,ddTheta),diff(X_P,dTheta),diff(X_P,Theta)];
B = [diff(X_P,Gamma)];
C = [0 0 1];
D=0;

% Obliczanie modelu w punkcie pracy
A_vpa = vpa(A(x0(1),x0(2),x0(3),x0(4)));
B_vpa = vpa(B(x0(1),x0(2),x0(3),x0(4)));
A = zeros([3,3]);
B = zeros([3,1]);

for i = 1:3
    for j = 1:3
        A(i,j) = A_vpa(i,j);
    end
end

for i = 1:3
    for j = 1:1
        B(i,j) = B_vpa(i,j);
    end
end
end

