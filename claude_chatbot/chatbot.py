"""터미널에서 Claude와 대화하는 간단한 챗봇.

- 모델: Claude Opus 5.5 (claude-opus-5-5)
- 스트리밍 출력, 적응형(adaptive) 사고, 대화 기록 유지
- 안전 분류기가 응답을 거절하면 서버 측 fallback 모델이 이어서 답변

실행:
    pip install -r requirements.txt
    ant auth login        # 또는 export ANTHROPIC_API_KEY=...
    python chatbot.py
"""

import argparse

import anthropic

MODEL = "claude-opus-5-5"
SYSTEM_PROMPT = (
    "당신은 친절하고 정확한 AI 조수입니다. "
    "사용자가 쓴 언어로 답하고, 모르는 것은 모른다고 말하세요."
)


def chat_turn(client: anthropic.Anthropic, messages: list, effort: str) -> None:
    """한 번의 대화 턴: 응답을 스트리밍으로 출력하고 기록에 추가한다."""
    with client.beta.messages.stream(
        model=MODEL,
        max_tokens=64000,
        system=SYSTEM_PROMPT,
        messages=messages,
        thinking={"type": "adaptive"},
        output_config={"effort": effort},
        # 거절(refusal) 시 서버가 카테고리에 맞는 모델로 자동 재시도
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
    ) as stream:
        print("Claude> ", end="", flush=True)
        for text in stream.text_stream:
            print(text, end="", flush=True)
        final = stream.get_final_message()
    print()

    if final.stop_reason == "refusal":
        category = final.stop_details.category if final.stop_details else None
        print(f"[응답이 거절되었습니다: {category}]")
        messages.pop()  # 거절된 질문은 기록에서 뺀다
        return
    if final.stop_reason == "max_tokens":
        print("[응답이 길이 제한에서 잘렸습니다]")

    # 사고(thinking) 블록 등을 보존하려면 텍스트만이 아니라 content 전체를 넣어야 한다
    messages.append({"role": "assistant", "content": final.content})


def main() -> None:
    parser = argparse.ArgumentParser(description="Claude 터미널 챗봇")
    parser.add_argument(
        "--effort",
        choices=["low", "medium", "high", "xhigh", "max"],
        default="medium",
        help="생각의 깊이 (높을수록 느리고 비싸지만 어려운 문제에 강함)",
    )
    args = parser.parse_args()

    client = anthropic.Anthropic()
    messages: list = []
    print(f"{MODEL} 챗봇입니다. 종료하려면 'exit' 또는 Ctrl+C, 기록 초기화는 'reset'.")

    while True:
        try:
            user_input = input("\n나> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not user_input:
            continue
        if user_input.lower() in {"exit", "quit"}:
            break
        if user_input.lower() == "reset":
            messages.clear()
            print("[대화 기록을 지웠습니다]")
            continue

        messages.append({"role": "user", "content": user_input})
        try:
            chat_turn(client, messages, args.effort)
        except anthropic.AuthenticationError:
            print("\n[인증 실패: `ant auth login`을 실행하거나 ANTHROPIC_API_KEY를 설정하세요]")
            messages.pop()
        except anthropic.RateLimitError:
            print("\n[요청 한도 초과: 잠시 후 다시 시도하세요]")
            messages.pop()
        except anthropic.APIStatusError as e:
            print(f"\n[API 오류: {e.status_code} {e.message}]")
            messages.pop()
        except anthropic.APIConnectionError:
            print("\n[네트워크 오류: 인터넷 연결을 확인하세요]")
            messages.pop()


if __name__ == "__main__":
    main()
