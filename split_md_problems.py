import os
import re

input_folder = "."  # current directory
output_folder = "./_output_md"  # output folder

os.makedirs(output_folder, exist_ok=True)

def split_problems(file_path):
    with open(file_path, 'r', encoding='utf-8-sig') as f:
        content = f.read()

    # Tìm tất cả vị trí xuất hiện của "Problem [A-Z]"
    problem_positions = []
    for match in re.finditer(r'^Problem [A-Z].*', content, flags=re.MULTILINE):
        problem_letter = re.match(r'^Problem ([A-Z]).*', match.group()).group(1)
        problem_positions.append((match.start(), problem_letter))
    
    if len(problem_positions) == 0:
        print(f"No problems found in: {file_path}")
        return

    # Nhóm theo chữ cái, chỉ lấy lần xuất hiện đầu tiên của mỗi chữ cái
    seen_letters = set()
    unique_problems = []
    for pos, letter in problem_positions:
        if letter not in seen_letters:
            unique_problems.append((pos, letter))
            seen_letters.add(letter)
    
    if len(unique_problems) <= 1:
        print(f"No multiple problems found in: {file_path}")
        return

    base_name = os.path.splitext(os.path.basename(file_path))[0]
    file_output_folder = os.path.join(output_folder, base_name)
    os.makedirs(file_output_folder, exist_ok=True)  

    # Tách nội dung cho từng problem
    for i, (start_pos, letter) in enumerate(unique_problems):
        if i < len(unique_problems) - 1:
            end_pos = unique_problems[i + 1][0]
            prob_content = content[start_pos:end_pos]
        else:
            prob_content = content[start_pos:]
        
        # Tạo file problem chính với links
        filename = f"{base_name}_problem{letter}.md"
        out_path = os.path.join(file_output_folder, filename)
        
        # Tạo nội dung với links đến 5 file con
        links_content = "# Link to Subproblems\n"
        for j in range(1, 6):
            subproblem_name = f"{base_name}_{letter}_{j}"
            links_content += f"- [[{subproblem_name}]]\n"
        links_content += "#\n"
        
        # Ghi file problem chính
        with open(out_path, 'w', encoding='utf-8') as f_out:
            f_out.write(links_content + prob_content.strip())

        print(f"Created: {os.path.join(base_name, filename)}")
        



# Scan all .md files in the directory
for fname in os.listdir(input_folder):
    if fname.lower().endswith(".md"):
        full_path = os.path.join(input_folder, fname)
        print(f"Processing: {fname}")
        split_problems(full_path)