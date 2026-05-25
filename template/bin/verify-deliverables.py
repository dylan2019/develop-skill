#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Verify Deliverables Script (AI CoDev Specification Validator)
Description: A zero-dependency script to check the integrity of deliverables.
Can be used as a Git pre-commit hook or CI lint check.
"""

import os
import sys
import re

def log_info(msg):
    print("[INFO] %s" % msg)

def log_error(msg):
    print("[ERROR] %s" % msg, file=sys.stderr)

def find_latest_deliverable_dir(base_dir):
    deliverables_path = os.path.join(base_dir, "ai_deliverables")
    if not os.path.isdir(deliverables_path):
        return None
    
    entries = []
    for name in os.listdir(deliverables_path):
        full_path = os.path.join(deliverables_path, name)
        if os.path.isdir(full_path):
            # Expecting format yyyyMMdd_HHmmss_task-slug
            if re.match(r"^\d{8}_\d{6}_", name):
                entries.append((name, full_path))
                
    if not entries:
        return None
        
    # Sort lexically (yyyyMMdd_HHmmss matches chronological order)
    entries.sort(key=lambda x: x[0], reverse=True)
    return entries[0][1]

def extract_yaml_codeblock(filepath, schema_marker):
    if not os.path.isfile(filepath):
        return None
        
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
        
    # Find markdown codeblocks with yaml
    pattern = r"```yaml\s*([\s\S]*?)```"
    matches = re.findall(pattern, content)
    for block in matches:
        if schema_marker in block or "tasks:" in block or "matrix:" in block:
            return block
    return None

def parse_simple_yaml(text):
    data = {}
    current_list_name = None
    current_list = []
    current_item = None
    
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
            
        # Match list start like "tasks:"
        if stripped.endswith(":") and not stripped.startswith("-"):
            name = stripped[:-1].strip()
            current_list_name = name
            current_list = []
            data[name] = current_list
            continue
            
        # Match list item starting with "- key: val" or "-"
        if stripped.startswith("-"):
            rest = stripped[1:].strip()
            current_item = {}
            if current_list_name:
                data[current_list_name].append(current_item)
            if rest:
                if ":" in rest:
                    parts = rest.split(":", 1)
                    k = parts[0].strip()
                    v = parts[1].strip()
                    if v.startswith("[") and v.endswith("]"):
                        v = [x.strip().strip("\"'") for x in v[1:-1].split(",") if x.strip()]
                    else:
                        v = v.strip("\"'")
                    current_item[k] = v
            continue
            
        # Match key-value pair within list item
        if ":" in stripped and current_item is not None:
            parts = stripped.split(":", 1)
            k = parts[0].strip()
            v = parts[1].strip()
            if v.startswith("[") and v.endswith("]"):
                v = [x.strip().strip("\"'") for x in v[1:-1].split(",") if x.strip()]
            else:
                v = v.strip("\"'")
            current_item[k] = v
            
    return data

def main():
    # Base directory is the workspace root (one level up from template/bin)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    workspace_root = os.path.abspath(os.path.join(script_dir, "..", ".."))
    
    # If called from a subdirectory or if bin/ is copied to root
    if not os.path.isdir(os.path.join(workspace_root, "ai_deliverables")):
        workspace_root = os.path.abspath(os.path.join(script_dir, ".."))
        if not os.path.isdir(os.path.join(workspace_root, "ai_deliverables")):
            workspace_root = os.getcwd()
            
    log_info("Scanning workspace root: %s" % workspace_root)
    latest_dir = find_latest_deliverable_dir(workspace_root)
    if not latest_dir:
        log_info("No deliverables folder under ai_deliverables/ found. Nothing to check.")
        sys.exit(0)
        
    log_info("Latest deliverable directory: %s" % os.path.basename(latest_dir))
    
    # Determine Mode (LITE vs STANDARD/ADVANCED)
    requirements_file = os.path.join(latest_dir, "00_requirements.md")
    is_lite_mode = not os.path.isfile(requirements_file)
    mode_str = "LITE" if is_lite_mode else "STANDARD/ADVANCED"
    log_info("Detected workflow mode: %s" % mode_str)
    
    # Check Required Files
    required_files = []
    if is_lite_mode:
        required_files = [
            "02_tasks.md",
            "03_plan.md",
            "04_test_cases.md",
            "traceability_matrix.md"
        ]
    else:
        required_files = [
            "00_requirements.md",
            "01_design.md",
            "02_tasks.md",
            "03_plan.md",
            "04_test_cases.md",
            "05_api_or_usage_doc.md",
            "traceability_matrix.md"
        ]
        
    missing_files = []
    for f in required_files:
        full_path = os.path.join(latest_dir, f)
        if not os.path.isfile(full_path):
            # If 05_api_or_usage_doc.md is missing in STANDARD/ADVANCED, check if config changes exist
            missing_files.append(f)
            
    if missing_files:
        log_error("Missing required deliverables for %s mode: %s" % (mode_str, ", ".join(missing_files)))
        sys.exit(1)
        
    log_info("All required files are present.")
    
    # Check Traceability YAML
    tasks_file = os.path.join(latest_dir, "02_tasks.md")
    trace_file = os.path.join(latest_dir, "traceability_matrix.md")
    
    tasks_block = extract_yaml_codeblock(tasks_file, "@code-dev-tasks-schema")
    trace_block = extract_yaml_codeblock(trace_file, "@code-dev-traceability-schema")
    
    if not tasks_block:
        log_info("No tasks YAML schema block found in 02_tasks.md. Skipping deep validation.")
        sys.exit(0)
    if not trace_block:
        log_info("No traceability YAML schema block found in traceability_matrix.md. Skipping deep validation.")
        sys.exit(0)
        
    # Parse YAMLs
    tasks_data = parse_simple_yaml(tasks_block)
    trace_data = parse_simple_yaml(trace_block)
    
    task_ids = set()
    for task in tasks_data.get("tasks", []):
        tid = task.get("id")
        if tid:
            task_ids.add(tid)
            
    log_info("Declared Tasks: %s" % ", ".join(sorted(list(task_ids))))
    
    # Verify Matrix vs Tasks
    errors = 0
    for record in trace_data.get("matrix", []):
        matrix_tasks = record.get("tasks", [])
        if isinstance(matrix_tasks, str):
            matrix_tasks = [matrix_tasks]
            
        for t in matrix_tasks:
            if t not in task_ids:
                log_error("Traceability Matrix references undeclared task ID: '%s'" % t)
                errors += 1
                
    if errors > 0:
        log_error("Validation failed with %d integration errors." % errors)
        sys.exit(1)
        
    log_info("Validation successful. All check gates passed.")
    sys.exit(0)

if __name__ == "__main__":
    main()
