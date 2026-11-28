# Lab Sheet 04: Fine-Tuning Large Language Models Using LoRA and QLoRA

**Module:** PUSL3205 – Large Language Models and Generative AI

**Practical Topic:** Parameter-Efficient Fine-Tuning

## 1. Objective

The objective of this practical was to explore how a pretrained language model can be adapted to a specific task using parameter-efficient fine-tuning techniques.

The practical focused on understanding and applying LoRA and QLoRA, preparing a small instruction-based dataset, fine-tuning a language model and comparing its responses with those of the original pretrained model.

## 2. Practical Application

A computer shop customer-support scenario was used to demonstrate how fine-tuning can help a language model respond to questions about products, warranties, repairs, returns and other customer-support topics.

A small question-and-answer dataset was prepared to provide examples for adapting the model to the selected domain.

## 3. Tasks and Implementation

The following activities were completed:

1. Configured the Google Colab environment and checked GPU availability.
2. Installed the required machine learning and fine-tuning libraries.
3. Loaded a pretrained language model and its tokenizer.
4. Prepared the domain-specific instruction and response dataset.
5. Processed the dataset into the required training format.
6. Configured LoRA for parameter-efficient fine-tuning.
7. Explored QLoRA using 4-bit quantisation to reduce memory requirements.
8. Trained the model using the selected fine-tuning configuration.
9. Compared the original and fine-tuned models using held-out questions.
10. Tested both models using previously unseen questions.
11. Prepared a manual evaluation template to compare response quality.
12. Saved evaluation results, experiment information and relevant output files.

## 4. Technologies and Libraries

- Python
- Google Colab
- PyTorch
- Hugging Face Transformers
- Hugging Face Datasets
- PEFT
- BitsAndBytes
- Pandas

## 5. Results and Evidence

The practical produced:

- Fine-tuning configuration details
- Training and evaluation outputs
- Original model and fine-tuned model responses
- Held-out question comparisons
- Unseen question comparisons
- Manual evaluation template
- Experiment configuration information

Screenshots of GPU availability, training progress and model responses should be included.

## 6. Observations

LoRA reduces the number of trainable parameters by introducing small trainable adapter matrices while keeping most pretrained model parameters frozen.

QLoRA further reduces memory requirements by using a quantised base model, allowing fine-tuning to be performed with more limited computing resources.

The practical also demonstrated that fine-tuning does not guarantee factual accuracy. A small training dataset may lead to memorisation and limited generalisation to unfamiliar questions.

The original and fine-tuned model responses should be compared using the actual evaluation results from the experiment.

## 7. Learning Outcomes

Through this practical, I gained experience in:

- Understanding the purpose of LLM fine-tuning.
- Preparing instruction-based datasets.
- Loading pretrained language models.
- Understanding parameter-efficient fine-tuning.
- Applying LoRA and QLoRA configurations.
- Understanding the role of quantisation.
- Comparing original and fine-tuned model responses.
- Evaluating model behaviour on held-out and unseen questions.
- Recognising the limitations of small fine-tuning datasets.

