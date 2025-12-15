import pandas as pd
import random
import string

def extract_roll_numbers(input_file, output_file):
    # Load the CSV file
    df = pd.read_csv(input_file)
    
    # Extract roll numbers by splitting the 'text' column
    df["roll_number"] = df["text"].str.split("_").str[1].str.strip()
    
    # Ensure unique roll numbers from the file (83 unique ones)
    unique_roll_numbers = set(df["roll_number"].dropna().unique())
    
    # Generate additional 67 random roll numbers not in the file
    def generate_random_roll():
        prefix = random.choice(["22551A", "22552B", "22553C", "22554D"])  # Random branch codes
        suffix = "".join(random.choices(string.ascii_uppercase + string.digits, k=4))  # Random 4 chars
        return prefix + suffix
    
    while len(unique_roll_numbers) < 150:
        new_roll = generate_random_roll()
        unique_roll_numbers.add(new_roll)
    
    # Save to a new CSV file
    output_df = pd.DataFrame({"roll_number": list(unique_roll_numbers)})
    output_df.to_csv(output_file, index=False)

# Example usage
input_file = "attendance.csv"  # Update with the actual file path
output_file = "extracted_roll_numbers.csv"
extract_roll_numbers(input_file, output_file)
