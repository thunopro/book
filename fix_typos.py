import os
import re

files_to_check = []
for root, _, files in os.walk('/home/luongminhthu/Documents/code/book/chapters'):
    for file in files:
        if file.endswith('.tex'):
            files_to_check.append(os.path.join(root, file))

replacements = [
    # "lên" -> "nên"
    (r'\blên mình\b', 'nên mình'),
    (r'\blên mọi thứ\b', 'nên mọi thứ'),
    (r'\blên bảo mình\b', 'nên bảo mình'),
    (r'\blên chủ yếu\b', 'nên chủ yếu'),
    (r'\btrẻ con lên\b', 'trẻ con nên'),
    (r'\bhọc lên\b', 'học nên'),
    (r'\bgiáo viên lên\b', 'giáo viên nên'),
    (r'\bđã hình thành lên\b', 'đã hình thành nên'),
    (r'\bBạn lên xem\b', 'Bạn nên xem'),
    (r'\blên code càng ngắn\b', 'nên code càng ngắn'),
    # "nhưng" -> "những"
    (r'\bnhưng bài\b', 'những bài'),
    (r'\bnhưng thứ\b', 'những thứ'),
    (r'\bnhưng kinh nghiệm\b', 'những kinh nghiệm'),
    (r'\bnhưng thời điểm\b', 'những thời điểm'),
    (r'\bnhưng ngồi nhà\b', 'những ngôi nhà'),
    (r'\bnhưng hàng cây\b', 'những hàng cây'),
    (r'\bnhưng buổi chiều\b', 'những buổi chiều'),
    (r'\bnhưng kiến thức\b', 'những kiến thức'),
    (r'\bnhưng bài toán\b', 'những bài toán'),
    (r'\bnhưng kỷ niệm\b', 'những kỷ niệm'),
]

for file_path in files_to_check:
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = content
    for pattern, repl in replacements:
        new_content = re.sub(pattern, repl, new_content)
    
    if new_content != content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Fixed {file_path}")

print("Done")
