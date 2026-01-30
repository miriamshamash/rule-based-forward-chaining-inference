# Rule-Based Reasoning & Forward Chaining Inference

# Overview
This project implements a rule-based reasoning system using forward chaining to determine whether a given query is logically entailed by a knowledge base. The knowledge base is represented as a set of facts and implication rules, and inference proceeds by iteratively applying rules whose premises are satisfied.

The implementation makes the mechanics of symbolic reasoning explicit. Rather than relying on a solver or external library, the system tracks inferred symbols, remaining rule premises, and an agenda of known facts to drive the inference process step by step.

# Potential Applications
Forward chaining systems are commonly used in expert systems, compliance engines, and decision-support tools where rules must be explicit and reasoning must be explainable. This type of reasoning is especially useful in domains where conclusions need to be traced back to specific facts and rules.

More broadly, the project demonstrates how symbolic reasoning can complement data-driven approaches, particularly in settings where transparency and interpretability are more important than probabilistic prediction.

# Key Concepts
- Rule-based knowledge representation  
- Forward chaining inference  
- Logical entailment  
- Agenda-based reasoning  
- Explainable decision processes  

# Repository Structure
```text
.
├── ForwardChainer.py
├── knowledge_bases/
│   ├── *.json
├── tests/
├── test.py
└── README.md
```

# How to run: 
```bash
Python ForwardChainer.py

