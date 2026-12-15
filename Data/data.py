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

df.to_csv(NEW_PATH, index=False)
