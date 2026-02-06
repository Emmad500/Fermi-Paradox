import random

class DrakeEquation:
    def __init__(self, star_rate=2.0, planet_fraction=1.0):
        self.R_star = star_rate
        self.f_p = planet_fraction

    def calculate_civilizations(self, n_e, f_l, f_i, f_c, L, ai_resource_risk=0.0):
        # 1. Calculate Lifespan based on your "AI Risk" variable
        adjusted_L = L * (1.0 - ai_resource_risk)
        
        # 2. Calculate Number of Civs (N)
        N = self.R_star * self.f_p * n_e * f_l * f_i * f_c * adjusted_L
        return int(N), adjusted_L

    def audit_civilizations(self, number_of_civs, avg_lifespan):
        """
        Takes the number of surviving civilizations and classifies them 
        based on the Kardashev Scale using probability.
        """
        if number_of_civs == 0:
            return "The galaxy is empty."

        stats = {
            "Type 0 (Pre-planetary, like Earth)": 0,
            "Type I (Planetary Masters)": 0,
            "Type II (Stellar Engineers)": 0,
            "Type III (Galactic Rulers)": 0
        }

        print(f"\n--- AUDITING {number_of_civs} CIVILIZATIONS ---")
        
        for i in range(number_of_civs):
            # We simulate the advancement of each civilization.
            # The longer the average lifespan (avg_lifespan) allowed by the parameters,
            # the higher the chance they evolved further.
            
            # This is a 'weighted random' simulation
            # If avg_lifespan is low (<1000), they likely never leave Type 0.
            # If avg_lifespan is high (>100,000), they might reach Type II.
            
            luck = random.uniform(0, 1) * (avg_lifespan / 10000) 
            # Note: The logic above implies that longer L = higher "Tech Score"

            if luck < 1.0:
                stats["Type 0 (Pre-planetary, like Earth)"] += 1
            elif luck < 10.0:
                stats["Type I (Planetary Masters)"] += 1
            elif luck < 100.0:
                stats["Type II (Stellar Engineers)"] += 1
            else:
                stats["Type III (Galactic Rulers)"] += 1

        return stats

# --- MAIN EXECUTION ---
universe = DrakeEquation()

# Let's run a "Moderate" Scenario
# Not too pessimistic, not too optimistic.
N, L_adj = universe.calculate_civilizations(
    n_e=0.3,    
    f_l=0.3,    
    f_i=0.1,    
    f_c=0.1,    
    L=1000000,    # 50,000 years potential
    ai_resource_risk=0.2 # 20% risk AI consumes too much
)

print(f"Simulation Result: {N} Civilizations detected.")
print(f"Average Lifespan: {L_adj:.0f} years.")

# Now, let's categorize them
audit_report = universe.audit_civilizations(N, L_adj)

if isinstance(audit_report, dict):
    for civ_type, count in audit_report.items():
        print(f"  - {civ_type}: {count}")