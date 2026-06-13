"""第一次调用DeepSeek API"""
import os
from openai import OpenAI
from dotenv import load_dotenv

# 1.加载.env文件,把里面的key注入环境变量
load_dotenv()

# 2.创建客户端:
# 这里的api_key会自动从环境变量中读取
# base_url指向DeepSeek的服务器(这就是兼容OpenAI接口的含义,同一个SDK,换不同地址就能用不同模型)
client=OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

# 3.发起一次对话请求
response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role":"user", "content":"给我的猫起个名字"}
    ],
    temperature=1.5,
    max_tokens=20,
)

# 4.取出回复文本并打印
print(response.choices[0].message.content)

# 5.看看这次调用消耗了多少token
print("\n--- token usage ---")
print(f"输入:{response.usage.prompt_tokens}")
print(f"输出:{response.usage.completion_tokens}")
print(f"总计:{response.usage.total_tokens}")