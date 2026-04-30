def calculator(expression: str):
    try:
        return str(eval(expression))
    except Exception as e:
        return f"error: {e}"

def search(query: str):
    return f"[搜索结果] {query} 的相关信息..."
