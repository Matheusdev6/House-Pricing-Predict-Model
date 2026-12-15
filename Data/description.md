# Data directory

## Description

This directory was created to separate the predictive model from the dataset we’re using.
You will not have access to the dataset through GitHub as a part of the process of understanding how to clean data.
The link to where I found the dataset I used is: [Housing Prices Dataset](https://www.kaggle.com/datasets/yasserh/housing-prices-dataset).

## How to clean the dataset?

As I mentioned before in the README.md file, one of the purposes of the project is to make you analyze the code I’ve written to clear the data. 

### Step-by-step

- Select the columns you want to include in your file, and download it from Kaggle. **IMPORTANT:** select at least the column *"price"* and any other column, otherwise, it will be impossible to predict the house price. Another important information: the more columns you select, the best the model will be;
- Make sure the file is inside the /Data folder alongside this .md file and its name is *"Housing.csv"*.
- Create the env variable that points to the exact path that the dataset has according to the .env.example file;
- Run the file **"data.py"** inside the /Data folder. It will clean and prepare the data. 
