
List of Evidence

1. Sn_1: Implement runtime monitoring that compares incoming requests against documented operational design domain specifications (e.g., OpenAI's Usage Policies, NIST AI 600-1 Section 4.3 on operational boundaries) and rejects out-of-scope requests with appropriate error messages

   index_gsn_yaml

2. Sn_2.1: Implement schema validation using libraries like Pydantic (Python) or Joi (JavaScript) that verify data types, required fields, string lengths, and allowed value ranges before model processing

   index_gsn_yaml

3. Sn_2.2: Apply input sanitization following OWASP AI Security guidelines, including: removal of special characters in prompts, HTML/script tag stripping, maximum token length enforcement, and blocking of known prompt injection patterns using pattern matching or ML-based detectors like Lakera Guard or Microsoft Azure AI Content Safety

   index_gsn_yaml

4. Sn_2.3: Centralize input validation in a middleware layer or API gateway (e.g., using frameworks like FastAPI middleware or AWS API Gateway request validators) to ensure uniform application across all interfaces

   index_gsn_yaml

5. Sn_3.1: Implement uncertainty quantification using techniques such as: (1) prediction confidence thresholding, (2) ensemble disagreement metrics, or (3) out-of-distribution detection methods like Mahalanobis distance or anomaly detection models (reference: "A Baseline for Detecting Misclassified and Out-of-Distribution Examples in Neural Networks" by Hendrycks & Gimpel)

   index_gsn_yaml

6. Sn_3.2: Implement a fallback policy following the Fail-Safe Principle (IEC 61508 Section 7.4) that: (1) returns a low-confidence indicator to users, (2) escalates to human review for critical decisions, or (3) defaults to a conservative safe action defined per use case (e.g., rejecting a transaction rather than approving it under uncertainty)

   index_gsn_yaml

7. Sn_3.3: Create a test suite containing known edge cases and out-of-distribution samples (minimum 100 examples per edge case category), and verify that detection mechanisms achieve minimum 90% recall on these test cases, documenting results in a validation report following ISO/IEC 25010 quality testing standards

   index_gsn_yaml

