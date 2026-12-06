# Day 02 – Support Ticket Classifier

## Objective
To test a support-ticket classifier using zero-shot and few-shot prompting and structured JSON output.

## Test Dataset
Five fictional support tickets were created and labeled before running the model.

## Model
openai/gpt-oss-120b

## Assignments

### 1. Zero-Shot Prompt
Classified tickets without providing examples.

### 2. Few-Shot Prompt
Classified tickets using examples in the prompt.

### 3. JSON Output
Generated structured JSON responses for all five tickets.

## Results

| Evaluation | Score |
|---|---|
| Zero-Shot Routing | 5/5 |
| Few-Shot Routing | 5/5 |
| JSON Validity | 5/5 |

## Limitation
The classifier may misclassify tickets that contain unclear or multiple issues.

## Files
- support_ticket_classifier.py
- results.json
- output.txt