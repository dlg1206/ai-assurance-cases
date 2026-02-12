
List of Evidence

1. Sn_1.1: Implement a labeling codebook following ISO 25012 Data Quality Model guidelines, defining each label class with explicit inclusion/exclusion criteria, edge case handling, and 3-5 concrete examples per class. Reference: "Data Labeling Best Practices" (Google Cloud AI Platform Documentation)

   index_gsn_yaml

2. Sn_1.2: Require all annotators to complete a qualification test with minimum 90% agreement with gold-standard labels on a calibration dataset of 50-100 examples before beginning production work, as recommended in "Quality Assurance for Crowdsourcing" (ACM Computing Surveys, 2016)

   index_gsn_yaml

3. Sn_1.3: Implement stratified sampling inspection where 10% of labeled data is reviewed by expert validators, calculating per-annotator precision and recall metrics with alerts triggered when accuracy drops below 95%, following practices from "Handbook of Human Computation" (Springer, 2013)

   index_gsn_yaml

4. Sn_2.1: Calculate Fleiss' Kappa or Krippendorff's Alpha on 15% of double-annotated samples, requiring κ ≥ 0.75 for subjective tasks or κ ≥ 0.90 for objective tasks, per "Content Analysis: An Introduction to Its Methodology" (Sage Publications, 2018)

   index_gsn_yaml

5. Sn_2.2: Conduct weekly annotator consensus meetings to review high-disagreement cases (κ < 0.6), update the labeling codebook with clarified guidance, and re-label affected datapoints following the adjudication process described in "Guidelines for Human Subject Studies in Computing Systems" (ACM, 2014)

   index_gsn_yaml

6. Sn_2.3: Implement monthly recalibration sessions where annotators re-label a fixed set of 100 benchmark examples, comparing current results against baseline to detect drift, with retraining required if agreement drops >5%, based on "Temporal Quality Degradation in Crowdsourcing" (HCOMP, 2015)

   index_gsn_yaml

7. Sn_3.1: Conduct a confusion matrix analysis on validation data to identify classes with <80% precision or recall, then either merge overly-granular classes or split under-specified classes based on feature separability, following "Pattern Recognition and Machine Learning" (Bishop, 2006, Chapter 1.5)

   index_gsn_yaml

8. Sn_3.2: Ensure minimum 100 examples per class for simple classification tasks or 1000+ examples per class for complex deep learning tasks, following the guidance from "Deep Learning" (Goodfellow et al., 2016, Section 5.4.4). For imbalanced datasets, apply stratified sampling or synthetic minority oversampling (SMOTE) to achieve at least 1:3 minority-to-majority class ratio

   index_gsn_yaml

9. Sn_3.3: Implement a negative validation process where a second annotator reviews 20% of samples specifically to identify missing labels, with rework triggered when >5% of samples have incomplete label sets, per "A Literature Survey on Multi-Label Learning" (IEEE Transactions on Knowledge and Data Engineering, 2014)ularity in a model card or dataset datasheet as described in “Datasheets for Datasets” (Gebru et al.)

   index_gsn_yaml

