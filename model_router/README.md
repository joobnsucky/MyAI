# Claude 모델 자동 선택 라우터

명령(질문)을 입력하면 난이도를 판단해서 알맞은 Claude 모델을 자동으로 골라 실행합니다.
쉬운 일은 빠르고 저렴한 모델로, 어려운 일은 강한 모델로 보내 속도와 비용을 아낍니다.

## 동작 방식

1. **Claude Haiku 5.5**가 명령을 읽고 난이도(`simple` / `standard` / `complex`)와 effort를 판단합니다.
2. 등급에 맞는 모델로 답변을 생성합니다.

| 등급 | 모델 | 예시 | 가격 (입력/출력, 100만 토큰당) |
|---|---|---|---|
| simple | `claude-haiku-5-5` | 인사, 짧은 사실 질문, 번역 | $0.10 / $0.50 |
| standard | `claude-sonnet-5-5` | 코드 작성, 글쓰기, 설명 | $2 / $10 |
| complex | `claude-opus-5-5` | 어려운 추론, 설계, 증명 | $4 / $20 |

분류가 실패하면 안전하게 Opus 5.5로 보냅니다. Sonnet 5.5와 Opus 5.5는 응답이 거절될 때
서버가 다른 모델로 자동으로 다시 시도합니다(server-side fallback).

## 실행 방법

```bash
pip install -r requirements.txt
ant auth login              # 또는 export ANTHROPIC_API_KEY=...

python router.py "파이썬으로 퀵소트 짜줘"        # 한 번 실행
python router.py                                # 대화형 모드
python router.py --dry-run "리만 가설 설명해줘"   # 어떤 모델을 고르는지만 확인
python router.py --model complex "..."          # 등급 직접 지정
python router.py --effort high "..."            # effort 직접 지정
```
