def compare_files(file1, file2):
    with open(file1, 'r', encoding='utf-8') as f1:
        content1 = f1.readlines()
    
    with open(file2, 'r', encoding='utf-8') as f2:
        content2 = f2.readlines()
    
    print(f"比较文件: {file1} 和 {file2}")
    print("=" * 50)
    
    max_lines = max(len(content1), len(content2))
    for i in range(max_lines):
        line1 = content1[i].strip() if i < len(content1) else ''
        line2 = content2[i].strip() if i < len(content2) else ''
        
        if line1 != line2:
            print(f"第{i+1}行:")
            print(f"  {file1}: {line1}")
            print(f"  {file2}: {line2}")
            print()
    
    print("比较完成。")

if __name__ == "__main__":
    file1 = "d:\\python\\myblog\\myblog\\settings.py"
    file2 = "d:\\python\\myblog\\myblog\\new_settings.py"
    compare_files(file1, file2)