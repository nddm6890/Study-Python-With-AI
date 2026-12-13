
def taoboloc(server_id, tucamdefault=None, baton = True):
    he_thong = ["scam", "link_ban", "hack"]
    if tucamdefault is None:
        tucamdefault = he_thong
        return {
            "Server ID": server_id, 
            "Từ Cấm": tucamdefault,
            "Trạng Thái": baton
        }
    else:
        tong_hop = he_thong + tucamdefault
        return {
            "Server ID": server_id, 
            "Từ Cấm": tong_hop,
            "Trạng Thái": baton
        }
print(f"--- CẤU HÌNH BỘ LỌC SERVER 1101 ---")
print(taoboloc(1101))
print("")
print(f"--- CẤU HÌNH BỘ LỌC SERVER 1102 ---")
print(taoboloc(1102, tucamdefault=["chui_the", "toxic"]))
print("")
print(f"--- CẤU HÌNH BỘ LỌC SERVER 1103 ---")
print(taoboloc(1103, baton=False))