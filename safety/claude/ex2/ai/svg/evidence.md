
List of Evidence

1. Sn_1.1: Implement labeler qualification program per ISO 25012:2008 data quality standard requiring: (1) documented training materials covering all label classes with examples, (2) certification test achieving ≥90% agreement with gold standard dataset, (3) annual recertification

   index_gsn_yaml

2. Sn_1.2: Develop labeling guidelines following Google's "Data Quality for Machine Learning" practices: (1) include decision trees for edge cases, (2) provide 5+ positive and negative examples per class, (3) maintain versioned documentation with change logs, (4) conduct quarterly review sessions with labelers to address ambiguities

   index_gsn_yaml

3. Sn_1.3: Implement multi-stage verification per Labelbox quality assurance framework: (1) random sampling of 10% of labels for expert review, (2) calculate Cohen's kappa ≥0.8 between labelers and gold standard, (3) track and remediate labels below quality threshold, (4) maintain audit trail of all label changes

   index_gsn_yaml

4. Sn_2.1: Follow Krippendorff's alpha methodology documented in "Content Analysis: An Introduction to Its Methodology": (1) have 3+ labelers independently label 15% overlapping subset, (2) calculate Krippendorff's alpha ≥0.8 for all label classes, (3) conduct consensus meetings to resolve systematic disagreements, (4) update guidelines based on disagreement patterns

   index_gsn_yaml

5. Sn_2.2: Implement test-retest methodology per psychological assessment standards: (1) randomly re-present 5% of previously labeled data to same labelers after 2+ week interval, (2) measure agreement rate ≥85% with own previous labels, (3) provide retraining if agreement <85%, (4) track labeler consistency scores monthly

   index_gsn_yaml

6. Sn_2.3: Implement drift detection per AWS SageMaker Ground Truth best practices: (1) track label distribution weekly for statistical changes using chi-square test (p<0.05), (2) re-label random 5% sample from each time period to compare with current guidelines, (3) trigger full review if >10% divergence detected, (4) document all guideline changes and re-label affected datapoints

   index_gsn_yaml

7. Sn_3.1: Apply schema validation methodology from "A Survey on Data Collection for Machine Learning" (Roh et al., 2021): (1) conduct task analysis workshop with ML engineers and domain experts to define minimal sufficient label set, (2) validate schema covers 95%+ of expected use cases through pilot labeling of 100+ diverse samples, (3) perform ablation study removing each label type to verify necessity, (4) document rationale for inclusion of each label in schema specification

   index_gsn_yaml

8. Sn_3.2: Implement coverage analysis per "Active Learning Literature Survey" (Settles, 2009): (1) stratify dataset by key features and verify each stratum has minimum 30 labeled examples, (2) use t-SNE or UMAP visualization to identify unlabeled clusters in feature space, (3) calculate label density using k-nearest neighbors (minimum 3 labeled points within k=10 neighbors), (4) prioritize labeling for sparse regions until coverage threshold met

   index_gsn_yaml

9. Sn_3.3: Validate multi-label necessity using correlation analysis from scikit-multilearn documentation: (1) calculate Jaccard similarity between label pairs to detect redundancy (threshold <0.7), (2) measure information gain of each label using mutual information scores, (3) review datapoints with 4+ labels for over-specification, (4) maintain label co-occurrence matrix updated monthly to identify emerging redundancies

   index_gsn_yaml

10. Sn_3.4: Apply granularity optimization per "Label Granularity and Object Localization" (Beery et al., 2020): (1) define acceptable model performance metrics for the use case, (2) train baseline models at 2-3 different granularity levels, (3) measure performance vs annotation cost tradeoff, (4) select granularity level that meets performance requirements at lowest cost, (5) document decision in data specification

   index_gsn_yaml

