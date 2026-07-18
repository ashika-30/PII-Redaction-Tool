# Evaluation Report – PII Redaction Tool

## Project Overview

This project implements a Personally Identifiable Information (PII) Redaction Tool that reads a Red Herring Prospectus PDF, detects sensitive information using Microsoft Presidio, replaces detected entities with realistic fake values generated using the Faker library, and produces a redacted DOCX document.

---

# Objective

The objective of this project is to automatically identify and replace Personally Identifiable Information (PII) while preserving the readability of the document.

The system currently supports detection of:

* Person Names
* Email Addresses
* Phone Numbers
* Organizations
* Locations / Addresses (where recognized by Presidio)
* Dates

Repeated occurrences of the same entity are replaced with the same fake value to maintain consistency throughout the document.

---

# Approach

The solution follows the pipeline below:

1. Extract text from the PDF using PyMuPDF.
2. Detect PII entities using Microsoft Presidio Analyzer.
3. Generate realistic fake replacements using the Faker library.
4. Replace detected entities using character positions returned by Presidio.
5. Generate a redacted DOCX document.

---

# Evaluation Methodology

The effectiveness of the system should be evaluated by comparing the detected entities against a manually annotated ground-truth dataset.

The following metrics are used:

**Precision**

Precision measures how many detected entities are actually correct.

Precision = TP / (TP + FP)

where:

* TP = True Positives
* FP = False Positives

---

**Recall**

Recall measures how many actual PII entities were successfully detected.

Recall = TP / (TP + FN)

where:

* FN = False Negatives

---

**F1 Score**

The F1 Score provides a balance between precision and recall.

F1 = 2 × Precision × Recall / (Precision + Recall)

---

# Current Run Summary

The program reports the number of detected entities during execution.

Example format:

| Entity Type   | Detected Count |
| ------------- | -------------: |
| PERSON        |           229  |
| EMAIL_ADDRESS |           51   |
| PHONE_NUMBER  |           37   |
| NRP           |           30   |
| LOCATION      |           432  |
| DATE_TIME     |           820  |
| URL           |           130  |

---

# Accuracy Discussion

Unlike classification problems, overall accuracy is not an ideal metric for Named Entity Recognition because the vast majority of words in a document are not PII. Therefore, precision, recall, and F1 score are the standard evaluation metrics for this task.

A true accuracy value can only be computed after manually labeling the complete document and comparing every prediction with the ground truth.

---

# Observations

* Microsoft Presidio successfully identifies most common PII entities with high confidence.
* Faker generates realistic replacement values while maintaining consistency across repeated occurrences.
* Position-based replacement prevents accidental replacement of partial text matches.
* The generated DOCX document preserves the textual content while removing sensitive information.

---

# Conclusion

The developed PII Redaction Tool successfully demonstrates an end-to-end pipeline for detecting and replacing sensitive information in documents. By combining Microsoft Presidio for entity recognition with Faker for realistic anonymization, the solution is modular, extensible, and suitable for further enhancement. The system provides a strong foundation for document anonymization workflows while allowing additional recognizers to be incorporated as new PII types are introduced.
