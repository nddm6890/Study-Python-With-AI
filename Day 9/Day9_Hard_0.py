def khoi_tao_config(server_name, prefix="!", anti_spam=True, max_warnings=3):
    return {
    "Server": server_name,
    "Prefix": prefix,
    "Anti-Spam": anti_spam,
    "Max-Warnings": max_warnings
}
config1 = khoi_tao_config("Server Mien Phi")
config2 = khoi_tao_config("Server Gaming", prefix="/", max_warnings=5)
config3 = khoi_tao_config("Server Chill", anti_spam=False)
for i in range(3):
    print(f"--- Cấu hình Server {i+1} ---")
    if i == 0:
        print(config1)
    elif i == 1:
        print(config2)
    else:
        print(config3)

