import pandas as pd
import os
import sys

def analyze_data():
    file_path = 'je_samples (1).xlsx'

    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' not found.")
        sys.exit(1)

    try:
        df = pd.read_excel(file_path)
    except Exception as e:
        print(f"Error reading Excel file: {e}")
        sys.exit(1)

    # Basic analysis
    num_rows = len(df)

    # Date ranges
    date_cols = ['EffectiveDate', 'EntryDate']
    date_summary = {}
    for col in date_cols:
        if col in df.columns:
            try:
                df[col] = pd.to_datetime(df[col], errors='coerce')
                min_date = df[col].min()
                max_date = df[col].max()
                date_summary[col] = (min_date, max_date)
            except Exception as e:
                print(f"Error parsing date column {col}: {e}")
        else:
            print(f"Warning: Column {col} not found.")

    # Numeric columns
    numeric_cols = ['Debit', 'Credit', 'Amount']
    numeric_summary = {}

    for col in numeric_cols:
        if col in df.columns:
            # Convert to numeric, handle errors
            df[col] = pd.to_numeric(df[col], errors='coerce')

            summary = {
                'sum': df[col].sum(),
                'mean': df[col].mean(),
                'min': df[col].min(),
                'max': df[col].max(),
                'count': df[col].count()
            }
            numeric_summary[col] = summary
        else:
            print(f"Warning: Column {col} not found.")

    # Create output directory
    output_dir = 'output'
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    output_file = os.path.join(output_dir, 'summary.txt')

    with open(output_file, 'w') as f:
        f.write("Analysis of je_samples (1).xlsx\n")
        f.write("================================\n\n")

        f.write(f"Total Rows: {num_rows}\n\n")

        f.write("Date Ranges:\n")
        f.write("------------\n")
        for col, (min_d, max_d) in date_summary.items():
            f.write(f"{col}: {min_d} to {max_d}\n")
        f.write("\n")

        f.write("Numeric Statistics:\n")
        f.write("-------------------\n")
        for col, stats in numeric_summary.items():
            f.write(f"{col}:\n")
            f.write(f"  Count: {stats['count']}\n")
            f.write(f"  Sum:   {stats['sum']:,.2f}\n")
            f.write(f"  Mean:  {stats['mean']:,.2f}\n")
            f.write(f"  Min:   {stats['min']:,.2f}\n")
            f.write(f"  Max:   {stats['max']:,.2f}\n")
            f.write("\n")

    print(f"Analysis complete. Results written to {output_file}")

if __name__ == "__main__":
    analyze_data()
