# Supabase 데이터베이스 연동 가이드

이 문서는 키워드 검색량 조회 프로그램을 Supabase 데이터베이스와 연동하는 방법을 설명합니다.

## 목차
1. [Supabase 프로젝트 생성](#1-supabase-프로젝트-생성)
2. [데이터베이스 스키마 설정](#2-데이터베이스-스키마-설정)
3. [API 키 설정](#3-api-키-설정)
4. [프로그램 연동](#4-프로그램-연동)
5. [사용 예시](#5-사용-예시)

---

## 1. Supabase 프로젝트 생성

### 1.1 Supabase 계정 생성
1. [Supabase](https://supabase.com) 접속
2. "Start your project" 클릭
3. GitHub 또는 이메일로 계정 생성

### 1.2 새 프로젝트 생성
1. 대시보드에서 "New Project" 클릭
2. 프로젝트 정보 입력:
   - **Name**: `keyword-search-db` (원하는 이름)
   - **Database Password**: 강력한 비밀번호 생성
   - **Region**: 가장 가까운 지역 선택 (예: Northeast Asia - Seoul)
3. "Create new project" 클릭
4. 프로젝트 생성 완료까지 2-3분 대기

---

## 2. 데이터베이스 스키마 설정

### 2.1 SQL Editor 접속
1. Supabase 대시보드에서 생성한 프로젝트 선택
2. 왼쪽 메뉴에서 **"SQL Editor"** 클릭

### 2.2 스키마 실행
1. "New query" 버튼 클릭
2. `supabase_schema.sql` 파일의 내용을 복사하여 붙여넣기
3. 오른쪽 아래 **"Run"** 버튼 클릭 (또는 Ctrl+Enter)
4. 성공 메시지 확인: "Success. No rows returned"

### 2.3 테이블 확인
1. 왼쪽 메뉴에서 **"Table Editor"** 클릭
2. 다음 테이블들이 생성되었는지 확인:
   - `keyword_searches` (메인 테이블)
   - `search_sessions` (선택사항)
   - `session_keywords` (선택사항)

---

## 3. API 키 설정

### 3.1 API 키 확인
1. 왼쪽 메뉴에서 **"Project Settings"** (톱니바퀴 아이콘) 클릭
2. **"API"** 탭 선택
3. 다음 정보 복사:
   - **Project URL**: `https://xxxxxxxxxxxxx.supabase.co`
   - **anon public** key: `eyJhbGc...` (긴 문자열)

### 3.2 config.json 파일 생성
1. `config.example.json`을 복사하여 `config.json` 생성:
   ```bash
   copy config.example.json config.json
   ```

2. `config.json` 파일 편집:
   ```json
   {
     "naver_api": {
       "client_id": "발급받은_CLIENT_ID",
       "client_secret": "발급받은_CLIENT_SECRET",
       "customer_id": "발급받은_CUSTOMER_ID"
     },
     "supabase": {
       "url": "https://xxxxxxxxxxxxx.supabase.co",
       "api_key": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
     }
   }
   ```

---

## 4. 프로그램 연동

### 4.1 Python 코드에서 사용

```python
from supabase_client import SupabaseClient, convert_keyword_data_to_db_format

# Supabase 클라이언트 생성
supabase = SupabaseClient.load_config()

# 단일 키워드 데이터 저장
keyword_data = {
    'relKeyword': 'Python',
    'monthlyPcQcCnt': 10000,
    'monthlyMobileQcCnt': 20000,
    # ... 기타 필드
}

db_data = convert_keyword_data_to_db_format(keyword_data)
result = supabase.insert_keyword_search(db_data)

# 여러 키워드 일괄 저장
keywords_list = [...]  # 여러 키워드 데이터
db_data_list = [convert_keyword_data_to_db_format(kw) for kw in keywords_list]
success = supabase.insert_keyword_searches_bulk(db_data_list)

# 키워드 검색
results = supabase.search_by_keyword('Python')

# 최근 데이터 조회
recent = supabase.get_keyword_searches(limit=50)
```

---

## 5. 사용 예시

### 5.1 검색 결과 자동 저장
메인 프로그램(`main.py`)에서 검색 결과를 자동으로 Supabase에 저장:

```python
def display_results(self, results, original_keywords):
    # 기존 결과 표시 코드...

    # Supabase에 저장
    if self.supabase_client:
        db_data = [convert_keyword_data_to_db_format(r) for r in results]
        self.supabase_client.insert_keyword_searches_bulk(db_data)
```

### 5.2 데이터 분석
Supabase SQL Editor에서 직접 쿼리:

```sql
-- 검색량 상위 10개 키워드
SELECT keyword, total_search_count, created_at
FROM keyword_searches
ORDER BY total_search_count DESC
LIMIT 10;

-- 키워드별 평균 검색량
SELECT
    keyword,
    AVG(total_search_count) as avg_search,
    COUNT(*) as search_count
FROM keyword_searches
GROUP BY keyword
ORDER BY avg_search DESC;

-- 최근 7일간 검색 트렌드
SELECT
    DATE(created_at) as date,
    COUNT(*) as total_searches,
    AVG(total_search_count) as avg_search_count
FROM keyword_searches
WHERE created_at >= NOW() - INTERVAL '7 days'
GROUP BY DATE(created_at)
ORDER BY date DESC;
```

---

## 데이터베이스 스키마 상세

### keyword_searches 테이블

| 컬럼명 | 타입 | 설명 |
|--------|------|------|
| id | BIGSERIAL | 고유 ID (Primary Key) |
| keyword | TEXT | 키워드 |
| pc_search_count | INTEGER | PC 월간 검색수 |
| mobile_search_count | INTEGER | 모바일 월간 검색수 |
| total_search_count | INTEGER | 총 검색수 (PC+모바일) |
| pc_click_count | INTEGER | PC 평균 클릭수 |
| mobile_click_count | INTEGER | 모바일 평균 클릭수 |
| pc_ctr | DECIMAL | PC CTR |
| mobile_ctr | DECIMAL | 모바일 CTR |
| competition | INTEGER | 경쟁도 |
| competition_index | INTEGER | 경쟁도 지수 |
| created_at | TIMESTAMP | 생성 시간 |
| updated_at | TIMESTAMP | 수정 시간 |

### 인덱스
- `keyword`: 키워드 검색 성능 향상
- `created_at`: 시간순 정렬 성능 향상
- `total_search_count`: 검색량 정렬 성능 향상

---

## 보안 고려사항

### Row Level Security (RLS)
현재 설정은 모든 사용자가 읽기/쓰기 가능합니다.

**프로덕션 환경에서는 다음과 같이 변경 권장:**

```sql
-- 기존 정책 삭제
DROP POLICY IF EXISTS "Enable read access for all users" ON keyword_searches;
DROP POLICY IF EXISTS "Enable insert for all users" ON keyword_searches;

-- 인증된 사용자만 접근 가능하도록 변경
CREATE POLICY "Authenticated users can read" ON keyword_searches
    FOR SELECT
    USING (auth.role() = 'authenticated');

CREATE POLICY "Authenticated users can insert" ON keyword_searches
    FOR INSERT
    WITH CHECK (auth.role() = 'authenticated');
```

---

## 문제 해결

### 1. API 연결 오류
```
Error: Invalid API key
```
**해결책:**
- `config.json`의 `api_key`가 정확한지 확인
- Supabase 대시보드에서 API 키 재확인

### 2. 테이블이 없음
```
Error: relation "keyword_searches" does not exist
```
**해결책:**
- `supabase_schema.sql` 파일을 SQL Editor에서 실행했는지 확인
- Table Editor에서 테이블 목록 확인

### 3. RLS 정책 오류
```
Error: new row violates row-level security policy
```
**해결책:**
- SQL Editor에서 RLS 정책 확인:
  ```sql
  SELECT * FROM pg_policies WHERE tablename = 'keyword_searches';
  ```
- 필요시 RLS 비활성화 (개발 환경):
  ```sql
  ALTER TABLE keyword_searches DISABLE ROW LEVEL SECURITY;
  ```

---

## 추가 리소스

- [Supabase 공식 문서](https://supabase.com/docs)
- [PostgreSQL 공식 문서](https://www.postgresql.org/docs/)
- [Supabase Python 클라이언트](https://github.com/supabase-community/supabase-py)

---

## 라이선스

이 프로젝트는 개인 및 상업적 용도로 자유롭게 사용 가능합니다.
