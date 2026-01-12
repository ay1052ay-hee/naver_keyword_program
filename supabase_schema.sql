-- ============================================
-- 네이버 키워드 검색량 조회 프로그램 데이터베이스 스키마
-- Supabase에서 실행할 SQL
-- ============================================

-- 1. 키워드 검색 데이터 테이블 생성
CREATE TABLE IF NOT EXISTS keyword_searches (
    -- 기본 키
    id BIGSERIAL PRIMARY KEY,

    -- 키워드 정보
    keyword TEXT NOT NULL,

    -- 검색량 데이터
    pc_search_count INTEGER DEFAULT 0,
    mobile_search_count INTEGER DEFAULT 0,
    total_search_count INTEGER DEFAULT 0,

    -- 클릭 데이터
    pc_click_count INTEGER DEFAULT 0,
    mobile_click_count INTEGER DEFAULT 0,

    -- CTR (Click Through Rate) 데이터
    pc_ctr DECIMAL(10, 2) DEFAULT 0.0,
    mobile_ctr DECIMAL(10, 2) DEFAULT 0.0,

    -- 경쟁도 데이터
    competition INTEGER DEFAULT 0,
    competition_index INTEGER DEFAULT 0,

    -- 메타 데이터
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 2. 인덱스 생성 (검색 성능 향상)
CREATE INDEX IF NOT EXISTS idx_keyword_searches_keyword
    ON keyword_searches(keyword);

CREATE INDEX IF NOT EXISTS idx_keyword_searches_created_at
    ON keyword_searches(created_at DESC);

CREATE INDEX IF NOT EXISTS idx_keyword_searches_total_search_count
    ON keyword_searches(total_search_count DESC);

-- 3. 업데이트 시간 자동 갱신 함수
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- 4. 트리거 생성 (updated_at 자동 업데이트)
DROP TRIGGER IF EXISTS update_keyword_searches_updated_at ON keyword_searches;

CREATE TRIGGER update_keyword_searches_updated_at
    BEFORE UPDATE ON keyword_searches
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

-- 5. Row Level Security (RLS) 활성화
ALTER TABLE keyword_searches ENABLE ROW LEVEL SECURITY;

-- 6. RLS 정책 생성 (모든 사용자가 읽기/쓰기 가능)
-- 프로덕션 환경에서는 적절한 인증 정책으로 변경 필요

-- 읽기 정책
CREATE POLICY "Enable read access for all users" ON keyword_searches
    FOR SELECT
    USING (true);

-- 삽입 정책
CREATE POLICY "Enable insert for all users" ON keyword_searches
    FOR INSERT
    WITH CHECK (true);

-- 업데이트 정책
CREATE POLICY "Enable update for all users" ON keyword_searches
    FOR UPDATE
    USING (true)
    WITH CHECK (true);

-- 삭제 정책
CREATE POLICY "Enable delete for all users" ON keyword_searches
    FOR DELETE
    USING (true);

-- ============================================
-- 추가 테이블: 검색 히스토리 (선택사항)
-- ============================================

-- 검색 세션 테이블
CREATE TABLE IF NOT EXISTS search_sessions (
    id BIGSERIAL PRIMARY KEY,
    session_name TEXT,
    total_keywords INTEGER DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 검색 세션과 키워드 연결 테이블
CREATE TABLE IF NOT EXISTS session_keywords (
    id BIGSERIAL PRIMARY KEY,
    session_id BIGINT REFERENCES search_sessions(id) ON DELETE CASCADE,
    keyword_search_id BIGINT REFERENCES keyword_searches(id) ON DELETE CASCADE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 인덱스
CREATE INDEX IF NOT EXISTS idx_session_keywords_session_id
    ON session_keywords(session_id);

CREATE INDEX IF NOT EXISTS idx_session_keywords_keyword_search_id
    ON session_keywords(keyword_search_id);

-- RLS 활성화
ALTER TABLE search_sessions ENABLE ROW LEVEL SECURITY;
ALTER TABLE session_keywords ENABLE ROW LEVEL SECURITY;

-- RLS 정책
CREATE POLICY "Enable read access for all users" ON search_sessions
    FOR SELECT USING (true);

CREATE POLICY "Enable insert for all users" ON search_sessions
    FOR INSERT WITH CHECK (true);

CREATE POLICY "Enable update for all users" ON search_sessions
    FOR UPDATE USING (true) WITH CHECK (true);

CREATE POLICY "Enable delete for all users" ON search_sessions
    FOR DELETE USING (true);

CREATE POLICY "Enable read access for all users" ON session_keywords
    FOR SELECT USING (true);

CREATE POLICY "Enable insert for all users" ON session_keywords
    FOR INSERT WITH CHECK (true);

CREATE POLICY "Enable update for all users" ON session_keywords
    FOR UPDATE USING (true) WITH CHECK (true);

CREATE POLICY "Enable delete for all users" ON session_keywords
    FOR DELETE USING (true);

-- ============================================
-- 유용한 뷰 (View) 생성
-- ============================================

-- 최근 검색 키워드 뷰
CREATE OR REPLACE VIEW recent_keyword_searches AS
SELECT
    keyword,
    pc_search_count,
    mobile_search_count,
    total_search_count,
    pc_ctr,
    mobile_ctr,
    competition,
    created_at
FROM keyword_searches
ORDER BY created_at DESC
LIMIT 100;

-- 인기 키워드 뷰 (검색량 기준)
CREATE OR REPLACE VIEW popular_keywords AS
SELECT
    keyword,
    AVG(total_search_count) as avg_search_count,
    MAX(total_search_count) as max_search_count,
    COUNT(*) as search_count,
    MAX(created_at) as last_searched
FROM keyword_searches
GROUP BY keyword
ORDER BY avg_search_count DESC
LIMIT 50;

-- ============================================
-- 샘플 데이터 조회 쿼리 (참고용)
-- ============================================

-- 1. 모든 키워드 검색 (최신순)
-- SELECT * FROM keyword_searches ORDER BY created_at DESC LIMIT 10;

-- 2. 특정 키워드 검색
-- SELECT * FROM keyword_searches WHERE keyword = 'Python' ORDER BY created_at DESC;

-- 3. 검색량이 높은 키워드
-- SELECT * FROM keyword_searches ORDER BY total_search_count DESC LIMIT 10;

-- 4. 최근 7일간 검색된 키워드
-- SELECT * FROM keyword_searches
-- WHERE created_at >= NOW() - INTERVAL '7 days'
-- ORDER BY created_at DESC;

-- 5. 키워드별 평균 검색량
-- SELECT
--     keyword,
--     AVG(total_search_count) as avg_search_count,
--     COUNT(*) as count
-- FROM keyword_searches
-- GROUP BY keyword
-- ORDER BY avg_search_count DESC;
