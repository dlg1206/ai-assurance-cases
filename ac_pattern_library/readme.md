# Assurance Case Pattern Library

> Collection of Assurance Case Patterns and Example Instantiations from Literature.
> Cases have been manually converting into text GSN notation and left mostly unchanged. Placeholders have been
> normalized to '{{Placeholder_Name}}' for future work. For a unified list, see [index.md](index.md)

## Security

### [A Layered Argument Strategy for Software Security Case Development](http://ieeexplore.ieee.org/document/8109303/)

**Cases**

- [System Security Pattern](system_security_top_level/pattern.gsn.txt)
- [Software Security Pattern](software_security_top_level/pattern.gsn.txt)
    - [Instance](software_security_top_level/instance.gsn.txt) (Domain: IM software)
- [Software Related Threat Pattern](software_related_threat/pattern.gsn.txt)
- [Asset Spoofing Threat Pattern](asset_spoofing_threat/pattern.gsn.txt)

**Notes**

[System Security](system_security_top_level/pattern.gsn.txt) →
[Software Security](software_security_top_level/pattern.gsn.txt) →
[Software Related Threat](software_related_threat/pattern.gsn.txt)
patterns can be chained together

### [Formal model-based argument patterns for security cases](https://dl.acm.org/doi/10.1145/3628034.3628044)

**Cases**

- [Security Threat Identification Pattern](security_threat_identification/pattern.gsn.txt)
    - [Instance](security_threat_identification/instance.gsn.txt) (Domain: Drone with ACAS Xu)
- [Security Threat Protection Pattern](security_threat_protection/pattern.gsn.txt)
    - [Instance](security_threat_protection/instance.gsn.txt) (Domain: Drone with ACAS Xu)
- [Well-Defined Model Pattern](well_defined_model/pattern.gsn.txt)
    - [Instance](well_defined_model/instance.gsn.txt) (Domain: Drone with ACAS Xu)

**Notes**

