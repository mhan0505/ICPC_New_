# ICPC Markdown Repository

📌 Đây là kho lưu trữ các đề thi ICPC (International Collegiate Programming Contest) được chuyển sang định dạng Markdown.

## 📚 Danh sách đề thi
2018 -> 2024
## promt cho đề mới
```📜 Workspace Strict Rules for Contest Problems

1. Workspace Organization
Each contest folder contains multiple problems labeled A, B, C, …

Each problem folder contains 5 subproblems, named Subproblem_1 to Subproblem_5.

File structure (strict):
_output_md/Subproblem_X.md → algorithm description (Markdown)

Py_solution/Subproblem_X.md → Python implementation at markdown format

⚠️ Do not create new files. Only overwrite the empty ones already provided.

1. Output Requirements
2.1 For _output_md/Subproblem_X.md
Each file must contain a complete but simplified algorithm for solving a necessary part of the original contest problem.

Format (strict):

markdown
Sao chép
Chỉnh sửa

⚠️ Additional Guidance for More Challenging Subproblems:

Enhanced Guidance for Harder Subproblems

- **Edge & Stress Cases**
    - Empty inputs, missing types, or types appearing non-contiguously.
    - Large inputs: n ~ 10^5–10^6 → buộc O(n) solution.
    - Segments can be extremely long or alternating frequently to test efficiency.
- **Optional Constraints / Twists**
    - **Max elements per operation:** e.g., each click can process at most X videos of the same type.
    - **Type dependencies:** e.g., type B can only be watched after type A has been fully processed.
    - **Weighted costs:** different types may have different “click costs” → selecting processing order affects total clicks.
    - **Minimization variant:** instead of just counting segments, ask for **minimum total clicks under above constraints**.
- **AI Prompting Notes**
    - Encourage AI to generate **examples illustrating twists**, including edge cases.
    - Still keep each subproblem **self-contained** and aligned with strict file/input/output structure.
    - The goal: **linear scan or greedy is often enough**, but participants must reason carefully about **constraints + order**.

# Subproblem X: [Brief Title Reflecting the Algorithm]

## Algorithm Name

[Concise, clear name]

## Description

A simplified but self-contained version of the algorithm.

This algorithm is not the full contest solution, but a necessary building block.

## Why This Subproblem is Essential

- Explain why this subproblem is needed in the full problem.
- Show how solving it contributes to the overall contest solution.

## Input

- Describe the expected input format clearly.
- Must align with contest-style input (stdin).

## Output

- Describe the output format clearly.
- Must align with contest-style output.

## Steps

Step-by-step breakdown of the algorithm. Use bullet points.

## Example

Provide 5-6 visible example test cases, and optionally 2- hidden test cases.

Format **as a 2-column table**, one column for Input, one column for Output:

| Input | Output |
| --- | --- |
| <example input 1> | <example output 1> |
| <example input 2> | <example output 2> |
| ... | ... |

### Hidden test case(s) (also in table)

| Input | Output |
| --- | --- |
| <hidden input 1> | <hidden output 1> |
| <hidden input 2> | <hidden output 2> |

# Subproblem X: [Same title as in _output_md in Py_solution]

# Algorithm: [Algorithm Name]

```python
def solve():
"""
Implements the algorithm described in _output_md/Subproblem_X.md.
Reads from standard input, writes to standard output.
"""
import sys
input_data = sys.stdin.read().strip().split()
# parse input
# implement algorithm
# print result
...

if **name** == "**main**":
solve()
```

Requirements:

Always read input from stdin (never hardcode).

Example input/output can be included as commented test cases with markdown form.

Keep the code concise but correct.

1. Strict Rules
Do not invent extra files. Only use _output_md/Subproblem_X.md and Py_solution/Subproblem_X.py.

The title and algorithm name must exactly match between .md and .py.

Each subproblem must be necessary for the full contest solution (no toy examples unrelated to the problem).

Apply these rules recursively for all contests and all problems in the workspace.

Skip any files not matching the given structure.```

## 🛠️ Mục tiêu
- Chuyển đổi các đề thi lập trình thành định dạng dễ đọc, dễ tra cứu.
- Dùng Markdown để hỗ trợ hiển thị công thức, code, bảng biểu.

## 🙌 Đóng góp
Nếu bạn muốn thêm đề thi mới, hãy:
1. Tạo branch mới: `feature/add-[contest-name]`

2. Thêm file `.md`
2.1 Tạo file `Subproblem_X.md` trong thư mục `_output_md`
2.2 Tạo file `Subproblem_X.md` (đáp án python) trong thư mục `Py_solution`

3. Tạo Pull Request

---
🚀 Được tạo bởi @mhan0505