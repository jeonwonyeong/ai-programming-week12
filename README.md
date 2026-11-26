# -ai-programming-week12
# 성적 관리 프로그램

## 무엇을 하나? (What)
성적 CSV를 읽어 유효한 점수만 골라 내고, 건너뛴 줄은 줄 번호와 이유를 함께 기록한다.

## 왜 만들었나? (Why)
(직접 쓰기: 실제 파일에 빈 칸, 범위 밖 점수, 중복 이름이 섞여 있어서 생긴 문제와 내가 느낀 필요성)

## 어떻게 쓰나? (How)
1. pip install pytest pytest-cov
2. python load_scores.py scores.csv

## 어떻게 테스트하나?
이 폴더에서 `pytest -v`를 실행한다. (결과: 9 passed)

## 파일 구성
- load_scores.py : CSV를 읽는 함수
- test_load_scores.py : 정상·예외·경계값 테스트
- scores.csv, empty.csv, weird.csv : 테스트용 데이터

## 만든 사람
전원영 (2022120107) / AI 사용: 테스트 코드 작성과 경로·Git 오류 해결에 도움을 받음