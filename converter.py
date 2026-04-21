import os
import re
import glob
from pathlib import Path

def extract_docstring(lines, start_idx=0):
    """Extract module/function docstring from lines."""
    for i in range(start_idx, len(lines)):
        line = lines[i].strip()
        if line.startswith('"""') or line.startswith("'''"):
            quote = '"""' if line.startswith('"""') else "'''"
            if line.count(quote) >= 2 and len(line) > 6:
                # Single line docstring
                return line.replace(quote, '').strip(), i + 1
            else:
                # Multi-line docstring
                docstring_lines = [line.replace(quote, '').strip()]
                for j in range(i + 1, len(lines)):
                    if quote in lines[j]:
                        docstring_lines.append(lines[j].replace(quote, '').strip())
                        return '\n'.join(docstring_lines).strip(), j + 1
                    else:
                        docstring_lines.append(lines[j].strip())
    return None, start_idx

def parse_python_file(filepath):
    """Parse Python file and extract structure."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    lines = content.split('\n')
    
    # Extract module docstring
    module_docstring, idx = extract_docstring(lines, 0)
    
    # Collect all remaining code
    code = '\n'.join(lines[idx:]).strip()
    
    return module_docstring, code

def create_mdx_content(filename, module_docstring, code):
    """Create MDX formatted content."""
    title = Path(filename).stem
    title_formatted = title.replace('_', ' ').title()
    
    mdx_content = f"""# {title_formatted}

"""
    
    if module_docstring:
        mdx_content += f"""{module_docstring}

## Code

"""
    else:
        mdx_content += f"""## Code

"""
    
    mdx_content += f"""```python
{code}
```

## Overview

This module contains the following Python code and utilities.

**File:** `{filename}`
"""
    
    return mdx_content

def convert_py_to_mdx(root_dir='.'):
    """Convert all .py files to .mdx files."""
    converted_count = 0
    failed_files = []
    
    # Find all Python files
    py_files = glob.glob(os.path.join(root_dir, '**/*.py'), recursive=True)
    
    for py_file in py_files:
        # Skip the converter script itself
        if 'converter.py' in py_file:
            continue
            
        try:
            print(f"Converting: {py_file}")
            
            # Parse Python file
            module_docstring, code = parse_python_file(py_file)
            
            # Create MDX content
            filename = os.path.basename(py_file)
            mdx_content = create_mdx_content(filename, module_docstring, code)
            
            # Create MDX file path (replace .py with .mdx)
            mdx_file = py_file.replace('.py', '.mdx')
            
            # Write MDX file
            os.makedirs(os.path.dirname(mdx_file), exist_ok=True)
            with open(mdx_file, 'w', encoding='utf-8') as f:
                f.write(mdx_content)
            
            # Delete original Python file
            os.remove(py_file)
            print(f"✓ Converted to: {mdx_file}")
            converted_count += 1
            
        except Exception as e:
            print(f"✗ Error converting {py_file}: {str(e)}")
            failed_files.append((py_file, str(e)))
    
    print(f"\n{'='*50}")
    print(f"Conversion Summary:")
    print(f"Files converted: {converted_count}")
    print(f"Files failed: {len(failed_files)}")
    
    if failed_files:
        print(f"\nFailed files:")
        for f, error in failed_files:
            print(f"  - {f}: {error}")

if __name__ == '__main__':
    root = r'f:\Python'
    convert_py_to_mdx(root)
