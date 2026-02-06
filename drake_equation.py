class DrakeEquation:
    def __init__(self, star_rate=2.0, planet_fraction=1.0):
        """
        Initialize with the astrophysical constants (the 'hard' science).
        R_star: Rate of star formation per year.
        f_p: Fraction of stars with planets.
        """
        self.R_star = star_rate
        self.f_p = planet_fraction

    def calculate_civilizations(self, n_e, f_l, f_i, f_c, L, ai_resource_risk=0.0):
        """
        Calculate N: The number of active, communicative civilizations.
        
        Parameters:
        n_e (float): Planets capable of supporting life per star.
        f_l (float): Fraction where life actually evolves.
        f_i (float): Fraction where intelligence evolves.
        f_c (float): Fraction that releases detectable signals.
        L (int): Length of time civilizations release signals (years).
        
        Custom Parameter for Emad:
        ai_resource_risk (float): 0.0 to 1.0. 
        Represents the risk of AI consuming too many resources (water/energy),
        shortening the civilization's lifespan (L).
        """
        
        # Apply the "EmmadTech Filter" (AI Resource Constraint)
        # If risk is high (e.g., 0.8), the lifespan L is drastically reduced.
        adjusted_L = L * (1.0 - ai_resource_risk)
        
        # The Equation: N = R* • fp • ne • fl • fi • fc • L
        N = self.R_star * self.f_p * n_e * f_l * f_i * f_c * adjusted_L
        
        return int(N), adjusted_L

# --- MAIN EXECUTION ---

# Instantiate the solver
universe_solver = DrakeEquation(star_rate=2.0, planet_fraction=1.0)

# 1. OPTIMISTIC SCENARIO (Star Trek Future)
# Life is common, and we manage AI well (0.1 risk)
civs_optimistic, time_opt = universe_solver.calculate_civilizations(
    n_e=0.5,    # 1 in 2 stars has a habitable planet
    f_l=0.5,    # 50% chance life starts
    f_i=0.2,    # 20% chance it gets smart
    f_c=0.2,    # 20% chance they communicate
    L=10000,    # They survive 10,000 years
    ai_resource_risk=0.1 # Low risk of AI resource collapse
)

# 2. PESSIMISTIC SCENARIO (The Great Filter)
# Life is rare, and AI energy usage collapses society (0.9 risk)
civs_pessimistic, time_pess = universe_solver.calculate_civilizations(
    n_e=0.1,    # Rare habitable planets
    f_l=0.1,    # Rare life genesis
    f_i=0.01,   # Intelligence is a fluke
    f_c=0.1,    # Few communicate
    L=5000,     # Without risk, they'd last 5000 years...
    ai_resource_risk=0.9 # ...but AI/Resource constraints crush them.
)

print(f"--- EMMADTECH DRAKE ESTIMATOR ---")
print(f"Scenario 1 (Optimistic): {civs_optimistic} active civilizations.")
print(f"   -> Effective Lifespan: {time_opt} years")
print(f"\nScenario 2 (Pessimistic): {civs_pessimistic} active civilizations.")
print(f"   -> Effective Lifespan (after Resource Crash): {time_pess} years")

if civs_pessimistic < 1:
    print("\nResult: We are likely alone (or the first).")