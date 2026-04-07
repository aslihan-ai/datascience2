from src.stat_engine import StatEngine
from src.monte_carlo import simulate_crashes

# Sample dataset
data = [50000, 60000, 70000, 120000, 300000, 1000000]

engine = StatEngine(data)

print("Mean:", engine.get_mean())
print("Median:", engine.get_median())
print("Mode:", engine.get_mode())
print("Variance (Sample):", engine.get_variance())
print("Standard Deviation:", engine.get_standard_deviation())
print("Outliers:", engine.get_outliers())

# Monte Carlo simulations
for days in [30, 365, 10000]:
    prob = simulate_crashes(days)
    print(f"Simulated crash probability over {days} days: {prob}")