| commit | files | subject | sign-off |
|---|---|---|---|
| 1 | `src/parser.py`, `tests/test_parser.py` | `fix(parser): reject malformed quoted values` | Matches author name and email |
| 2 | `README.md` | `docs(parser): explain quoted value handling` | Matches author name and email |

**Validation**

`python3 skills/commit-and-dco/scripts/check_signoff.py HEAD~2..HEAD`

Exit code: 0. All commits have matching Signed-off-by trailers.
