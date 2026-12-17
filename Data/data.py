import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()
DATA_PATH = os.getenv("DATABASE_PATH")
NEW_PATH = os.getenv("NEW_DATABSE_PATH")
if DATA_PATH is None or NEW_PATH is None:
    raise ValueError("Paths environment variables are not set properly")

df = pd.read_csv(DATA_PATH)

# Now, we are starting to clean the data. We are basically setting up
# binary variables to 1 or 0, meaning yes or no, and stages variables.
# Note: I´m still researching to see which method is the better approach.

# The approach I chose was One Hot Encoding, which creates columns based on the stage variable that we want to
# manipulate

df = pd.get_dummies(df,columns=["furnishingstatus"],dtype=int) #This line takes care of furnishingstatus column

columns = df.columns.tolist()
df[columns] = df[columns].replace({"yes":1, "no":0}) # This line takes care of the binary variables

df.to_csv(NEW_PATH, index=False)

print("\033[92mData cleaned successfully! You can go to the model file.\033[0m")