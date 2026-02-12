List of Evidence

1. Sn_1.1: Maintain a version-controlled label taxonomy document that includes formal definitions, inclusion criteria,
   exclusion criteria, and examples for each label (e.g., a labeling guide aligned with ISO/IEC 25012 Data Quality
   Model)

   index_gsn_yaml

2. Sn_1.2: Implement a mandatory labeling checklist and automated schema validation that rejects labels not defined in
   the taxonomy (e.g., JSON schema validation or database constraints)

   index_gsn_yaml

3. Sn_1.3: Apply double-labeling with adjudication, where at least two independent labelers annotate each datapoint and
   disagreements are resolved by a senior reviewer, following practices described in Google Data Labeling Guidelines

   index_gsn_yaml

4. Sn_2.1: Conduct periodic inter-annotator agreement analysis using metrics such as Cohen’s Kappa or Fleiss’ Kappa,
   with defined minimum acceptance thresholds (e.g., κ ≥ 0.8 as recommended in NLP annotation literature)

   index_gsn_yaml

5. Sn_2.2: Perform scheduled re-labeling audits on statistically significant samples and compare against historical
   labels, as recommended in data governance practices (e.g., DAMA-DMBOK)

   index_gsn_yaml

6. Sn_3.1: Enforce required-label rules at data ingestion using automated completeness checks (e.g., blocking ingestion
   if mandatory fields are null or missing)

   index_gsn_yaml

7. Sn_3.2: Define and enforce mutual exclusivity and dependency rules between labels in the labeling schema, documented
   and implemented via automated validation logic

   index_gsn_yaml

8. Sn_3.3: Perform a label sufficiency review during model design, documenting rationale for label granularity in a
   model card or dataset datasheet as described in “Datasheets for Datasets” (Gebru et al.)

   index_gsn_yaml

