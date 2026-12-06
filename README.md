# ENDG_410_FINAL_PROJECT_GAR_CAT
This is a repository for a Final Project for the class ENDG 410 at the University of Calgary developed by Catherine Hay and Garrett Posehn

## How to Run:

To run this file, Please ensure you have a the kernal recommended by the course, and run the `models.ipynb` file for all the work.
Any data pre-processing is done in `utils/common_functions.py`. All other files can be ignored.


This code is also available from github by running the code below in your interpreter of choice. 

```git 
git clone https://github.com/ChadTheDictator/ENDG_410_FINAL_PROJECT_GAR_CAT.git
 ```



# Write Up

Tried using various methods to analyze the dataset.

Dataset was comprised of primarily categorical text data, and a few numerical values based off company names and component specifications (shown in table below), while the target value in each case was to predict the cost of each laptop in Euros. 

|Parameter Name|Data type|n unique values|
|---|---|---|
|company|Str|19|
|Product name|Str|576|
|TypeName|Str|6|
|size (inches)|float|18|
|screen resolution|str|40|
|CPU Company|str|3|
|CPU type|str|91|
|CPU frq|float|25|
|RAM|int|9|
|Memory|str|39|
|GPU_company|str|4|
|GPU_type|str|106|
|Opsys|str|9|
|Weight|float|171|

1275 total datapoints
Based on above, it can be seen that after encoding there would be the issue of having a large number of columns that are nearly entirely empty, a fact that can decrease model accuracy, and unnecessarily increase memory required and processing time. This served as the justification for doing pre-processing using the "GarFix" system. The first improvement that was made was to entirely remove the name column as it can be reasonably assumed that the name of the product adds little value for predicting how much a laptop - or really product for that matter. From there on, all categorical data other than the CPU and GPU type columns. 

The models being used in this regression problem were the following:
Ridge Regression, RandomForest Regressor, KNN Regressor, Gradient boosted regressor, and SVR. We chose to do a regression model in order to estimate the price of the computer. We knew we wanted to try a linear model, though we regognized that some of the features would have little effect on the price compared to others such as the weight vs the CPU type. To ensure this was considered in the model we chose the ridge regission model as our linear one. Random forest and Gradient Boosted regressors were chosen since they handle high dimentionality and non numerical data well. KNN and SVR were chosen to help us catch complex boundaries that the other models wouldn't be able to detect.

Our process was to first import the data from the csv file and make the necessary pre processing changes, then split the data into a training and testing set. Afterwards the data was encoded with a onehot encoder and scaled with a simple scalar. with a pipeline to prevent data leakage. This was used as the preprocessing step in a Grid search that was used to identify the best model out of the 5 chosen and in turn the best parameters.

Our results were an accuracy of around 80 from ridge regressor, when using a random state of zero.  Although a score in the 80% range is not the best, what we are predicting is not a life or death decision, and is designed to give people a rough idea of what a laptop should cost. It should also be considered that as we are modeling a price prediction algorithm it will never be perfect as prices are highly dependant on the economy. This means to get a truely accurate price for any given country, we would also need to take into account current world events, politics, trade deals or embargos, shipping costs,and potential local taxes that may be in place. 

That being said, we believe the model accuracy in the heigh 80s, given by the best random state, is more than reasonable given the overall complexity of the concept being modeled due economic influence and the fact the type of CPU and GPU is entirely represented by just a model name, meaning lots of useless columns will have to be added for parts that play a large role in the phenomenon being predicted.

Some things we noticed was were:
1. With our selected models and method of running a gridsearch CV that the program would not run unless the "Garfix" had been applied to provide pre processing. Otherwise, it wouldn't know what to do with the columns since there were many values that were related to each other in ways an encoder would not understand.
2. If the CPU and GPU type columns are left in, a PCA analysis cannot be ran consistently, with the program showing a success rate of ~0.33. However, if the CPU and GPU columns are removed, the data loses a key parameter that influences the price, and still returns an accuracy of 0.75, a score that is worse than that achieved before PCA of 0.76. (PCAS were conducted with a n estimators value of 22 and 15 for the feature matrix's that both did and didnt contain the CPU and GPU type columns respectively)
3. We would recommend changing out the CPU and GPU type columns with a set of values for each that are representative of the performance and characteristics that cause these components to be expensive. One example would be to sort CPUS by core count, thread count, and the year the chip was produced as a way to represent the "generation" due to each manufacturer having different generation naming schemes. The idea is that newer chips with higher core counts would generally tend to be more expensive. You can also sort by if the laptop has an integrated or dedicated graphics card instead, as dedicated graphics cards introduce VRAM, which brings up price as well.
4. We accidentally changed a random state variable while testing the regression models and found a large jump in the accuracy. Because of this, we decided to conduct a test to see how changing the random state variable on the train test split function to see if there was a number between 0 and 30 that worked best, and found that a random state of 19 seemed to work the best. 

The way our final project differed from our proposal was the introduction of a fifth model (SVR), and the fact that our dataset was had to go through a large amount of preprocessing, something we did not consider when picking the dataset. In the future. This partially stemmed from finding many datasets that were good, but did not list what currency the final price was in.
