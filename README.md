# SI670-final-project
To run the code, first download the X_train, y_train, X_val, y_val, X_test, and y_test csv files in the following folder: https://drive.google.com/drive/folders/1WbIR20iq_nXzAxpDAgTnlGiVjYGAoTKN?usp=share_link. Then clone the repo, create a folder inside of it called "data" and put the downloaded csvs into that folder. Package dependencies can be found in requirements.txt.

If you are interested in reproducing the preprocessing visualizations, additionally download the update18.parquet file from the Google Drive folder and put it in the "data" folder. Then run the cells in data_preprocessing.ipynb.  

To run the machine learning models, run the cells in each of the labeled notebooks for each of the models (linear_regression.ipynb, svm.ipynb, gbdt_final.ipynb, neural_network_final.ipynb) to see the results for each model. The model that produced the best combination of RMSE, MAE and R<sup>2</sup> was the Gradient Boosted Decision Tree. To run this final model, run all of the cells in the final_model.ipynb file. Additionally, to run the model on a smaller dataset with a feature list of only accessible features, download the update18.parquet file from the Google Drive folder and run the accessible_features_model.ipynb file. 

## Data Exploration
The data_exploration folder contains several files that were used to explore the data and different models. In particular, gbdt_gridsearch.ipynb and neural_network_sandbox.ipynb are where we started working with the models and trying out different hyperparameters, structures, etc. However, they contain some errors, such as incorrect RMSE calculations and data leakage. gbdt_final.ipynb and neural_network_final.ipynb have the correct calculations and processes, but mostly only have the code for the best model designs. 

## Feature Lists
There are several csvs in the feature_information folder that relate to the features. refined_feature_list.csv is the list we used for the models for the bulk of the project. accessible_feature_list.csv is the smaller feature list that contains features we think would be accessible to the homeowner. Anything that starts with "lasso" comes from the lassoed features found using linear_regression.ipynb.

