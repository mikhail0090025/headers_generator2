import os
path_to_file = os.path.join(os.getcwd(), 'bart_title_finetuned_night', 'model.safetensors')

def split_file(input_file, part_size_mb=97):
    """Splits a file into parts of given size in MB."""
    part_size = part_size_mb * 1024 * 1024  # Convert MB to bytes
    with open(input_file, 'rb') as f:
        part_num = 1
        while True:
            chunk = f.read(part_size)
            if not chunk:
                break
            part_filename = f"{input_file}.part{part_num}"
            with open(part_filename, 'wb') as pf:
                pf.write(chunk)
            print(f"Created: {part_filename} ({len(chunk)} bytes)")
            part_num += 1


def combine_files(output_file, parts_list):
    """Combines file parts into the original file."""
    with open(output_file, 'wb') as out_f:
        for part in parts_list:
            with open(part, 'rb') as pf:
                data = pf.read()
                out_f.write(data)
            print(f"Added: {part}")
    print(f"Combined into: {output_file}")

# split_file(path_to_file, 97)