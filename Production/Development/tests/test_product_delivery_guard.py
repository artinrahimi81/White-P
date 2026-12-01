import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.product_delivery_guard import validate_implementation_coverage, validate_document_consumers, validate_product_release_flow, validate_implementation_status_record

def node(task_id, deps=None, status="not_started"):
    return {"id": task_id, "depends_on": deps or [], "status": status}

class ImplementationContractTests(unittest.TestCase):
    def fixtures(self):
        catalog = {
            "WP-DOC-001": {"type": "implementation-input", "consumed_by_task_id": "WP-IMPL-001", "required_output": "Runtime interface contract"},
            "WP-IMPL-001": {"type": "implementation"},
        }
        graph = {"tasks": [node("WP-DOC-001"), node("WP-IMPL-001", ["WP-DOC-001"])]}
        manifest = {
            "implementation_tasks": [{
                "task_id": "WP-IMPL-001", "implementation_kind": "domain_service_or_module",
                "source_root": "Production/Development/product/src/example/wp-impl-001/",
                "test_root": "Production/Development/product/tests/example/wp-impl-001/",
                "contract_task_ids": ["WP-DOC-001"], "required_output_types": ["code", "test"],
                "required_verification_gates": ["static_analysis", "unit", "integration", "runtime"],
                "path_resolution": "Exact source and test files are declared before activation.",
                "completion_rule": "Source and tests must exist and pass.",
            }],
            "implementation_inputs": [{
                "task_id": "WP-DOC-001", "consumed_by_task_id": "WP-IMPL-001",
                "artifact_kind": "interface_or_api_contract", "required_output": "Runtime interface contract",
            }],
            "product_release_flow": {},
        }
        wbs = {"WP-DOC-001": {"type": "implementation-input", "parent_work_package": "WP-IMPL-001", "consumed_by_task_id": "WP-IMPL-001"}}
        return catalog, graph, manifest, wbs

    def test_valid_document_to_implementation_mapping(self):
        catalog, graph, manifest, wbs = self.fixtures()
        self.assertEqual(validate_implementation_coverage(manifest, catalog, graph), [])
        self.assertEqual(validate_document_consumers(manifest, catalog, graph, wbs), [])

    def test_every_implementation_task_requires_manifest_entry(self):
        catalog, graph, manifest, _ = self.fixtures()
        catalog["WP-IMPL-002"] = {"type": "implementation"}
        graph["tasks"].append(node("WP-IMPL-002"))
        self.assertTrue(any("coverage mismatch" in item for item in validate_implementation_coverage(manifest, catalog, graph)))

    def test_document_must_name_a_real_graph_consumer(self):
        catalog, graph, manifest, wbs = self.fixtures()
        graph["tasks"][1]["depends_on"] = []
        self.assertTrue(any("must directly depend" in item for item in validate_document_consumers(manifest, catalog, graph, wbs)))

    def test_implementation_task_requires_source_and_test_outputs_and_gates(self):
        _, _, manifest, _ = self.fixtures()
        contract = manifest["implementation_tasks"][0]
        record = {"task_definition": {
            "outputs": [{"output_type": "document", "expected_path": "Production/Development/product/src/example/wp-impl-001/contract.md"}],
            "required_verification_gates": [{"kind": "documentation"}],
        }}
        errors = validate_implementation_status_record("WP-IMPL-001", record, contract, "in_progress")
        self.assertTrue(any("missing code output" in item for item in errors))
        self.assertTrue(any("missing test output" in item for item in errors))
        self.assertTrue(any("missing verification gates" in item for item in errors))

    def test_product_release_flow_rejects_missing_two_host_dependency(self):
        catalog, graph, manifest, _ = self.fixtures()
        manifest["product_release_flow"] = {
            "technology_decision_task_id": "WP-ARCH-020", "ui_test_task_id": "WP-APP-026",
            "windows_build_task_id": "WP-APP-027", "install_launch_test_task_id": "WP-APP-028",
            "two_windows_host_test_task_id": "WP-NET-OPS-020", "end_to_end_acceptance_task_id": "WP-APP-029",
            "release_gate_task_id": "WP-APP-030",
            "required_dependency_ids": [{"task_id": "WP-APP-029", "dependencies": ["WP-NET-OPS-020"]}],
            "windows_ci": {"runner": "windows-latest", "workflow_path": ".github/workflows/windows-product.yml", "stack_rule": "Run only after technology approval."},
            "mandatory_end_to_end_scenarios": [{"id": "E2E-DISTRIBUTED-2PC", "distinct_windows_hosts_min": 2}],
        }
        catalog.update({
            "WP-ARCH-020":{"type":"architecture-decision"}, "WP-APP-026":{"type":"testing"},
            "WP-APP-027":{"type":"implementation"}, "WP-APP-028":{"type":"testing"},
            "WP-NET-OPS-020":{"type":"testing"}, "WP-APP-029":{"type":"integration"}, "WP-APP-030":{"type":"operations"},
        })
        for task_id in ["WP-ARCH-020","WP-APP-026","WP-APP-027","WP-APP-028","WP-NET-OPS-020","WP-APP-029","WP-APP-030"]:
            graph["tasks"].append(node(task_id))
        errors=validate_product_release_flow(manifest,catalog,graph)
        self.assertTrue(any("missing required product-delivery dependencies" in item for item in errors))

if __name__ == "__main__":
    unittest.main()
