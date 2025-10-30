### Objective:
The goal of this project is to demonstrate practical data cleaning skills using Python. I take a raw dataset, identify and handle missing, duplicate, or inconsistent data, and prepare it for analysis.

### Skills Demonstrated:

- Data wrangling and preprocessing

- Handling missing values and outliers

- String formatting and date conversion

- Feature standardization

- Dataset documentation and reproducibility

### 🧰 Tools Used:

- Python (Pandas, NumPy)
- Pycharm
- Matplotlib / Seaborn (for quick visual checks)

### 📊 Steps Involved:

1. Importing Libraries and Dataset

`import pandas as pd
import numpy as np
df = pd.read_csv('dataset.csv')
df.head()`


### Exploring the Dataset

- Checked shape, datatypes, missing values

- Reviewed unique values and summary statistics

- Handling Missing Values

- Filled, imputed, or dropped depending on context

- Removing Duplicates

`df.drop_duplicates(inplace=True)`


- Fixing Inconsistent Data

- Standardized text case (str.lower())

- Normalized date/time formats

- Cleaned categorical variables

- Outlier Detection (Optional)

- Used IQR or z-score method to identify and handle outliers

- Final Cleaned Dataset Export

`df.to_csv('cleaned_dataset.csv', index=False)`

###📈 Outcome:

- The dataset is now clean, structured, and ready for analysis or machine learning tasks.

### 🔗Dataset Source:

[[Kaggle / UCI / Custom Source Link](https://www.kaggle.com/datasets/shivamb/netflix-shows)]
