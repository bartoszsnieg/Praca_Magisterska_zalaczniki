function [A,B,C,D] = LinearyzujModel(Fg,x0,theta_c,m)
syms ddX dX X ddZ dZ Z ddTheta dTheta Theta Gamma Fts
syms U
ddz(ddZ,dZ,Fts) = (-Fg*cos(theta_c)-Fts)/m;
dz(ddZ,dZ,Fts) = (ddZ);
X_P(ddZ,dZ,Fts) = [ddz
                   dz];

A = [diff(X_P,ddZ),diff(X_P,dZ)];
B = [diff(X_P,Fts)];
C = [0 1];
D=0;
A_vpa = vpa(A(x0(1),x0(2),x0(3)));
B_vpa = vpa(B(x0(1),x0(2),x0(3)));
A = zeros([2,2]);
B = zeros([2,1]);

for i = 1:2
    for j = 1:2
        A(i,j) = A_vpa(i,j);
    end
end

for i = 1:2
    for j = 1:1
        B(i,j) = B_vpa(i,j);
    end
end
end

