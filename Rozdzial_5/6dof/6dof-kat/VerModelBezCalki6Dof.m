function [Theta_1,e_1,u_1,k1_1,k2_1,k3_1,Theta_2,e_2,u_2,k1_2,k2_2,k3_2,t] = VerModelBezCalki6Dof()
    sim_out = sim("model-6-dof\6dof-kat\model_weryfikacyjny_6_dof.slx");

    Theta_1 = sim_out.THETA_1.signals.values;
    e_1 = sim_out.e_1.signals.values;
    u_1 = sim_out.u_1.signals.values;
    k1_1 = sim_out.k1_1.signals.values;
    k2_1 = sim_out.k2_1.signals.values;
    k3_1 = sim_out.k3_1.signals.values;

    Theta_2 = sim_out.THETA_2.signals.values;
    e_2 = sim_out.e_2.signals.values;
    u_2 = sim_out.u_2.signals.values;
    k1_2 = sim_out.k1_2.signals.values;
    k2_2 = sim_out.k2_2.signals.values;
    k3_2 = sim_out.k3_2.signals.values;

    t = sim_out.THETA_1.time;
end

