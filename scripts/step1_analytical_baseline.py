import json
import math
from pathlib import Path


def compute_baseline() -> dict:
    # Geometry (SI: meters)
    l_duct = 0.400
    h_duct = 0.100
    w_duct = 0.100

    t = 0.0008
    b = 0.0200
    l_blade = 0.0650
    x_blade = 0.1200
    z_center = 0.0500

    area = b * t
    inertia_z = b * (t ** 3) / 12.0
    section_mod_z = inertia_z / (0.5 * t)

    # Fluid: Air at 20 C
    rho_f = 1.204
    nu_f = 1.516e-5
    u_in = 25.0
    q_inf = 0.5 * rho_f * (u_in ** 2)
    re_t = u_in * t / nu_f
    re_l = u_in * l_blade / nu_f

    # Solid: Polymer baseline
    e_mod = 2.40e9
    nu_s = 0.37
    g_mod = e_mod / (2.0 * (1.0 + nu_s))
    rho_s = 1200.0
    density_ratio = rho_f / rho_s

    # Analytical estimates
    c_d = 1.30
    w_load = q_inf * c_d * b
    f_drag = w_load * l_blade
    delta_tip_uniform = w_load * (l_blade ** 4) / (8.0 * e_mod * inertia_z)
    delta_tip_point = f_drag * (l_blade ** 3) / (3.0 * e_mod * inertia_z)
    m_root = 0.5 * w_load * (l_blade ** 2)
    sigma_root = m_root / section_mod_z

    beta_1 = 1.875104068711961
    f_nat_1 = ((beta_1 ** 2) / (2.0 * math.pi * (l_blade ** 2))) * math.sqrt(
        (e_mod * inertia_z) / (rho_s * area)
    )
    strouhal = 0.15
    f_shed_t = strouhal * u_in / t

    return {
        "workspace": "/home/momo/Desktop/simo_S76_25/projects_25/portfolio_projects/two-way_coupled_Fluid-Structure_Interaction",
        "duct": {"L_m": l_duct, "H_m": h_duct, "W_m": w_duct},
        "blade": {
            "t_m": t,
            "b_m": b,
            "L_m": l_blade,
            "x_m": x_blade,
            "z_center_m": z_center,
            "area_m2": area,
            "I_z_m4": inertia_z,
            "S_z_m3": section_mod_z,
        },
        "fluid_air_20C": {
            "rho_f_kg_m3": rho_f,
            "nu_f_m2_s": nu_f,
            "U_in_m_s": u_in,
            "q_inf_Pa": q_inf,
            "Re_t": re_t,
            "Re_L": re_l,
        },
        "solid_polymer": {
            "E_Pa": e_mod,
            "nu_s": nu_s,
            "G_Pa": g_mod,
            "rho_s_kg_m3": rho_s,
            "rho_f_over_rho_s": density_ratio,
        },
        "analytical_baseline": {
            "C_D": c_d,
            "w_N_m": w_load,
            "F_drag_N": f_drag,
            "delta_tip_uniform_m": delta_tip_uniform,
            "delta_tip_uniform_mm": delta_tip_uniform * 1e3,
            "delta_tip_point_mm": delta_tip_point * 1e3,
            "M_root_Nm": m_root,
            "sigma_root_Pa": sigma_root,
            "sigma_root_MPa": sigma_root * 1e-6,
            "f_nat_1_Hz": f_nat_1,
            "St": strouhal,
            "f_shed_thickness_Hz": f_shed_t,
        },
    }


if __name__ == "__main__":
    data = compute_baseline()
    out_dir = Path("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "baseline_params.json"
    out_path.write_text(json.dumps(data, indent=2) + "\n")
    print(f"Wrote {out_path}")
    print(f"w = {data['analytical_baseline']['w_N_m']:.4f} N/m")
    print(f"delta_tip (uniform) = {data['analytical_baseline']['delta_tip_uniform_mm']:.3f} mm")
    print(f"sigma_root = {data['analytical_baseline']['sigma_root_MPa']:.3f} MPa")
    print(f"f_nat_1 = {data['analytical_baseline']['f_nat_1_Hz']:.2f} Hz")