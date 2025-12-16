from tree_sitter import Language, Parser, Query, QueryCursor
import tree_sitter_c as tsc

# prep language
C_LANGUAGE = Language(tsc.language())
parser = Parser(C_LANGUAGE)

# load file
test_file_name = "test.c"
test_file = open(test_file_name, 'r')
test_file_contents = test_file.read()

# generate tree
tree = parser.parse(bytes(test_file_contents, 'utf8'))

# query and print
query = C_LANGUAGE.query("""
(if_statement
  condition: (_) @condition
  consequence: (_) @then
  alternative: (_) ? @else) @if
""")
query_cursor = QueryCursor(query)
captures = query_cursor.captures(tree.root_node)
for name, nodes in captures.items():
    for node in nodes:
        print(f"Capture {name}: {node.text.decode('utf8')}")
