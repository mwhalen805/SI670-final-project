# SI670-final-project
To run the code, first download the X_train, y_train, X_val, y_val, X_test, and y_test csv files in the following folder: https://drive.google.com/drive/folders/1WbIR20iq_nXzAxpDAgTnlGiVjYGAoTKN?usp=share_link. Then clone the repo, create a folder inside of it called "data" and put the downloaded csvs into that folder.

If you are interested in reproducing the preprocessing visualizations, additionally download the update18.parquet file from the Google Drive folder and put it in the "data" folder. Then run the cells in the data_preprocessing.ipynb folder.  

To run the machine learning models, run the cells in each of the labeled notebooks for each of the models (linear_regression.ipynb, svm.ipynb, gbdt.ipynb, ...) to see the results for each model. The model that produced the best combination of RMSE, MAE and R<sup>2</sup> was ... . To run this final model, run all of the cells in the final_model.ipynb file. 

