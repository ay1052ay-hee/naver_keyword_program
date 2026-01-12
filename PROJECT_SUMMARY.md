# 네이버 키워드 검색량 조회 프로그램 - 프로젝트 요약

## 📋 프로젝트 개요

**프로젝트명**: 네이버 키워드 검색량 조회 GUI 프로그램
**개발 언어**: Python 3.14.0
**UI 프레임워크**: CustomTkinter (다크모드 지원)
**데이터베이스**: Supabase (PostgreSQL)

## 🎯 주요 기능

### 1. 키워드 검색량 조회
- **네이버 검색광고 API 연동**
- 텍스트 직접 입력 (복사-붙여넣기 지원)
- Excel/CSV 파일 업로드
- 중복 키워드 자동 제거
- 입력 순서 유지

### 2. 검색 결과 표시
- **엑셀 스타일 표** (Treeview 위젯)
- PC 검색수, 모바일 검색수, **총 검색량** (자동 계산)
- PC/모바일 클릭수, CTR, 경쟁도, 경쟁도 지수
- 교차 행 색상 (#FFFFFF / #F9F9F9)
- 선명한 그리드 라인
- 한글 너비 자동 조정

### 3. 데이터 선택 및 복사
- **단일 클릭**: 한 행 선택
- **Ctrl + 클릭**: 여러 행 개별 선택/해제
- **Shift + 클릭**: 범위 선택
- **마우스 드래그**: 연속 행 선택
- **빈 공간 클릭**: 전체 선택 해제
- **Ctrl + C**: 선택한 행 복사 (헤더 제외, 행별 구분 `\r\n`)
- **우클릭 메뉴**: 복사, 전체 선택, Excel 내보내기

### 4. 데이터 내보내기
- 전체 결과 Excel 저장
- 선택한 행만 Excel 저장
- 자동 파일명 생성 (타임스탬프 포함)

### 5. Supabase 데이터베이스 연동
- 검색 결과 자동 저장
- 키워드별 히스토리 관리
- 검색 세션 추적
- 데이터 분석 및 통계

## 🏗️ 프로젝트 구조

```
test12/
├── venv/                       # 가상환경
├── main.py                     # GUI 메인 프로그램
├── naver_api.py               # 네이버 API 연동 모듈
├── supabase_client.py         # Supabase 클라이언트
├── supabase_schema.sql        # 데이터베이스 스키마
├── test_supabase.py           # Supabase 연동 테스트
├── config.json                # API 설정 파일 (생성 필요)
├── config.example.json        # API 설정 예제
├── requirements.txt           # 필요한 라이브러리
├── .gitignore                 # Git 제외 파일
├── README.md                  # 프로젝트 설명서
├── SUPABASE_SETUP.md          # Supabase 설정 가이드
└── PROJECT_SUMMARY.md         # 이 파일
```

## 📦 설치된 라이브러리

```
customtkinter==5.2.2          # 모던 UI
pillow==12.1.0                # 이미지 처리
pandas==2.3.3                 # 데이터 처리
openpyxl==3.1.5              # Excel 파일 처리
requests==2.32.5             # HTTP 요청
httpx==0.28.1                # Supabase 통신
postgrest==2.27.1            # Supabase REST API
pydantic==2.12.5             # 데이터 검증
```

## 🔧 개발 과정 주요 단계

### Phase 1: 환경 구축
1. ✅ Python 3.14.0 가상환경 생성
2. ✅ CustomTkinter 및 필수 라이브러리 설치
3. ✅ 프로젝트 구조 설계

### Phase 2: 네이버 API 연동
1. ✅ 네이버 검색광고 API 모듈 개발 (`naver_api.py`)
2. ✅ API 인증 및 서명 생성
3. ✅ 키워드 검색량 조회 함수
4. ✅ 배치 처리 (5개씩)

### Phase 3: GUI 개발
1. ✅ CustomTkinter 기반 메인 윈도우
2. ✅ 텍스트 입력 탭
3. ✅ 파일 업로드 탭
4. ✅ API 설정 다이얼로그
5. ✅ 상태 표시 및 피드백

### Phase 4: 결과 표시 개선
1. ✅ Treeview 위젯으로 전환 (텍스트 기반 → 그리드 형식)
2. ✅ 엑셀 스타일 적용:
   - 헤더 강조 (#E0E0E0 배경, 굵은 글씨)
   - 교차 행 색상
   - 셀 패딩 및 행 높이 조정
3. ✅ 중복 키워드 제거
4. ✅ 입력 순서 유지
5. ✅ 총 검색량 자동 계산
6. ✅ 한글 너비 고려한 열 너비 자동 조정

### Phase 5: 선택 및 복사 기능
1. ✅ 단일/다중/범위/드래그 선택
2. ✅ Ctrl+C 복사 (헤더 제외)
3. ✅ Windows 줄바꿈 (`\r\n`) 적용
4. ✅ 우클릭 컨텍스트 메뉴
5. ✅ 선택된 행 강조 표시:
   - 포커스: 진한 파란색(#0078D7) + 흰색 글자
   - 비포커스: 연한 파란색(#B3D9FF) + 검은색 글자

### Phase 6: Supabase 데이터베이스 연동
1. ✅ Supabase 클라이언트 모듈 개발
2. ✅ 데이터베이스 스키마 설계
3. ✅ CRUD 기능 구현
4. ✅ 데이터 변환 함수
5. ✅ 연동 테스트 스크립트

## 🗄️ 데이터베이스 스키마

### keyword_searches 테이블
```sql
CREATE TABLE keyword_searches (
    id BIGSERIAL PRIMARY KEY,
    keyword TEXT NOT NULL,
    pc_search_count INTEGER DEFAULT 0,
    mobile_search_count INTEGER DEFAULT 0,
    total_search_count INTEGER DEFAULT 0,
    pc_click_count INTEGER DEFAULT 0,
    mobile_click_count INTEGER DEFAULT 0,
    pc_ctr DECIMAL(10, 2) DEFAULT 0.0,
    mobile_ctr DECIMAL(10, 2) DEFAULT 0.0,
    competition INTEGER DEFAULT 0,
    competition_index INTEGER DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
```

### 인덱스
- `keyword` (검색 성능)
- `created_at` (시간순 정렬)
- `total_search_count` (검색량 정렬)

## 🚀 사용 방법

### 1. 환경 설정
```bash
# 가상환경 활성화 (Git Bash)
source venv/Scripts/activate

# 또는 VSCode에서 Python 인터프리터 선택
# venv/Scripts/python.exe
```

### 2. API 설정
```json
// config.json 생성
{
  "naver_api": {
    "client_id": "발급받은_CLIENT_ID",
    "client_secret": "발급받은_CLIENT_SECRET",
    "customer_id": "발급받은_CUSTOMER_ID"
  },
  "supabase": {
    "url": "https://xxxxx.supabase.co",
    "api_key": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
  }
}
```

### 3. 프로그램 실행
```bash
python main.py
```

### 4. 키워드 검색
1. **텍스트 입력 탭**: 키워드를 한 줄에 하나씩 입력
2. **파일 업로드 탭**: Excel/CSV 파일 선택
3. **검색량 조회** 버튼 클릭

### 5. 결과 활용
- **선택**: 클릭/Ctrl+클릭/Shift+클릭/드래그
- **복사**: Ctrl+C 또는 우클릭 메뉴
- **내보내기**: Excel로 내보내기 버튼

## 🔑 주요 개선 사항 타임라인

### 요청 1: 가상환경 세팅
- ✅ Python 3.14.0 가상환경 생성
- ✅ CustomTkinter, Pillow 설치

### 요청 2: 키워드 검색 GUI
- ✅ 텍스트/파일 입력 지원
- ✅ 네이버 API 연동
- ✅ 표 형식 결과 표시

### 요청 3: 데이터 정렬 및 총 검색량
- ✅ 입력 순서 유지
- ✅ 총 검색량 열 추가 (PC + 모바일)
- ✅ 열 순서 최적화

### 요청 4: 엑셀 스타일 구분선
- ✅ 텍스트 기반 → Treeview 위젯 전환
- ✅ 한글/영문 너비 차이 고려
- ✅ 엑셀 스타일 그리드 라인

### 요청 5: 프로페셔널한 스프레드시트
- ✅ 헤더 강조 (배경색, 굵은 글씨)
- ✅ 교차 행 색상
- ✅ 선택된 행 하이라이트
- ✅ 적절한 행 높이 및 패딩

### 요청 6: 복사 기능
- ✅ 마우스 드래그 선택
- ✅ Ctrl+C 복사
- ✅ 우클릭 메뉴
- ✅ Excel 호환 형식 (Tab/줄바꿈)

### 요청 7: 행별 복사 개선
- ✅ Shift 클릭 범위 선택
- ✅ Ctrl 클릭 다중 선택
- ✅ 빈 공간 클릭 선택 해제
- ✅ 헤더 제외 복사
- ✅ Windows 줄바꿈 (`\r\n`)

### 요청 8: 중복 키워드 제거
- ✅ `drop_duplicates` 적용
- ✅ 첫 번째 항목만 유지

### 요청 9: Supabase 연동
- ✅ 데이터베이스 스키마 설계
- ✅ Python 클라이언트 모듈
- ✅ CRUD 기능 구현
- ✅ 연동 테스트 스크립트
- ✅ 상세 설정 가이드

## 🎨 UI/UX 특징

### 색상 테마
- **배경**: 다크 그레이
- **헤더**: #E0E0E0 (연한 회색)
- **홀수 행**: #FFFFFF (흰색)
- **짝수 행**: #F9F9F9 (연한 회색)
- **선택(포커스)**: #0078D7 (진한 파란색) + 흰색 글자
- **선택(비포커스)**: #B3D9FF (연한 파란색) + 검은색 글자

### 폰트
- **일반**: Segoe UI 10pt
- **헤더**: Segoe UI 10pt Bold
- **데이터**: Segoe UI 10pt

### 정렬
- **키워드**: 좌측 정렬
- **숫자**: 우측 정렬
- **헤더**: 중앙 정렬

## 📝 설정 파일 구조

### config.json
```json
{
  "naver_api": {
    "client_id": "네이버 API Client ID",
    "client_secret": "네이버 API Client Secret",
    "customer_id": "네이버 광고 계정 ID"
  },
  "supabase": {
    "url": "Supabase 프로젝트 URL",
    "api_key": "Supabase anon/public key"
  }
}
```

## 🔐 보안 고려사항

1. **config.json은 Git에 포함되지 않음** (.gitignore)
2. **API 키는 절대 공개 저장소에 업로드 금지**
3. **Supabase RLS (Row Level Security) 활성화**
4. **프로덕션 환경에서는 인증된 사용자만 접근 가능하도록 정책 변경**

## 🐛 알려진 제한사항

1. **네이버 API**: 한 번에 최대 5개 키워드 조회 (자동 배치 처리)
2. **Treeview 구분선**: 완벽한 Excel 스타일 셀 구분선은 한계 있음 (교차 행 색상으로 대체)
3. **복사 기능**: 헤더는 제외하고 데이터만 복사됨

## 📚 참고 문서

- [README.md](README.md) - 프로젝트 설명 및 사용법
- [SUPABASE_SETUP.md](SUPABASE_SETUP.md) - Supabase 설정 상세 가이드
- [supabase_schema.sql](supabase_schema.sql) - 데이터베이스 스키마
- [config.example.json](config.example.json) - 설정 파일 예제

## 🔄 다음 개발 가능 항목

### 우선순위 높음
- [ ] 메인 프로그램에 Supabase 자동 저장 통합
- [ ] 검색 히스토리 조회 기능
- [ ] 키워드 트렌드 분석 그래프

### 우선순위 중간
- [ ] 여러 검색 결과 비교 기능
- [ ] 데이터 필터링 및 정렬 UI
- [ ] 즐겨찾기 키워드 관리

### 우선순위 낮음
- [ ] 검색 결과 PDF 내보내기
- [ ] 예약 검색 기능
- [ ] 다국어 지원

## 💬 개발 대화 주요 흐름

1. **환경 구축** → 가상환경 세팅, 라이브러리 설치
2. **기본 기능** → 네이버 API 연동, GUI 개발
3. **UI 개선** → 엑셀 스타일, 구분선, 정렬
4. **UX 개선** → 선택, 복사, 드래그
5. **데이터 관리** → 중복 제거, 순서 유지
6. **데이터베이스** → Supabase 연동, 스키마 설계

## 🎓 학습한 내용

- CustomTkinter를 활용한 모던 GUI 개발
- Tkinter Treeview 위젯의 고급 사용법
- 한글/영문 혼합 텍스트의 너비 계산
- Windows 클립보드 처리 (`\r\n`)
- 네이버 검색광고 API 인증 및 서명
- Supabase (PostgreSQL) 데이터베이스 설계
- Row Level Security (RLS) 정책
- REST API 클라이언트 개발

---

**마지막 업데이트**: 2026-01-08
**개발 환경**: Windows, Python 3.14.0, VSCode
**프로젝트 상태**: ✅ 메인 기능 완료, Supabase 연동 준비 완료
