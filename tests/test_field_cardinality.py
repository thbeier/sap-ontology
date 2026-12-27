"""Every field is declared as holding one value or several (v0.9.0).

Several: sap:multiValued true in the schema. One: sh:maxCount 1 in a shape.
A missing maxCount alone is not a declaration, because it cannot be told apart
from a forgotten one.
"""
import json
import re

import pytest
from pyshacl import validate
from rdflib import Graph, Literal, Namespace, OWL, RDF

SAP = Namespace("https://thbeier.github.io/sap-ontology/vocab#")
SH = Namespace("http://www.w3.org/ns/shacl#")


def _local(iri) -> str:
    return str(iri).rsplit("#", 1)[1]


@pytest.fixture(scope="module")
def schema(schema_dir):
    g = Graph()
    for p in schema_dir.glob("*.jsonld"):
        g.parse(p, format="json-ld")
    return g


@pytest.fixture(scope="module")
def shapes(shapes_dir):
    g = Graph()
    for p in shapes_dir.glob("*.shacl.ttl"):
        g.parse(p, format="turtle")
    return g


@pytest.fixture(scope="module")
def fields(schema):
    return {_local(p) for p in schema.subjects(RDF.type, OWL.DatatypeProperty)}


@pytest.fixture(scope="module")
def several(schema):
    return {_local(p) for p in schema.subjects(SAP.multiValued, Literal(True))}


def _single(shapes, *, field_level):
    """Fields limited to one value, for every entry or only within a class shape."""
    out = set()
    for shape, prop in shapes.subject_objects(SH.property):
        if (shapes.value(prop, SH.maxCount) or Literal(9)).toPython() != 1:
            continue
        path = shapes.value(prop, SH.path)
        if (shape, SH.targetSubjectsOf, path) in shapes or not field_level:
            out.add(_local(path))
    return out


def test_every_field_is_declared(fields, several, shapes):
    undeclared = fields - several - _single(shapes, field_level=False)
    assert not undeclared, f"declare one or several: {sorted(undeclared)}"


def test_no_field_is_declared_both_ways(several, shapes):
    both = several & _single(shapes, field_level=True)
    assert not both, f"declared as one and as several: {sorted(both)}"


def test_shapes_and_examples_use_only_declared_fields(schema, fields, shapes, examples_dir):
    known = {_local(p) for p in schema.subjects(RDF.type, OWL.ObjectProperty)} | fields
    used = {_local(p) for p in shapes.objects(None, SH.path)}
    for f in examples_dir.rglob("*.jsonld"):
        used |= {_local(p) for p in Graph().parse(f, format="json-ld").predicates()
                 if str(p).startswith(str(SAP))}
    assert not used - known, f"used but not in the schema: {sorted(used - known)}"


def test_docs_page_agrees(fields, several, repo_root):
    several_part, one_part = (repo_root / "docs/fields.md").read_text(encoding="utf-8").split("## One value")
    listed = lambda text: set(re.findall(r"^\| `(\w+)` \|", text, re.M))  # noqa: E731
    assert listed(several_part) == several
    assert listed(one_part) <= fields - several


def _findings(shapes, **values):
    node = {"@id": "sap:x", **{f"sap:{k}": v for k, v in values.items()}}
    data = Graph().parse(data=json.dumps({"@context": {"sap": str(SAP)}, **node}), format="json-ld")
    _, report, _ = validate(data, shacl_graph=shapes)
    return {(_local(report.value(r, SH.resultPath)), _local(report.value(r, SH.resultSeverity)))
            for r in report.subjects(RDF.type, SH.ValidationResult)}


@pytest.mark.parametrize("values", [
    {"lookupLocation": ["EKPO: LOEKZ, ELIKZ", "T156", "/SCWM/ORDIM_O: TANUM", "I_PurchaseOrderAPI01"]},
    {"processVariant": ["101: receipt to stock", "standard: valuated receipt"]},
    {"authorizationCheck": ["M_MSEG_BWE", "F_BKPF_BUK"]},
    {"transactionCode": ["MIGO", "MB01"], "scope": ["company-code", "plant"]},
])
def test_valid_values_pass(shapes, values):
    assert not _findings(shapes, **values)


@pytest.mark.parametrize("field, value, severity", [
    ("lookupLocation", "EKPO: LOEKZ; ELIKZ", "Violation"),
    ("lookupLocation", "see the order item", "Violation"),
    ("processVariant", "101;102;103", "Violation"),
    ("processVariant", "101", "Violation"),
    ("authorizationCheck", "SAP_FI_TAX", "Violation"),
    ("authorizationCheck", "SAP_MM_PUR_BUYER", "Violation"),
    ("grantsAuthorizations", "SAP_FI_TAX", "Warning"),
    ("configurationTransaction", "SPRO", "Warning"),
    ("hasValue", "KRED;LIEF", "Warning"),
    ("vendor", ["SAP", "customer"], "Warning"),
])
def test_wrong_values_are_reported(shapes, field, value, severity):
    assert (field, severity) in _findings(shapes, **{field: value})
