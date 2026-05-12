import os

def separate_arrays(input_file_path, output_folder_path):
    # Create the output folder if it doesn't exist
    if not os.path.exists(output_folder_path):
        os.makedirs(output_folder_path)

    with open(input_file_path, 'r') as input_file:
        array_lines = input_file.read().splitlines()

    for i, array_line in enumerate(array_lines):
        # Creating a separate file for each array
        output_file_path = os.path.join(output_folder_path, f'array_{i+1}.txt')
        
        with open(output_file_path, 'w') as output_file:
            output_file.write(array_line)

if __name__ == "__main__":
    # Replace 'input.txt' with the path to your input file
    input_file_path = 'sound2.txt'
    
    # Replace 'output_folder' with the desired output folder path
    output_folder_path = 'output_folder'
    
    separate_arrays(input_file_path, output_folder_path)
