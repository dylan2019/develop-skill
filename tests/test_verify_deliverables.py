import unittest
import os
import sys
import shutil
import tempfile
import importlib.util

# Dynamically import verify-deliverables.py which has a hyphen in the filename
test_dir = os.path.dirname(os.path.abspath(__file__))
script_path = os.path.abspath(os.path.join(test_dir, "..", "template", "bin", "verify-deliverables.py"))

spec = importlib.util.spec_from_file_location("verify_deliverables", script_path)
vd = importlib.util.module_from_spec(spec)
sys.modules["verify_deliverables"] = vd
spec.loader.exec_module(vd)


class TestVerifyDeliverables(unittest.TestCase):

    def setUp(self):
        # Create a temporary directory for file-based tests
        self.temp_dir = tempfile.mkdtemp()

    def tearDown(self):
        # Clean up temporary directory
        shutil.rmtree(self.temp_dir)

    def test_parse_simple_yaml_basic(self):
        yaml_text = """
tasks:
  - id: TASK-001
    name: First Task
    depends_on: []
  - id: TASK-002
    name: Second Task
    depends_on: ["TASK-001"]
"""
        parsed = vd.parse_simple_yaml(yaml_text)
        self.assertIn("tasks", parsed)
        self.assertEqual(len(parsed["tasks"]), 2)
        
        self.assertEqual(parsed["tasks"][0]["id"], "TASK-001")
        self.assertEqual(parsed["tasks"][0]["name"], "First Task")
        
        self.assertEqual(parsed["tasks"][1]["id"], "TASK-002")
        self.assertEqual(parsed["tasks"][1]["name"], "Second Task")
        self.assertEqual(parsed["tasks"][1]["depends_on"], ["TASK-001"])

    def test_parse_simple_yaml_with_comments_and_empty_lines(self):
        yaml_text = """
# This is a comment
matrix:
  - requirement: REQ-001
    tasks: ["TASK-001", "TASK-002"]
  
  - requirement: REQ-002
    tasks: ["TASK-003"]
"""
        parsed = vd.parse_simple_yaml(yaml_text)
        self.assertIn("matrix", parsed)
        self.assertEqual(len(parsed["matrix"]), 2)
        self.assertEqual(parsed["matrix"][0]["requirement"], "REQ-001")
        self.assertEqual(parsed["matrix"][0]["tasks"], ["TASK-001", "TASK-002"])
        self.assertEqual(parsed["matrix"][1]["requirement"], "REQ-002")
        self.assertEqual(parsed["matrix"][1]["tasks"], ["TASK-003"])

    def test_extract_yaml_codeblock(self):
        dummy_md_content = """
# Requirements Documentation

Some text description here.

```yaml
schema: @some-other-schema
key: val
```

More markdown content.

```yaml
schema: @target-schema
tasks:
  - id: TASK-001
```

Closing text.
"""
        temp_file_path = os.path.join(self.temp_dir, "test.md")
        with open(temp_file_path, "w", encoding="utf-8") as f:
            f.write(dummy_md_content)

        # Extraction should find the target block containing @target-schema
        extracted = vd.extract_yaml_codeblock(temp_file_path, "@target-schema")
        self.assertIsNotNone(extracted)
        self.assertIn("schema: @target-schema", extracted)
        self.assertIn("TASK-001", extracted)

        # Extraction should return None for codeblock without target keys or schema_marker
        dummy_md_no_match = """
```yaml
different: block
without: target
```
"""
        temp_file_path_no_match = os.path.join(self.temp_dir, "no_match.md")
        with open(temp_file_path_no_match, "w", encoding="utf-8") as f:
            f.write(dummy_md_no_match)

        extracted_none = vd.extract_yaml_codeblock(temp_file_path_no_match, "@non-existent")
        self.assertIsNone(extracted_none)


    def test_find_latest_deliverable_dir(self):
        ai_deliv_path = os.path.join(self.temp_dir, "ai_deliverables")
        os.makedirs(ai_deliv_path)

        # Create dummy directories
        dir1 = os.path.join(ai_deliv_path, "20260525_100000_task1")
        dir2 = os.path.join(ai_deliv_path, "20260525_120000_task2")
        dir3 = os.path.join(ai_deliv_path, "invalid_name_format")
        
        os.makedirs(dir1)
        os.makedirs(dir2)
        os.makedirs(dir3)

        # Should match lexicographically / chronologically newest folder starting with pattern
        latest = vd.find_latest_deliverable_dir(self.temp_dir)
        self.assertEqual(latest, os.path.abspath(dir2))

    def test_find_latest_deliverable_dir_empty(self):
        # Empty folder or directory without matching folders
        latest = vd.find_latest_deliverable_dir(self.temp_dir)
        self.assertIsNone(latest)


if __name__ == "__main__":
    unittest.main()
