import sys
import pandas as pd
import numpy as np
import os

def topsis(input_file, weights, impacts, output_file):
    # Check if file exists
    if not os.path.isfile(input_file):
        raise FileNotFoundError("Input file not found.")

    # Read CSV
    data = pd.read_csv(input_file)

    # Check minimum columns
    if data.shape[1] < 3:
        raise Exception("Input file must contain at least three columns.")

    # Extract numeric columns (2nd to last)
    numeric_data = data.iloc[:, 1:]

    # Check numeric values
    if not np.issubdtype(numeric_data.values.dtype, np.number):
        raise Exception("From 2nd to last columns must contain numeric values only.")

    # Convert weights and impacts
    weights = weights.split(',')
    impacts = impacts.split(',')

    # Validate weights and impacts length
    if len(weights) != numeric_data.shape[1] or len(impacts) != numeric_data.shape[1]:
        raise Exception("Number of weights, impacts and numeric columns must be same.")

    # Validate impacts
    for impact in impacts:
        if impact not in ['+', '-']:
            raise Exception("Impacts must be either '+' or '-'.")

    weights = np.array([float(w) for w in weights])

    # Step 1: Normalize
    norm = np.sqrt((numeric_data ** 2).sum())
    normalized = numeric_data / norm

    # Step 2: Multiply weights
    weighted = normalized * weights

    # Step 3: Ideal Best and Worst
    ideal_best = []
    ideal_worst = []

    for i in range(len(impacts)):
        if impacts[i] == '+':
            ideal_best.append(weighted.iloc[:, i].max())
            ideal_worst.append(weighted.iloc[:, i].min())
        else:
            ideal_best.append(weighted.iloc[:, i].min())
            ideal_worst.append(weighted.iloc[:, i].max())

    ideal_best = np.array(ideal_best)
    ideal_worst = np.array(ideal_worst)

    # Step 4: Separation Measures
    s_best = np.sqrt(((weighted - ideal_best) ** 2).sum(axis=1))
    s_worst = np.sqrt(((weighted - ideal_worst) ** 2).sum(axis=1))

    # Step 5: Topsis Score
    score = s_worst / (s_best + s_worst)

    # Ranking
    rank = score.rank(ascending=False).astype(int)

    # Append results
    data['Topsis Score'] = score
    data['Rank'] = rank

    # Save output
    data.to_csv(output_file, index=False)


if __name__ == "__main__":
    if len(sys.argv) != 5:
        print("Usage: python <program.py> <InputDataFile> <Weights> <Impacts> <OutputFileName>")
        sys.exit(1)

    input_file = sys.argv[1]
    weights = sys.argv[2]
    impacts = sys.argv[3]
    output_file = sys.argv[4]

    try:
        topsis(input_file, weights, impacts, output_file)
        print("Result successfully written to", output_file)
    except Exception as e:
        print("Error:", e)
