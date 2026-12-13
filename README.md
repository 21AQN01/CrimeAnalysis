# Deploying Machine Learning Models on Nautilus for Violent Crime Rate Prediction

### By: Anh Nguyen

## Project Overview:

For my project, I plan to reuse my 7040 Big Data Visualization final project. For this project, I explored the relationship between violent crime rates, poverty,and community age composition using the Communities and Crime dataset from the UCI Machine Learning Repository. The main goal of this project is to see whether socioeconomic and demographic factors can predict violent crime rates across communities. This matters because it adds context to public safety research. I will use linear regression as the baseline model, then random forest, and XGBoost to see which potentially more complex relationships exist between predictors and the violent crime rates. For performance, I will use R^2, RMSE, and MAE to see which has the highest feature importance to see the strongest predictors. On the cloud side, I will use Docker to containerize the project then deploy it on Nautilus cloud using Kubernetes jobs. Then I will create the workflow for each model to run as separate jobs for data preparation and model training. Specifically, a PVC will be used to store the datasets and make them accessible for jobs. 

## Project Structure:

```text
CrimeAnalysis/
│
├── data/
│   ├── communities.data
│   └── communities.names
│
├── models/
│   ├── data_prep.py
│   ├── linear_reg_model.py
│   ├── random_for_model.py
│   └── xgboost_model.py
│
├── data-job.yaml
├── linear-job.yaml
├── randomf-job.yaml
├── xg-job.yaml
│
├── Dockerfile
├── .dockerignore
├── .gitlab-ci.yml
├── requirements.txt
├── README.md
├── SETUP.md
└── CLOUDSETUP.md
```


## Project Configuration

** This project requires Python 3.11 and all the required lirbaries inside requirements.txt **

### Main Files

- `data_prep.py`: Data preparation, data cleaning.
- `linear_reg_model.py`: Trains/evaluate data using linear regression.
- `random_for_model.py`: Trains/evaluate data using random forest.
- `xgboost_model.py`: Trains/evaluate data using XGBoost.

### How to Run this Program (Wihtout Cloud):

1. Clone the repo: git clone https://github.com/21AQN01/CrimeAnalysis

2. Make sure all required libaries are installed using: pip install -r requirements.txt

3. Run the scripts in the following order: data_prep.py, linear_reg_model.py, random_for_model.py, xgboost_model.py.