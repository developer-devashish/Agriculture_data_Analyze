Agriculture Climate Analyzer
A data analysis project that explores the relationship between climate factors (temperature & rainfall) and crop yields using Python.

Project Overview
This project analyzes how environmental factors like temperature and rainfall impact the yield of different crops such as:
Lemon 
Mango 
Onion 
Potato 
The goal is to identify patterns and relationships that can help in data-driven agricultural insights.

Technologies Used
Python 
Pandas (Data Cleaning & Analysis)
Matplotlib (Data Visualization)
Dataset Used

The project uses multiple CSV datasets:
lemons.csv
mangoes.csv
onions.csv
potatoes.csv
rainfall.csv
temperature.csv

Project Workflow
Data Loading
Imported multiple datasets using Pandas
Data Cleaning
Filtered only Yield-related data
Selected relevant columns
Renamed columns for consistency
Data Transformation
Standardized column names (YEAR, yield values)
Prepared datasets for merging
Data Merging
Combined all datasets into a single DataFrame based on YEAR
Data Visualization
Created scatter plots to analyze:
Temperature vs Crop Yield

Output
The project generates a scatter plot showing how temperature affects crop yields across different crops.

Insights:
Helps identify trends between climate and agricultural productivity
Useful for understanding climate impact on farming
 How to Run the Project
Clone the repository:
git clone https://github.com/your-username/agriculture-climate-analyzer.git
Install dependencies:
pip install pandas matplotlib
Run the script:
python Agriculture_climate_analyser.py

 Author
 Devashish Ghosh
