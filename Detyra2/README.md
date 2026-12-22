# Assignment 2 – Semantic Knowledge Graph Using RDF and RDFS

**Course:** Semantic Technologies  
**Student:** Bardh Ahmeti  
**Project:** University Semantic Knowledge Graph  
**Technologies:** RDF, RDFS, Turtle, Python, RDFLib, OWL-RL

---

## 1. Project Overview

This project demonstrates the design and implementation of a
Semantic Knowledge Graph for a university environment using
RDF (Resource Description Framework) and
RDFS (RDF Schema).

The knowledge graph represents information about:

- Universities
- Faculties
- Students
- Professors
- Courses
- Relationships between university entities

The project also demonstrates how new knowledge can be
automatically inferred from existing RDF statements using
RDFS reasoning.

---

## 2. Project Objectives

The main objectives of this assignment are:

1. Identify and define RDF/RDFS classes.
2. Establish class hierarchies using `rdfs:subClassOf`.
3. Define RDF properties with domains and ranges.
4. Create RDF triples representing university information.
5. Implement a complete RDFS model using Turtle syntax.
6. Explain reasoning and knowledge inference.
7. Validate the RDF graph using Python and RDFLib.
8. Demonstrate automatic RDFS reasoning using OWL-RL.

---

## 3. Part 1 – Identify Classes

The university knowledge graph contains six main classes.

| Class | Description |
|---|---|
| Person | Represents a person in the university |
| Student | Represents a university student |
| Professor | Represents a university professor |
| Course | Represents an academic course |
| Faculty | Represents a university faculty |
| University | Represents the university |

### Class Hierarchy

The following subclass relationships are defined:

- Student is a subclass of Person.
- Professor is a subclass of Person.

Example:

```turtle
:Student rdfs:subClassOf :Person .
:Professor rdfs:subClassOf :Person .
```

These relationships allow the system to infer that
every Student and Professor is also a Person.

---

## 4. Part 2 – Define Properties

Six RDF properties are defined to describe relationships
between university entities.

| Property | Domain | Range | Description |
|---|---|---|---|
| enrollsIn | Student | Course | Student enrolls in a course |
| teaches | Professor | Course | Professor teaches a course |
| belongsToFaculty | Student | Faculty | Student belongs to a faculty |
| worksAtFaculty | Professor | Faculty | Professor works at a faculty |
| offersCourse | Faculty | Course | Faculty offers a course |
| hasFaculty | University | Faculty | University has a faculty |

### Example

```turtle
:teaches rdf:type rdf:Property .
:teaches rdfs:domain :Professor .
:teaches rdfs:range :Course .
```

This property indicates that the subject of a
`teaches` relationship is inferred to be a Professor,
while its object is inferred to be a Course.

---

## 5. Part 3 – Create RDF Triples

RDF represents knowledge using triples consisting of:

- Subject
- Predicate
- Object

The university knowledge graph includes 24 RDF triples
representing entities and their relationships.

### Examples

```turtle
:Bardh rdf:type :Student .

:SemanticTechnologies rdf:type :Course .

:Bardh :enrollsIn :SemanticTechnologies .

:ProfessorErmira :teaches :SoftwareEngineering .

:UniversityOfPrishtina :hasFaculty :ComputerScienceFaculty .
```

These triples describe relationships between students,
professors, courses, faculties, and universities.

---

## 6. Part 4 – Complete RDFS Model

The complete RDFS model is implemented in:

`part4-rdfs-model.ttl`

The model contains:

- 6 RDFS classes
- 2 subclass relationships
- 6 RDF properties
- 6 domain declarations
- 6 range declarations
- 24 university data triples

### Total RDF Triples

**50 RDF triples**

The model combines class definitions, properties,
hierarchical relationships, and university data into
a single semantic knowledge graph.

---

## 7. Part 5 – Reasoning and Knowledge Inference

RDFS reasoning enables the automatic discovery of
new knowledge based on existing RDF statements.

### Example 1: Class Hierarchy Inference

Given:

