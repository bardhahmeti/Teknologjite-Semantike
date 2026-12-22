# Part 5 – Reasoning and Knowledge Inference

## 1. Class Hierarchy

Given:

```turtle
:Student rdfs:subClassOf :Person .
:Arben rdf:type :Student .
```

Inference:

```turtle
:Arben rdf:type :Person .
```

Explanation:

Since Student is a subclass of Person, every instance of Student
is also an instance of Person.

Therefore, Arben is both a Student and a Person.

---

## 2. Domain Inference

Given:

```turtle
:teaches rdfs:domain :Professor .
:Ermira :teaches :SemanticTechnologies .
```

Inference:

```turtle
:Ermira rdf:type :Professor .
```

Explanation:

The domain of the property teaches is Professor.

Therefore, if Ermira teaches SemanticTechnologies,
RDFS infers that Ermira is an instance of Professor.

---

## 3. Range Inference

Given:

```turtle
:enrollsIn rdfs:range :Course .
:Arben :enrollsIn :SemanticTechnologies .
```

Inference:

```turtle
:SemanticTechnologies rdf:type :Course .
```

Explanation:

The range of enrollsIn is Course.

Therefore, SemanticTechnologies is inferred to be
an instance of Course.

---

## 4. Additional RDFS Inferences

### Example 1: Student belongs to Faculty

Given:

```turtle
:belongsToFaculty rdfs:domain :Student .
:Bardh :belongsToFaculty :ComputerScienceFaculty .
```

Inference:

```turtle
:Bardh rdf:type :Student .
```

Explanation:

Because belongsToFaculty has Student as its domain,
Bardh can be inferred to be a Student.

### Example 2: University has Faculty

Given:

```turtle
:hasFaculty rdfs:range :Faculty .
:UniversityOfPrishtina :hasFaculty :EconomicsFaculty .
```

Inference:

```turtle
:EconomicsFaculty rdf:type :Faculty .
```

Explanation:

Because hasFaculty has Faculty as its range,
EconomicsFaculty can be inferred to be a Faculty.

---

## 5. RDF vs. RDFS

### RDF (Resource Description Framework)

RDF is a standard used to represent information
as triples:

- Subject
- Predicate
- Object

Example:

```turtle
:Bardh :enrollsIn :SemanticTechnologies .
```

This triple represents the relationship between
a student and a course.

### RDFS (RDF Schema)

RDFS extends RDF by providing vocabulary for:

- Classes
- Subclasses
- Properties
- Domain
- Range

Example:

```turtle
:Student rdfs:subClassOf :Person .
```

RDFS allows us to infer new knowledge from
existing information.

### Why is RDFS important?

RDFS is important because it:

1. Organizes information into classes and hierarchies.
2. Defines relationships between resources.
3. Supports automatic knowledge inference.
4. Makes semantic data easier to understand and reuse.
5. Provides a structured model for Semantic Knowledge Graphs.

---

## Conclusion

RDF represents facts using triples, while RDFS adds
semantic meaning through classes, properties,
and hierarchical relationships.

Together, RDF and RDFS enable the creation of
structured Semantic Knowledge Graphs and support
reasoning to derive new knowledge.