Instances are for [Aircraft Collision Avoidance System (ACAS) Xu](https://ieeexplore.ieee.org/document/7778055) for
unmanned aircraft (ie drones)

### [A Security Argument Pattern for Medical Device Assurance Cases](https://ieeexplore.ieee.org/document/6983842)

**Cases**

- [Security Capability Pattern](security_capability/pattern.gsn.txt)
    - [Instance](security_capability/instance.gsn.txt) (Domain: Automatic Log Off capability)

### [A Security Property Decomposition Argument Pattern for Structured Assurance Case Models](https://dl.acm.org/doi/10.1145/3489449.3490001)

**Cases**

- [Security Property Decomposition Pattern](security_property_decomposition/pattern.gsn.txt)
  - [Instance](security_property_decomposition/instance.gsn.txt) (Domain: ISO/SAE DIS 21434: Road Vehicles Headlight
    System)

## [Arguing Security – Creating Security Assurance Cases](https://www.sei.cmu.edu/library/arguing-security-creating-security-assurance-cases/)

**Cases**

- [Security Pattern](simple_security/pattern.gsn.txt)
    - [Instance](simple_security/instance.gsn.txt) (Domain: Software Security)

## Safety

### [A Safety Case Pattern for Model-Based Development Approach](http://link.springer.com/10.1007/978-3-642-28891-3_14)

**Cases**

- [From-to Pattern](from_to/pattern.gsn.txt)
    - [Instance](from_to/instance.gsn.txt) (Domain: FDA GPCA Infusion Pump)

**Notes**

Introduces 'From-to Pattern'
for [FDA General Patient Controlled Analgesic (GPCA)](http://rtg.cis.upenn.edu/gip-UPenn/gip-docs/GPCA%20Pump%20Model.doc)
infusion pump

### [An Assurance Case Pattern for the Interpretability of Machine Learning in Safety-Critical Systems](https://link.springer.com/10.1007/978-3-030-55583-2_30)

**Cases**

- [Machine Learning Model Explainability Pattern](ml_model_explainabilty/pattern.gsn.txt)
    - [Instance](ml_model_explainabilty/instance.gsn.txt) (Domain: Retinal Scan)

**Notes**

Argues over interoperability of model and the correct context it operates in. Instance
uses [DeepMind](https://www.nature.com/articles/s41591-018-0107-6): a model to predict
retinal disease from scans of the eye

### [Automated Method for Assurance Case Construction from System Design Models](https://ieeexplore.ieee.org/document/9660735/)

**Cases**

- [As Low As Reasonably Practical (ALARP) - modified Pattern](alarp_modified/pattern.gsn.txt)
    - [Instance](alarp_modified/instance.gsn.txt) (Domain: UUV)
- [Runtime Safety Evaluation in Autonomous Systems (ReSonAte) Pattern](resonate/pattern.gsn.txt)
    - [Instance](resonate/instance.gsn.txt) (Domain: UUV)

**Notes**

Instances use an unmanned underwater vehicle (UUV) based
on [BlueROV2](https://bluerobotics.com/wp-content/uploads/2025/04/BROV2-DATASHEET.pdf).

ReSonAte can be used to argue safety for each hazard identified in ALRAP - modified

### [Safety-Assured Development of the GPCA Infusion Pump Software](https://dl.acm.org/doi/10.1145/3076125.3076130)

**Cases**

- [SPIRIT Pattern](spirit/pattern.gsn.txt)
    - [Instance](spirit/instance.gsn.txt) (Domain: FDA GPCA Pump Model)

**Notes**
SPIRIT is a system for safety case generation, the pattern is not named 'SPIRIT', just the pattern that is used in the
paper

For [FDA General Patient Controlled Analgesic (GPCA)](http://rtg.cis.upenn.edu/gip-UPenn/gip-docs/GPCA%20Pump%20Model.doc)

### [A Pattern for Arguing the Assurance of Machine Learning in Medical Diagnosis Systems](http://link.springer.com/10.1007/978-3-030-26601-1_12)

**Cases**

- [Machine Learning Model Performance Pattern](ml_model_performance/pattern.gsn.txt)
    - [Instance 1](ml_model_performance/instance_1.gsn.txt) (Domain: Segmentation Network)
    - [Instance 2](ml_model_performance/instance_2.gsn.txt) (Domain: Classification Network)
- [Machine Learning Model Confidence Pattern](ml_model_performance/pattern.gsn.txt)
- [Data Confidence Pattern](data_confidence/pattern.gsn.txt)

**Notes**

Performance is the model's ability to perform to an expected standard, confidence is the model has been reliably trained

Uses Assurance Claim Points (ACP) to argue confidence in claims. Optional but encouraged.

[Perspectives on Assurance Case Development for Retinal Disease Diagnosis Using Deep Learning](http://link.springer.com/10.1007/978-3-030-21642-9_46)
has more complete assurance cases the instances were derived from.

### [Automated Method for Assurance Case Construction from System Design Models](https://ieeexplore.ieee.org/document/9660735/)

**Cases**

- [safety2design Pattern](safety2design/pattern.gsn.txt)
    - [Instance](safety2design/instance.gsn.txt) (Domain: FDA GPCA Pump Model)

**Notes**

Generated custom hazards and system requirements
for [FDA General Patient Controlled Analgesic (GPCA)](http://rtg.cis.upenn.edu/gip-UPenn/gip-docs/GPCA%20Pump%20Model.doc),
does not appear to use
the [official safety requirements](https://rtg.cis.upenn.edu/gip-UPenn/gip-docs/Safety_Requirements_GPCA.doc)


### [Evolution of Formal Model-Based Assurance Cases for Autonomous Robots](http://link.springer.com/10.1007/978-3-030-30446-1_5)

**Cases**

- [Formal Method Assurance Case (FMAC) Pattern](fmac/pattern.gsn.txt)
- [Formal Method Assurance Case (FMAC) Extension Pattern](fmac_extension/pattern.gsn.txt)

