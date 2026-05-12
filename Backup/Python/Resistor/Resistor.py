import csv

def round_to_three_decimals(number):
    return round(number, 3)

input_csv_filename = '10k.csv'
output_csv_filename = 'output10k.csv'

# Read input CSV and process values
with open(input_csv_filename, 'r') as input_file, open(output_csv_filename, 'w', newline='') as output_file:
    reader = csv.reader(input_file)
    writer = csv.writer(output_file)

    for row in reader:
        new_row = []
        for value in row:
            try:
                new_value = round_to_three_decimals(float(value))
                new_row.append(new_value)
            except ValueError:
                new_row.append(value)  # Keep non-numeric values as they are
        
        writer.writerow(new_row)

print("CSV values rounded and saved to", output_csv_filename)
