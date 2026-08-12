import re

def resume_keyword_scanner(input_file, output_file):
    keywords = ["Python", "Django", "Machine Learning"]
    keyword_counts = {key: 0 for key in keywords}

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()

        for keyword in keywords:
            matches = re.findall(rf'\b{re.escape(keyword)}\b', content, re.IGNORECASE)
            keyword_counts[keyword] = len(matches)

        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("Keyword Analysis Report\n")
            f.write("=======================\n")
            for keyword, count in keyword_counts.items():
                f.write(f"{keyword}: {count}\n")

        print(f"Scan completed. Results saved in '{output_file}'.")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' was not found.")

# Example usage:
# resume_keyword_scanner("resume.txt", "resume_scan_results.txt")
