import os
import re

root_dir = '/home/programmer/Desktop/agent/agent'
components = [
    '00_system', '01_entrypoints', '02_detection', '03_profiles',
    '04_workflows', '05_gates', '06_skills', '07_templates',
    '08_plan_output_contract', '09_state', '10_security', '11_rules',
    '12_checks', '13_examples', '14_known_issues'
]

# Regex to match paths that start with a component folder but are missing "agent/"
# It matches these paths when they are in backticks, parens, or at the start of a line/sentence.
# We avoid matching if they already have "agent/" or are absolute paths.
pattern = re.compile(r'(?<!agent/)\b(' + '|'.join(components) + r')/')

def fix_links(content):
    # This is a bit naive but should catch most cases like:
    # `04_workflows/01_intake.md`
    # (04_workflows/01_intake.md)
    # [link](04_workflows/01_intake.md)
    # - 04_workflows/01_intake.md
    return pattern.sub(r'agent/\1/', content)

for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith('.md'):
            file_path = os.path.join(root, file)
            with open(file_path, 'r') as f:
                content = f.read()
            
            new_content = fix_links(content)
            
            if new_content != content:
                with open(file_path, 'w') as f:
                    f.write(new_content)
                print(f"Fixed links in {file_path}")
