memory_db = {}

def save_memory(pid,data):
    memory_db[pid] = data

def get_memory(pid):
    return memory_db.get(pid,"No history")