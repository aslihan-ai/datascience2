from math import sqrt
from collections import Counter

class StatEngine:
    def __init__(self, data):
        if not data:
            raise ValueError("Dataset cannot be empty.")

        # Clean data: keep only int/float
        self.data = []
        for x in data:
            if isinstance(x, (int, float)):
                self.data.append(x)
            else:
                raise TypeError(f"Invalid data type detected: {x}")

        if len(self.data) == 0:
            raise ValueError("No valid numeric data found.")

    # -------------------
    # CENTRAL TENDENCY
    # -------------------
    def get_mean(self):
        return sum(self.data) / len(self.data)

    def get_median(self):
        sorted_data = sorted(self.data)
        n = len(sorted_data)
        mid = n // 2

        if n % 2 == 0:
            return (sorted_data[mid - 1] + sorted_data[mid]) / 2
        else:
            return sorted_data[mid]

    def get_mode(self):
        counts = Counter(self.data)
        max_freq = max(counts.values())

        if max_freq == 1:
            return "No mode (all values are unique)"

        return [num for num, freq in counts.items() if freq == max_freq]

    # -------------------
    # DISPERSION
    # -------------------
    def get_variance(self, is_sample=True):
        n = len(self.data)
        if n < 2:
            raise ValueError("Variance requires at least 2 data points.")

        mean = self.get_mean()
        squared_diffs = [(x - mean) ** 2 for x in self.data]

        if is_sample:
            return sum(squared_diffs) / (n - 1)  # Bessel's correction
        else:
            return sum(squared_diffs) / n

    def get_standard_deviation(self, is_sample=True):
        return sqrt(self.get_variance(is_sample))

    # -------------------
    # OUTLIERS
    # -------------------
    def get_outliers(self, threshold=2):
        mean = self.get_mean()
        std_dev = self.get_standard_deviation()

        outliers = []
        for x in self.data:
            z_score = abs((x - mean) / std_dev)
            if z_score > threshold:
                outliers.append(x)

        return outliers