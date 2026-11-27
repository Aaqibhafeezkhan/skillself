git status --short:
 M src/parser.py
 M tests/test_parser.py
 M README.md
 M docs/cli.md

Changed behavior:
- Parser now rejects unclosed quoted strings.
- Existing valid quoted values retain whitespace inside quotes.
- Empty values remain accepted when the flag permits them.
- CLI reports the source line for parse errors.
- Tests cover valid quoted values and malformed input.

Author:
Aaqibhafeez Khan

githubaaqibhafeezkhan@gmail.com

Maximum commits: 2
Revision range: HEAD~2..HEAD
Conventional scopes: parser, docs
Preserve all existing file content outside the requested changes.
Run the repository test command before committing.
Each commit must carry an author-matching Signed-off-by trailer.
