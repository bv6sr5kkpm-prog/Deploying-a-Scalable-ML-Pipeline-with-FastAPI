# Model Card

For additional information see the Model Card paper: https://arxiv.org/pdf/1810.03993.pdf

## Model Details

The model is a Random Forest Classifier developed using the scikit-learn library. The model performs binary classification to predict whether an individual earns more than $50,000 annually. A random state of 42 was used to make the results reproducible.

## Intended Use

The model is intended for educational purposes as part of the Udacity Machine Learning DevOps course. It demonstrates how to train, evaluate, and deploy a machine learning model using FastAPI.

The model should not be used to make employment, lending, or other financial decisions about individuals.

## Training Data

The model was trained using the Census dataset provided by Udacity. The original dataset contains 32,561 records and 15 columns, including 14 input features and one target variable named salary.

The dataset was split into 80% training data and 20% testing data. The training dataset contains 26,048 records. Categorical features were processed using OneHotEncoder, and the salary labels were converted into binary values using LabelBinarizer.

## Evaluation Data

The remaining 20% of the dataset, containing 6,513 records, was used to evaluate the model. The testing data was processed using the encoders fitted on the training data.

The model was also evaluated on individual categorical data slices to understand how performance varies across different groups.

## Metrics

The model was evaluated using precision, recall, and F1 score. These metrics were selected because the dataset contains an imbalanced distribution of salary categories.

| Metric | Score |
|--------|-------|
| Precision | 0.7391 |
| Recall | 0.6384 |
| F1 Score | 0.6851 |

The model achieves a precision of 73.91%, a recall of 63.84%, and an F1 score of 68.51%.

Performance metrics for individual categorical data slices are documented in slice_output.txt.

## Ethical Considerations

The dataset contains demographic features such as race, sex, and native country. These features may introduce bias into the model and result in different performance across demographic groups.

The model should be evaluated for potential bias before being considered for any real-world application.

## Caveats and Recommendations

The dataset is imbalanced, with approximately 75.92% of individuals earning $50,000 or less and 24.08% earning more than $50,000.

Some categorical features contain missing information represented by question marks. These values were retained as categories during processing. Duplicate records were also retained.

Some categorical data slices contain very few records, which may make their performance metrics unreliable. The provided metrics function also assigns a score of one when a metric is undefined because of division by zero.

Future improvements could include additional data cleaning, hyperparameter tuning, and further evaluation of model fairness.