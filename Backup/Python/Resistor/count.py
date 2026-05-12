import pandas as pd

# Read CSV file into a pandas DataFrame
csv_file_path = 'output.csv'  # Replace with your CSV file path
data = pd.read_csv(csv_file_path)

# Assuming the column name in the CSV file is 'data_column'
data_column = data['val']

# Calculate the count of each unique value in the column
value_counts = data_column.value_counts().reset_index()
value_counts.columns = ['Value', 'Count']

# Sort the value counts by 'Value' in ascending order
value_counts = value_counts.sort_values(by='Value')

# Path for the output CSV file
output_csv_path = 'output_data.csv'  # Replace with your desired output CSV file path

# Save the sorted value counts to a new CSV file
value_counts.to_csv(output_csv_path, index=False)

print("Output CSV file saved successfully.")
