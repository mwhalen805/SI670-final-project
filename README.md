# SI670-final-project
To run the code, first download the X_train, y_train, X_val, y_val, X_test, and y_test csv files in the following folder: https://drive.google.com/drive/folders/1WbIR20iq_nXzAxpDAgTnlGiVjYGAoTKN?usp=share_link. Then clone the repo, create a folder inside of it called "data" and put the downloaded csvs into that folder.

If you are interested in reproducing the preprocessing visualizations, additionally download the update18.parquet file from the Google Drive folder and put it in the "data" folder. Then run the cells in the data_preprocessing.ipynb folder.  

To run the machine learning models, run the cells in each of the labeled notebooks for each of the models (linear_regression.ipynb, svm.ipynb, gbdt.ipynb, ...) to see the results for each model. The model that produced the best combination of RMSE, MAE and R<sup>2</sup> was ... . To run this final model, run all of the cells in the final_model.ipynb file. 

## Neural Network Sandbox vs. Polished
neural_network_sandbox.ipynb is where we started working with the neural network model and trying out different hyperparameters, structures, etc. However, it contains some errors, such as incorrect RMSE calculations and data leakage. neural_network_polished.ipynb has the correct calculations and processes, but only has the code for the best neural network design. 

## Feature Lists
There are several csv's in the root folder that relate to the features. Anything that starts with "lasso" comes from the lassoed features found in linear_regression.ipynb. refined_feature_list.csv is the list we used for the models for the bulk of the project. accessible_feature_list.csv is the smaller feature list that contains features we think would be accessible to the homeowner.

