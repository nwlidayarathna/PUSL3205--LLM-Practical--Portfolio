# Lab Sheet 01: Sentiment Analysis Using Traditional Machine Learning

**Module:** PUSL3205 – Large Language Models and Generative AI

## 1. Objective

The objective of this practical was to develop and evaluate traditional machine learning models for binary sentiment classification. The activity involved preparing and exploring text data, applying text preprocessing techniques, extracting numerical features using Bag of Words and TF-IDF, and training machine learning classifiers to classify reviews as positive or negative.

## 2. Dataset

The practical used the UCI Sentiment Labelled Sentences dataset, which contains customer and movie reviews collected from three sources:

- Amazon
- IMDb
- Yelp

Each review contains a binary sentiment label:

- `0` – Negative sentiment
- `1` – Positive sentiment

## 3. Tasks and Implementation

The following activities were completed:

1. Loaded and combined the Amazon, IMDb and Yelp datasets using Pandas.
2. Examined dataset dimensions, sentiment distributions and data quality.
3. Investigated missing values, duplicate reviews and conflicting sentiment labels.
4. Applied text cleaning and preprocessing techniques.
5. Performed exploratory data analysis, including word-frequency and review-length analysis.
6. Converted text into numerical features using Bag of Words and TF-IDF.
7. Trained and evaluated traditional machine learning classification models.
8. Compared model performance using accuracy, precision, recall and macro F1-score.
9. Tested the trained model using previously unseen sentences.
10. Saved the cleaned dataset, model comparison results, trained model and other experiment outputs.

## 4. Technologies and Libraries

- Python
- Pandas and NumPy
- NLTK
- Scikit-learn
- Matplotlib
- Seaborn
- Joblib

## 5. Results and Evidence

The practical produced sentiment analysis results, model evaluation metrics, visualisations and predictions for new sentences.

In the completed experiment, TF-IDF with Linear SVM achieved the highest observed test accuracy of **85.52%** and a macro F1-score of **0.8552**.

The following evidence can be included:

- Dataset loading and validation output
- Text preprocessing results
- Sentiment distribution visualisation
- Word-frequency analysis
- Model comparison table
- Model comparison chart
- Predictions for new sentences

## 6. Observations

The practical demonstrated how text preprocessing and feature extraction influence traditional machine learning performance. TF-IDF with Linear SVM performed best among the evaluated configurations in this experiment.

The results also demonstrated the importance of using appropriate evaluation metrics rather than relying only on accuracy.

## 7. Learning Outcomes

Through this practical, I gained experience in:

- Loading and validating real-world text datasets.
- Applying text preprocessing techniques.
- Performing exploratory text analysis.
- Understanding Bag of Words and TF-IDF.
- Training traditional machine learning classifiers.
- Evaluating and comparing classification models.
- Applying a trained model to previously unseen text.

