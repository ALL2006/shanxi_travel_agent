import json
import os

def load_qa_data(file_path):
    """
    加载问答数据
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            print(f"成功加载 {len(data)} 条问答数据")
            return data
    except FileNotFoundError:
        print(f"数据文件 {file_path} 不存在")
        return []
    except json.JSONDecodeError as e:
        print(f"数据文件格式错误: {e}")
        return []

def save_qa_data(file_path, data):
    """
    保存问答数据
    """
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"成功保存 {len(data)} 条数据到 {file_path}")
        return True
    except Exception as e:
        print(f"保存数据失败: {e}")
        return False

def add_new_qa(file_path, question, answer, category="通用", difficulty="初级"):
    """
    添加新的问答对
    """
    data = load_qa_data(file_path)
    new_qa = {
        "question": question,
        "answer": answer,
        "category": category,
        "difficulty": difficulty
    }
    data.append(new_qa)
    return save_qa_data(file_path, data)

def get_categories(file_path):
    """
    获取所有分类
    """
    data = load_qa_data(file_path)
    categories = set(item.get('category', '未知') for item in data)
    return list(categories)