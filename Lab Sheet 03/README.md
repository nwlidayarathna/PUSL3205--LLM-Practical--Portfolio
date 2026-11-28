# Lab Sheet 03: Developing a Tiny Transformer Language Model

**Module:** PUSL3205 – Large Language Models and Generative AI

**Dataset:** TinyStories – Hugging Face


## 1. Objective

The objective of this practical was to explore the architecture and working principles of Transformer language models by developing and training a small causal Transformer model.

The practical involved preparing text data for next-character prediction, implementing the Transformer architecture, evaluating the trained model and generating new stories.

## 2. Dataset

The practical used the TinyStories dataset available through Hugging Face.

A smaller subset was selected to make the training process manageable:

- Training stories: 3,000
- Validation stories: 400

The dataset contains short stories that can be used to explore language modelling and text generation.

## 3. Tasks and Implementation

The following activities were completed:

1. Installed the required Python libraries and configured the computing environment.
2. Checked the available computing device, including GPU availability.
3. Loaded a subset of the TinyStories dataset.
4. Explored the dataset and analysed story-length distributions.
5. Created a character-level tokenizer by assigning integer IDs to unique characters.
6. Prepared input and target sequences for next-character prediction.
7. Implemented a small causal Transformer language model using PyTorch.
8. Trained the model using the prepared training data.
9. Monitored training and validation performance.
10. Evaluated the model and generated stories using the trained model.
11. Compared different model settings and experimental configurations.
12. Saved the trained model, generated samples, plots and experiment results.

## 4. Technologies and Libraries

- Python
- PyTorch
- Hugging Face Datasets
- NumPy
- Pandas
- Matplotlib
- tqdm

## 5. Results and Evidence

The practical generated:

- Dataset exploration results
- Story-length distribution visualisation
- Training and validation performance results
- Generated story samples
- Model configuration comparisons
- Saved model files and experiment records

Screenshots of the training process, evaluation results and generated stories should be included.

## 6. Observations

The practical demonstrated how a causal Transformer learns patterns from sequential text data and generates new text based on previously learned character patterns.

The quality of generated stories depends on factors such as training data, model architecture, training duration and model settings.

A small Transformer is useful for understanding the basic architecture, although its generation quality and language capabilities are limited compared with larger pretrained language models.

## 7. Learning Outcomes

Through this practical, I gained experience in:

- Understanding the basic principles of Transformer language models.
- Exploring and preparing text datasets.
- Implementing character-level tokenisation.
- Preparing next-character prediction sequences.
- Developing a causal Transformer using PyTorch.
- Training and evaluating a language model.
- Generating text using a trained model.
- Understanding the influence of model configurations on generation quality.




