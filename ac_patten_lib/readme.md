# Assurance Case Pattern Library

> Collection of Assurance Case Patterns and Example Instantiations from Literature.
> Cases have been manually converting into text GSN notation and left mostly unchanged. Placeholders have been
> normalized to '{{Placeholder_Name}}' for future work

## Security

### [A Layered Argument Strategy for Software Security Case Development](http://ieeexplore.ieee.org/document/8109303/)

**Cases**

- [System Security Pattern](system_security_top_level/pattern.gsn.txt)
- [Software Security Pattern](software_security_top_level/pattern.gsn.txt)
    - [Instance](software_security_top_level/instance.gsn.txt)
- [Software Related Threat Pattern](software_related_threat/pattern.gsn.txt)
- [Asset Spoofing Threat Pattern](asset_spoofing_threat/pattern.gsn.txt)

**Notes**
[System Security](system_security_top_level/pattern.gsn.txt) →
[Software Security](software_security_top_level/pattern.gsn.txt) →
[Software Related Threat](software_related_threat/pattern.gsn.txt)
patterns can be chained together

## Safety

### [A Safety Case Pattern for Model-Based Development Approach](http://link.springer.com/10.1007/978-3-642-28891-3_14)

**Cases**

- [From-to](from_to/pattern.gsn.txt)
    - [Instance](from_to/instance.gsn.txt)

**Notes**
Introduces 'From-to Pattern'
for [General Patient Controlled Analgesic (PCA)](http://crisys.cs.umn.edu/downloads/gpca/SystemRequirements.pdf)
infusion pump