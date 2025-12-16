import os
import random
from tree_sitter import Language, Parser
import tree_sitter_c as tsc

# --- CONFIGURATION ---
C_DIR = '/mnt/fast/keeganih/code/llm_stack_trace_parsing/mutation/target_libraries/hdf5/src'  # Directory containing .c files

# Comparison operators to search for and replace
COMPARISON_OPS = ['==', '!=', '<', '>', '<=', '>=']

# --- SETUP TREE-SITTER ---
C_LANGUAGE = Language(tsc.language())
parser = Parser(C_LANGUAGE)

def get_c_files(directory):
    return [
        os.path.join(directory, f)
        for f in os.listdir(directory)
        if f.endswith(".c")
    ]

def get_source_bytes(path):
    with open(path, "rb") as f:
        return f.read()

def is_comparison(node):
    """Return the comparison operator if this is a comparison expression."""
    if node.type != "binary_expression":
        return None

    # operator is always the middle child
    if len(node.children) != 3:
        return None

    op_node = node.children[1]
    op_text = op_node.text.decode()

    return op_text if op_text in COMPARISON_OPS else None

def find_comparison_conditions(node, source, results):
    """Find comparison expressions inside if-statement conditions."""
    if node.type == "if_statement":
        cond = node.child_by_field_name("condition")
        if cond:
            lookup_comparisons(cond, source, results)

    for c in node.children:
        find_comparison_conditions(c, source, results)

def lookup_comparisons(node, source, results):
    """Recursively scan inside the condition expression for comparison ops."""
    op = is_comparison(node)
    if op:
        text = source[node.start_byte:node.end_byte].decode()
        results.append((node, op, text))
        return

    for c in node.children:
        lookup_comparisons(c, source, results)

# ----------------------------------------
# MAIN
# ----------------------------------------
files = get_c_files(C_DIR)
if not files:
    print("No .c files found")
    exit(1)

file_path = random.choice(files)
source = get_source_bytes(file_path)
tree = parser.parse(source)

comparisons = []
find_comparison_conditions(tree.root_node, source, comparisons)

if not comparisons:
    print("No comparison operators found in if conditions")
    exit(0)

# Choose a comparison to mutate
node, old_op, old_expr = random.choice(comparisons)
new_op = random.choice([op for op in COMPARISON_OPS if op != old_op])
new_expr = old_expr.replace(old_op, new_op, 1)

# Apply patch
new_source = (
    source[:node.start_byte] +
    new_expr.encode() +
    source[node.end_byte:]
)

with open(file_path, "wb") as f:
    f.write(new_source)

print(f"Modified {file_path}")
print(f"  {old_expr}  →  {new_expr}")
