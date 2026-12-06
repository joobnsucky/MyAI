# Claude 터미널 챗봇

Anthropic 공식 Python SDK로 최신 모델 **Claude Opus 5.5**(`claude-opus-5-5`)와 대화하는 예제입니다.

## 특징

- **스트리밍**: 답변이 생성되는 대로 바로 출력
- **적응형 사고(adaptive thinking)**: 문제 난이도에 따라 모델이 생각할 양을 스스로 조절
- **effort 조절**: `--effort low|medium|high|xhigh|max`로 생각의 깊이와 비용을 선택 (기본 `medium`)
- **대화 기록 유지**: 이전 대화를 기억하며, `reset`으로 초기화
- **서버 측 fallback**: 안전 분류기가 응답을 거절하면 다른 모델이 자동으로 이어서 답변

## 실행 방법

```bash
pip install -r requirements.txt
ant auth login              # 또는 export ANTHROPIC_API_KEY=...
python chatbot.py --effort medium
```

종료는 `exit` 또는 Ctrl+C 입니다.
