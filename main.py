from modules.audio_input import transcribe_speech
from modules.image_analysis import analyze_scene
from modules.chatgpt import get_chatgpt_response
from modules.tts import speak_text
from modules.navigation import get_navigation_instruction

def main_loop():
    print("👁️‍🗨️ 欢迎使用盲人语音辅助系统，按 Ctrl+C 退出。")

    while True:
        try:
            # Step 1: 语音识别
            user_text = transcribe_speech()
            if not user_text:
                speak_text("我没有听清楚，请再说一遍。")
                continue

            # Step 2: 判断是否需要图像识别或导航
            requires_vision = any(kw in user_text for kw in ["前面", "前方", "看一下", "这是什么"])
            requires_navigation = any(kw in user_text for kw in ["去", "导航", "带我去", "怎么走"])

            # Step 3: 如果需要视觉信息 → 获取视觉场景描述
            vision_context = None
            if requires_vision:
                speak_text("请稍等，我正在查看前方环境。")
                vision_context = analyze_scene()
                print = analyze_scene() 
            # Step 4: ChatGPT 回复
            reply = get_chatgpt_response(user_text, vision_context=vision_context)

            # Step 5: 若是导航请求 → 插入导航模块语音引导
            if requires_navigation:
                # 从ChatGPT回答中提取目的地（这里只做简化示例，可改为NER或ChatGPT提取）
                if "去" in user_text:
                    destination = user_text.split("去")[-1].strip("吗？。 ")
                else:
                    destination = "目的地"

                nav_info = get_navigation_instruction(destination)
                reply += f"\n\n📍导航提示：{nav_info}"

            # Step 6: 播报最终结果
            speak_text(reply)

        except KeyboardInterrupt:
            print("\n🛑 已退出语音循环。")
            break

        except Exception as e:
            print(f"❌ 系统错误：{e}")
            speak_text("发生了错误，请稍后重试。")

if __name__ == "__main__":
    main_loop()
#python3 main.py