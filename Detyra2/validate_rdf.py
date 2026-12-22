from pathlib import Path
from rdflib import Graph, RDF, RDFS, URIRef

# Path to the Turtle file
file_path = Path(__file__).parent / "part4-rdfs-model.ttl"

# Create RDF graph
graph = Graph()

try:
    # Parse Turtle file
    graph.parse(file_path, format="turtle")

    print("=" * 50)
    print("RDF/RDFS VALIDATION RESULTS")
    print("=" * 50)

    print("\nSUCCESS: Turtle syntax is valid!")

    # Count RDF triples
    print(f"\nTotal RDF triples: {len(graph)}")

    # Find RDFS classes
    classes = list(graph.subjects(RDF.type, RDFS.Class))

    print(f"\nTotal RDFS classes: {len(classes)}")

    for rdf_class in classes:
        print(f" - {rdf_class.split('#')[-1]}")

    # Find RDF properties
    properties = list(graph.subjects(RDF.type, RDF.Property))

    print(f"\nTotal RDF properties: {len(properties)}")

    for prop in properties:
        print(f" - {prop.split('#')[-1]}")

    # Find subclass relationships
    subclasses = list(graph.triples((None, RDFS.subClassOf, None)))

    print(f"\nSubclass relationships: {len(subclasses)}")

    for subclass, predicate, superclass in subclasses:
        print(
            f" - {subclass.split('#')[-1]} "
            f"is subclass of {superclass.split('#')[-1]}"
        )

    print("\n" + "=" * 50)
    print("VALIDATION COMPLETED SUCCESSFULLY")
    print("=" * 50)

except Exception as error:
    print("\nERROR: RDF validation failed!")
    print(error)