function [v,e,u,k1,k2,t] = VerModelBezCalki()
    sim_out = sim("model-3-dof\3dof_speed\model_3dof_bez_calki.slx");
    v = sim_out.v.signals.values;
    e = sim_out.e.signals.values;
    u = sim_out.u.signals.values;
    k1 = sim_out.k1.signals.values;
    k2 = sim_out.k2.signals.values;
    t = sim_out.v.time;
end

