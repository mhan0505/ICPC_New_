import os
import glob

def create_empty_files(base_name, problem_letter, output_folder):
    os.makedirs(output_folder, exist_ok=True)

    for i in range(1, 6):
        filename = f"{base_name}_{problem_letter}_{i}.md"
        full_path = os.path.join(output_folder, filename)

        if not os.path.exists(full_path):
            with open(full_path, 'w', encoding='utf-8') as f_out:
                f_out.write("")
            print(f"Created: {full_path}")
        else:
            print(f"Skipped (already exists): {full_path}")


if __name__ == "__main__":
    root_output_folder = "_output_md"

    for subdir in os.listdir(root_output_folder):
        full_subdir_path = os.path.join(root_output_folder, subdir)
        if os.path.isdir(full_subdir_path):
            for filename in os.listdir(full_subdir_path):
                if filename.endswith('.md') and 'problem' in filename.lower():
                    base_filename = os.path.splitext(filename)[0]
                    print(f"Processing: {filename} in folder {subdir}")

                    # Xác định vị trí "problem"
                    problem_index = base_filename.lower().find('problem')
                    if problem_index != -1:
                        base_name = base_filename[:problem_index].rstrip('_')
                        problem_letter = base_filename[problem_index + len('problem'):].upper()
                    else:
                        base_name = base_filename
                        problem_letter = 'A'

                    # --- Tạo file ---
                    create_empty_files(base_name, problem_letter, full_subdir_path)

                    # # --- Xóa file ---
                    # for i in range(1, 6):
                    #     filename_to_delete = f"{base_name}_{problem_letter}_{i}.md"
                    #     full_path = os.path.join(full_subdir_path, filename_to_delete)
                    #     if os.path.exists(full_path):
                    #         os.remove(full_path)
                    #         print(f"Deleted: {full_path}")
