from pathlib import Path
from rdflib import Graph, Namespace, RDF, RDFS
from owlrl import DeductiveClosure, RDFS_Semantics

# File location
file_path = Path(__file__).parent / "part4-rdfs-model.ttl"

# University namespace
UNI = Namespace("http://example.org/university#")

# Load RDF graph
graph = Graph()
graph.parse(file_path, format="turtle")

# Save original triples
original_triples = set(graph)

print("=" * 55)
print("PART 5 - RDFS REASONING AND KNOWLEDGE INFERENCE")
print("=" * 55)

print(f"\nOriginal RDF triples: {len(original_triples)}")

# Apply RDFS reasoning
DeductiveClosure(
    RDFS_Semantics,
    axiomatic_triples=False,
    datatype_axioms=False
).expand(graph)

print(f"Triples after RDFS reasoning: {len(graph)}")

# Identify newly inferred triples
new_triples = set(graph) - original_triples

print(f"New inferred triples: {len(new_triples)}")

# Check specific inferences
inferences = [
    (
        "Bardh is a Person",
        (UNI.Bardh, RDF.type, UNI.Person)
    ),
    (
        "Arta is a Person",
        (UNI.Arta, RDF.type, UNI.Person)
    ),
    (
        "ProfessorRamadan is a Person",
        (UNI.ProfessorRamadan, RDF.type, UNI.Person)
    ),
    (
        "ProfessorErmira is a Person",
        (UNI.ProfessorErmira, RDF.type, UNI.Person)
    )
]

print("\n" + "=" * 55)
print("INFERENCE RESULTS")
print("=" * 55)

for description, triple in inferences:
    if triple in new_triples:
        print(f"[INFERRED] {description}")
    elif triple in original_triples:
        print(f"[EXPLICIT] {description}")
    else:
        print(f"[NOT FOUND] {description}")

print("\n" + "=" * 55)
print("REASONING COMPLETED")
print("=" * 55)