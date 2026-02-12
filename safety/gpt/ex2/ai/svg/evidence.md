List of Evidence

1. Sn_1.1: Partition the full dataset using a deterministic process into 70% training, 15% validation, and 15% test
   sets, as recommended in standard ML practice (e.g., Google Machine Learning Engineering Best Practices)

   index_gsn_yaml

2. Sn_1.2: Configure the training pipeline so that optimizer steps are executed exclusively on the training dataset,
   enforced by separate data loaders for each dataset split as documented in PyTorch and TensorFlow training guides

   index_gsn_yaml

3. Sn_1.3: Restrict validation dataset usage to metric calculation and hyperparameter selection only, with no gradient
   updates, following validation workflows described in TensorFlow Model Evaluation documentation

   index_gsn_yaml

4. Sn_1.4: Enforce access controls so the test dataset is read-only and evaluated only once after model selection is
   complete, consistent with ISO/IEC 23894 guidance on AI system evaluation

   index_gsn_yaml

5. Sn_2.1: Select training algorithms that are documented in peer-reviewed literature or widely adopted frameworks (
   e.g., stochastic gradient descent as implemented in PyTorch or TensorFlow), and reference the corresponding framework
   documentation

   index_gsn_yaml

6. Sn_2.2: Apply early stopping based on validation metrics with a predefined patience value, as described in Keras
   EarlyStopping documentation, and terminate training once metrics meet or exceed the defined thresholds without
   degradation

   index_gsn_yaml

