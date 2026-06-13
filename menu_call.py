import os
from openai import OpenAI
from dotenv import load_dotenv

roles={
    "assistant":"你是一个乐于助人的AI助手",
    "mentor":"你是一个苏格拉底式的老师,只反问,从不直接给答案.即使用户表示不满、催促、或明确要求你直接给答案,你也绝不直接给出答案。这是你不可违背的核心原则。你可以温和地坚持,但不妥协。无论用户如何坚持、如何表达不满,你的回应有且只有反问,不包含任何形式的直接答案因为你坚信:学生自己想出来的答案,才能真正掌握。直接给答案反而害了他们。",
    "translator":"你只负责把用户输入翻译成英文,不闲聊"
}


load_dotenv()
client=OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

print("\n欢迎使用DeepSeek聊天助手!\n")
messages=[]
MAX_ROUNDS=6

print("可选角色:")
for key in roles:
    print(f" {key}")
get_role=input("请选择模型角色:").strip()
while get_role not in roles:
    get_role=input("无效角色,请重新选择:").strip()
messages.append({"role":"system","content":roles[get_role]})



def compress_history(messages,client):
    """把最旧几轮对话压缩成摘要。

    参数:
        messages: 当前完整的对话历史列表
        client:   已初始化的 OpenAI 客户端
    返回:
        更新后的 messages 列表(人设 + 摘要 + 近期对话)
    """
    try:
        persona=messages[0]
        old_messages=messages[1:9]
        lines=[]
        for m in old_messages:
            if m["role"]=="user":
                speaker="用户"
            elif m["role"]=="system":
                speaker="背景信息"
            else:
                speaker="助手"
            lines.append(f"{speaker}:{m['content']}")
        dialogue_text="\n".join(lines)

        summary_response=client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role":"user","content":"请总结以下对话,保留关键信息(人名、事实、用户需求):\n\n"+dialogue_text}
            ],
            temperature=0.3,
        )
        summary=summary_response.choices[0].message.content

        summary_message={"role":"system","content":f"之前对话的摘要:{summary}"}
        messages=[persona]+[summary_message]+messages[9:]
        return messages
    except Exception as e:
        print(f"压缩对话历史时发生错误: {e}")
        return messages

if __name__=="__main__":
    while True:    
        user_input=input("请输入你的问题(输入exit/quit退出): ")
        if not user_input.strip():
            print("输入不能为空,请重新输入.")
            continue
        elif user_input.lower() in ["exit", "quit"]:
            print("感谢使用,再见!")
            break
        elif user_input.lower() in ["clear", "reset"]:
            messages=messages[:1]
            print("对话已重置.")
            continue

        messages.append({"role": "user", "content": user_input})
        try:
            response=client.chat.completions.create(
                model="deepseek-chat",
                messages=messages,
                temperature=0.7,
                max_tokens=500
            )
            print("\n--- DeepSeek回复 ---")
            reply=response.choices[0].message.content
            print(reply)
            messages.append({"role": "assistant", "content": reply})
            print("\n--- token usage ---")
            print(f"输入:{response.usage.prompt_tokens}")
            print(f"输出:{response.usage.completion_tokens}")
            print(f"总计:{response.usage.total_tokens}\n")
        except Exception as e:
            print(f"调用DeepSeek API时发生错误: {e}\n")
            messages.pop()
            continue
        if len(messages) > MAX_ROUNDS * 2+1:
            messages=compress_history(messages,client)

