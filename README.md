# MyAI

딥러닝 수업 실습과 과제, 그리고 Claude AI를 활용한 예제 코드를 모아 둔 저장소입니다.

## 무엇이 들어 있나요?

### 1. 이미지 분류 (고양이 vs 강아지)

사진을 보고 고양이인지 강아지인지 맞히는 AI를 만드는 실습입니다.

| 파일 | 내용 |
|---|---|
| [`20213589_김준석.ipynb`](20213589_%EA%B9%80%EC%A4%80%EC%84%9D.ipynb) | CNN3·CNN5·DeepCNN3·VGG16·MobileNetV2 등 5가지 모델과 4가지 데이터 증강(사진 뒤집기·회전, 얼굴·몸통 부분만 변형 등)을 조합해 총 60번 학습하고 결과를 비교한 과제 (TensorFlow) |
| [`catdog_classification_cnn_skeleton.ipynb`](catdog_classification_cnn_skeleton.ipynb) | 라이브러리 없이 **NumPy만으로 CNN을 직접 구현**해 고양이·강아지를 분류하는 실습 |
| [`catdog_classification_cnn_skeleton_(1).ipynb`](catdog_classification_cnn_skeleton_%281%29.ipynb) | 위 실습의 확장판: 합성곱 커널 크기 3×3과 5×5의 성능을 비교하고 발표용 그래프를 만듦 |

> **CNN이란?** 사진의 작은 부분(선, 모서리, 무늬)을 조금씩 살펴보며 특징을 찾아내는, 이미지 인식에 특화된 신경망입니다.
>
> **데이터 증강이란?** 사진을 뒤집거나 돌리는 식으로 학습 사진을 늘려서 AI가 더 다양한 경우에 익숙해지게 하는 방법입니다.

### 2. 자연어 처리 (글을 이해하는 AI)

| 파일 | 내용 |
|---|---|
| [`261119_..._실습문제코드_ipynb의_사본.ipynb`](261119_20213589_%EC%9E%90%EC%97%B0%EC%96%B4_%EC%B2%98%EB%A6%AC_%EB%94%A5%EB%9F%AC%EB%8B%9D_%EC%9D%91%EC%9A%A9_%283%29_%EC%8B%A4%EC%8A%B5%EB%AC%B8%EC%A0%9C%EC%BD%94%EB%93%9C_ipynb%EC%9D%98_%EC%82%AC%EB%B3%B8.ipynb) | RNN으로 다음 글자 예측하기, 기울기가 과거로 얼마나 전달되는지(BPTT) 확인하기, LSTM이 오래된 정보를 기억하는 원리, 도형 그림에 설명 붙이기(이미지 캡셔닝) |
| [`실습결과정리.ipynb`](%EC%8B%A4%EC%8A%B5%EA%B2%B0%EA%B3%BC%EC%A0%95%EB%A6%AC.ipynb) | 단어 확률 모델의 smoothing, Skip-gram 단어 벡터, 영화 리뷰(IMDb) 긍정·부정 분류 결과 정리. 이 파일만 열어 **모두 실행**하면 됨 |

> **RNN / LSTM이란?** 글처럼 순서가 있는 데이터를 앞에서부터 차례로 읽으며 기억을 이어 가는 신경망입니다.
> LSTM은 RNN이 먼 과거의 내용을 잊어버리는 문제를 줄인 개선판입니다.

### 3. Claude AI 예제

Anthropic의 최신 AI 모델인 Claude를 파이썬에서 사용하는 예제입니다.

| 폴더 | 내용 |
|---|---|
| [`claude_chatbot/`](claude_chatbot/) | 터미널에서 Claude Opus 5.5와 채팅하는 챗봇. 앞의 대화를 기억하고 답이 한 글자씩 바로 나옴 |
| [`model_router/`](model_router/) | 질문의 난이도를 보고 Haiku·Sonnet·Opus 중 알맞은 모델을 자동으로 골라 답하는 프로그램 |

자세한 사용법은 각 폴더의 README를 보세요.

## 실행 방법

### 노트북 (`.ipynb`) 파일

Google Colab에서 바로 열 수 있습니다.

1. 위 표에서 파일을 클릭합니다.
2. 파일 맨 위의 **Open in Colab** 버튼을 누릅니다.
3. 메뉴에서 **런타임 → 모두 실행**을 선택합니다.

고양이·강아지 실습은 데이터셋을 Google Drive에 올려 두어야 합니다. 필요한 폴더 구조는 각 노트북 앞부분에 적혀 있습니다.

### Claude 예제

```bash
cd claude_chatbot            # 또는 cd model_router
pip install -r requirements.txt
ant auth login               # 또는 export ANTHROPIC_API_KEY=내_API_키
python chatbot.py            # model_router 폴더에서는 python router.py "질문"
```

## 사용한 도구

- **언어**: Python
- **딥러닝**: TensorFlow / Keras, NumPy
- **데이터 처리·그래프**: pandas, scikit-learn, Pillow, OpenCV, matplotlib
- **AI API**: Anthropic Python SDK (Claude)
- **실행 환경**: Google Colab
