import pandas as pd
import numpy as np

# 1. Define the Raw Dataset
intern_data = {
    'Applicant_ID': [101, 102, 103, np.nan, 105, 106],
    'Tech_Stack': ['Python', 'SQL', np.nan, 'Java', 'SQL', np.nan],
    'Test_Score': [85, np.nan, 92, 78, 45, 88], 
    'Experience_Years': [1, 0, 2, np.nan, 1, 3]
}

# 2. Load it into a Pandas DataFrame
df = pd.DataFrame(intern_data)
print("--- Original Raw Data ---")
print(df)
print("\n" + "="*30 + "\n")

# 3. Apply the Preprocessing Strategy

# Step A: Drop rows where the Applicant_ID is missing
df_cleaned = df.dropna(subset=['Applicant_ID']).copy()

# Step B: Fill missing Tech_Stack with the Mode (Most frequent)
most_common_stack = df_cleaned['Tech_Stack'].mode()[0]
df_cleaned['Tech_Stack'] = df_cleaned['Tech_Stack'].fillna(most_common_stack)

# Step C: Fill missing Test_Score with the Median 
median_score = df_cleaned['Test_Score'].median()
df_cleaned['Test_Score'] = df_cleaned['Test_Score'].fillna(median_score)

# Step D: Fill missing Experience_Years with 0
df_cleaned['Experience_Years'] = df_cleaned['Experience_Years'].fillna(0)

# 4. Show the Results
print("--- Cleaned Data ---")
print(df_cleaned)

# 5. Save the Cleaned Data to a CSV file
# index=False prevents Pandas from exporting the row numbers (0, 1, 2, 4, 5) as a new column
df_cleaned.to_csv('cleaned_intern_data.csv', index=False)

print("\nSuccess: Cleaned data saved to 'cleaned_intern_data.csv'")