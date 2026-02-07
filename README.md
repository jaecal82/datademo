# Data Analysis Workflow

This repository contains a GitHub Actions workflow to analyze General Ledger (GL) data from Excel files.

## Files

*   `je_samples (1).xlsx`: The input Excel file containing GL data.
*   `analyze_data.py`: Python script that performs the analysis.
*   `.github/workflows/data_analysis.yml`: The GitHub Actions workflow definition.

## Usage

The workflow runs automatically on every push to the `main` branch. You can also trigger it manually from the "Actions" tab in GitHub.

1.  Go to the "Actions" tab.
2.  Select "Data Analysis Workflow".
3.  Click "Run workflow".

## Output

After the workflow completes, you can download the analysis results as an artifact named `analysis-results`. This artifact contains a file `summary.txt` with:

*   Total row count.
*   Date ranges for `EffectiveDate` and `EntryDate`.
*   Summary statistics (Sum, Mean, Min, Max) for `Debit`, `Credit`, and `Amount`.

## Reusability

To analyze a new GL dump:
1.  Replace `je_samples (1).xlsx` with your new file (ensure the filename matches or update the script).
2.  Push the changes to GitHub.
3.  The workflow will automatically run and generate the new analysis.