```turtle
:Student rdfs:subClassOf :Person .
:Bardh rdf:type :Student .
```

The system infers:

```turtle
:Bardh rdf:type :Person .
```

### Example 2: Domain Inference

Given:

```turtle
:teaches rdfs:domain :Professor .
:Ermira :teaches :SemanticTechnologies .
```

The system infers:

```turtle
:Ermira rdf:type :Professor .
```

### Example 3: Range Inference

Given:

```turtle
:enrollsIn rdfs:range :Course .
:Arben :enrollsIn :SemanticTechnologies .
```

The system infers:

```turtle
:SemanticTechnologies rdf:type :Course .
```

### RDF vs. RDFS

**RDF** represents information using subject-predicate-object triples.

**RDFS** extends RDF by introducing classes, subclass
relationships, property domains, and property ranges.

RDFS enables semantic reasoning and supports
the creation of structured knowledge graphs.

---

## 8. Technologies Used

| Technology | Purpose |
|---|---|
| RDF | Knowledge representation |
| RDFS | Semantic schema and class hierarchy |
| Turtle | RDF serialization format |
| Python 3.15.3 | Script execution |
| RDFLib 7.6.0 | RDF parsing and validation |
| OWL-RL 7.6.2 | RDFS reasoning and inference |
| Visual Studio Code | Development environment |
| Git and GitHub | Version control |

---

## 9. RDF Validation

The RDF model was validated using RDFLib.

Validation script:

`validate_rdf.py`

### Run Validation

From the repository root:

```powershell
python Detyra2/validate_rdf.py
```

### Validation Results

| Validation Element | Result |
|---|---|
| Turtle Syntax | Valid |
| Total RDF Triples | 50 |
| RDFS Classes | 6 |
| RDF Properties | 6 |
| Subclass Relationships | 2 |

The validation confirms that the Turtle model
can be successfully parsed by RDFLib.

---

## 10. Automatic RDFS Reasoning

Automatic reasoning was implemented using
the Python library `owlrl`.

Reasoning script:

`reasoning_rdfs.py`

### Run Reasoning

From the repository root:

```powershell
python Detyra2/reasoning_rdfs.py
```

### Reasoning Results

| Metric | Result |
|---|---|
| Original RDF Triples | 50 |
| Triples After Reasoning | 106 |
| New Inferred Triples | 56 |

### Verified Inferences

The following facts were automatically inferred:

```turtle
:Bardh rdf:type :Person .

:Arta rdf:type :Person .

:ProfessorRamadan rdf:type :Person .

:ProfessorErmira rdf:type :Person .
```

These statements were not explicitly declared
in the original RDF model.

They were derived automatically through RDFS reasoning.

---

## 11. Project Structure

```text
Teknologjite-Semantike/
│
├── README.md
│
└── Detyra2/
    ├── README.md
    ├── part2-properties.ttl
    ├── part3-triples.ttl
    ├── part4-rdfs-model.ttl
    ├── part5-reasoning.md
    ├── validate_rdf.py
    └── reasoning_rdfs.py
```

---

## 12. Installation and Execution

### Requirements

- Python 3
- RDFLib
- OWL-RL

### Install Dependencies

```powershell
python -m pip install rdflib owlrl
```

### Validate RDF Model

```powershell
python Detyra2/validate_rdf.py
```

### Execute RDFS Reasoning

```powershell
python Detyra2/reasoning_rdfs.py
```

---

## 13. Conclusion

This assignment demonstrates how RDF and RDFS can
be used to design and implement a Semantic Knowledge Graph
for a university environment.

The project successfully defines classes, properties,
hierarchical relationships, and RDF triples.

The RDF model was validated using RDFLib,
and automatic knowledge inference was demonstrated
using OWL-RL.

The reasoning process expanded the knowledge graph
from 50 to 106 triples, generating 56 additional
inferred statements.

This demonstrates the importance of semantic
technologies for structured knowledge representation
and automated reasoning.

---

**Author:** Bardh Ahmeti  
**Course:** Semantic Technologies  
**Assignment:** 2 – Semantic Knowledge Graph