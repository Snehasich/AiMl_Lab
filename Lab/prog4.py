import pandas as pd

# Function to implement the Find-S algorithm
def find_s_algorithm(training_data):

    # Initialize hypothesis as None
    hypothesis = None

    # Iterate through each training example
    for index, row in training_data.iterrows():

        # Consider only positive examples
        if row['PlayTennis'] == 'Yes':

            # Extract attributes (exclude target column)
            instance = row[:-1].values

            # If first positive example, initialize hypothesis
            if hypothesis is None:
                hypothesis = instance.copy()

            else:
                # Generalize hypothesis where necessary
                for i in range(len(hypothesis)):
                    if hypothesis[i] != instance[i]:
                        hypothesis[i] = '?'

    return hypothesis

df = pd.read_csv('playtennis.csv', header=None)

# Assign column names (if not present in CSV)
df.columns = ['Outlook', 'Temperature', 'Humidity', 'Wind', 'PlayTennis']

# Run Find-S algorithm
final_hypothesis = find_s_algorithm(df)

# Output final hypothesis
print("Final Hypothesis:", final_hypothesis)