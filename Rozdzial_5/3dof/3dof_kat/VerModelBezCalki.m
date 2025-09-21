function [Theta,e,u,k1,k2,k3,t] = VerModelBezCalki()
    sim_out = sim("model-3-dof\3dof_kat\model_3dof_bez_calki.slx");
    Theta = sim_out.THETA.signals.values;
    e = sim_out.e.signals.values;
    u = sim_out.u.signals.values;
    k1 = sim_out.k1.signals.values;
    k2 = sim_out.k2.signals.values;
    k3 = sim_out.k3.signals.values;
    t = sim_out.THETA.time;
end

