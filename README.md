# 네이버 키워드 검색량 조회 프로그램

네이버 검색광고 API를 활용하여 키워드 검색량을 조회하는 GUI 프로그램입니다.

## 주요 기능

- 텍스트로 여러 키워드 일괄 입력 (복사-붙여넣기 지원)
- Excel/CSV 파일에서 키워드 불러오기
- 네이버 검색광고 API를 통한 실시간 검색량 조회
- 검색 결과를 표 형식으로 깔끔하게 표시
- Excel 파일로 결과 내보내기
- 다크모드 지원

## 설치 방법

### 1. 가상환경 활성화

```bash
# Windows (Git Bash)
source venv/Scripts/activate

# Windows (CMD)
venv\Scripts\activate.bat

# Windows (PowerShell)
venv\Scripts\Activate.ps1
```

### 2. 필요한 라이브러리 설치 (이미 설치되어 있음)

```bash
pip install -r requirements.txt
```

## 네이버 검색광고 API 설정

### 1. API 키 발급

1. [네이버 검색광고 관리 시스템](https://searchad.naver.com/)에 로그인
2. 도구 > API 관리로 이동
3. API 사용 신청 및 키 발급
4. Client ID, Client Secret, Customer ID 확인

### 2. 설정 파일 생성

`config.example.json` 파일을 복사하여 `config.json` 파일을 생성하고 API 정보를 입력합니다.

```bash
cp config.example.json config.json
```

`config.json` 내용:
```json
{
  "naver_api": {
    "client_id": "발급받은_CLIENT_ID",
    "client_secret": "발급받은_CLIENT_SECRET",
    "customer_id": "발급받은_CUSTOMER_ID"
  }
}
```

또는 프로그램 실행 후 "API 설정" 버튼을 통해 GUI에서 직접 입력할 수 있습니다.

## 사용 방법

### 1. 프로그램 실행

```bash
python main.py
```

### 2. 키워드 입력

**방법 1: 텍스트 입력**
- "텍스트 입력" 탭 선택
- 키워드를 한 줄에 하나씩 입력
- 여러 키워드를 복사-붙여넣기 가능

**방법 2: 파일 업로드**
- "파일 업로드" 탭 선택
- "파일 선택" 버튼 클릭
- Excel(.xlsx) 또는 CSV 파일 선택
- 파일의 첫 번째 열이 키워드로 인식됩니다

### 3. 검색량 조회

- "검색량 조회" 버튼 클릭
- 검색 진행 상황 확인
- 검색 완료 후 결과 확인

### 4. 결과 확인

검색 결과에는 다음 정보가 포함됩니다:
- 키워드
- PC 검색수 (월간)
- 모바일 검색수 (월간)
- PC 클릭수 (월평균)
- 모바일 클릭수 (월평균)
- PC CTR
- 모바일 CTR
- 경쟁도
- 경쟁도 지수

### 5. 결과 내보내기

- "Excel로 내보내기" 버튼 클릭
- 저장 위치 및 파일명 지정
- 결과가 Excel 파일로 저장됩니다

## 파일 구조

```
test12/
├── venv/                  # 가상환경
├── main.py               # GUI 메인 프로그램
├── naver_api.py          # 네이버 API 연동 모듈
├── config.json           # API 설정 파일 (직접 생성 필요)
├── config.example.json   # API 설정 예제 파일
├── requirements.txt      # 필요한 라이브러리 목록
├── .gitignore           # Git 제외 파일 목록
└── README.md            # 이 파일
```

## 주의사항

- `config.json` 파일은 절대 공개하지 마세요 (API 키 포함)
- 네이버 API는 요청 제한이 있을 수 있으니 과도한 요청은 피하세요
- 한 번에 많은 키워드를 조회할 경우 시간이 소요될 수 있습니다
- API 사용량은 네이버 검색광고 관리 시스템에서 확인할 수 있습니다

## 문제 해결

### API 연결 오류
- `config.json` 파일이 올바르게 생성되었는지 확인
- API 키가 정확하게 입력되었는지 확인
- 네이버 검색광고 API 사용 승인 상태 확인

### 프로그램 실행 오류
- 가상환경이 활성화되었는지 확인
- 필요한 라이브러리가 모두 설치되었는지 확인: `pip install -r requirements.txt`

### 파일 업로드 오류
- Excel/CSV 파일의 첫 번째 열에 키워드가 있는지 확인
- 파일 형식이 .xlsx 또는 .csv인지 확인

## 개발 환경

- Python 3.14.0
- CustomTkinter 5.2.2
- pandas 2.3.3
- requests 2.32.5
- openpyxl 3.1.5

## 라이선스

개인 및 상업적 용도로 자유롭게 사용 가능합니다.
