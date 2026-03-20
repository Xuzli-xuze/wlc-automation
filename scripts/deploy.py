from jinja2 import Template
import yaml
from netmiko import ConnectHandler

# ===== 1. 读取 YAML =====
with open(r"C:\Users\xuzli\OneDrive - Cisco\Desktop\PALY\wlc-automation\data\wlan.yaml") as f:
    data = yaml.safe_load(f)

# ===== 2. 读取模板 =====
with open(r"C:\Users\xuzli\OneDrive - Cisco\Desktop\PALY\wlc-automation\templates\wlan.j2") as f:
    template = Template(f.read())

# ===== 3. 渲染配置 =====
config = template.render(data)

print("=== 生成的配置 ===")
print(config)

# ===== 4. 保存配置（用于Git）=====
with open(r"C:\Users\xuzli\OneDrive - Cisco\Desktop\PALY\wlc-automation\configs\generated.txt", "w") as f:
    f.write(config)

# ===== 5. 连接 WLC =====
device = {
    "device_type": "cisco_ios",
    "host": "10.124.112.200",      # 改成你的WLC IP
    "username": "root",     # 改成你的账号
    "password": "C!sc0123",  # 改成你的密码
}

conn = ConnectHandler(**device)

# ===== 6. 下发配置 =====
output = conn.send_config_set(config.split("\n"))

print("=== 下发结果 ===")
print(output)

conn.disconnect()