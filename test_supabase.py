"""
Supabase 연동 테스트 스크립트
"""
from supabase_client import SupabaseClient, convert_keyword_data_to_db_format
from datetime import datetime


def test_connection():
    """Supabase 연결 테스트"""
    print("=" * 50)
    print("Supabase 연결 테스트")
    print("=" * 50)

    # 설정 파일에서 클라이언트 로드
    client = SupabaseClient.load_config()

    if not client:
        print("❌ Supabase 클라이언트 생성 실패")
        print("config.json 파일에 Supabase 설정이 있는지 확인하세요.")
        return False

    print("✅ Supabase 클라이언트 생성 성공")
    return client


def test_insert_single(client):
    """단일 데이터 삽입 테스트"""
    print("\n" + "=" * 50)
    print("단일 키워드 데이터 삽입 테스트")
    print("=" * 50)

    # 테스트 데이터
    test_keyword = {
        'relKeyword': f'테스트키워드_{datetime.now().strftime("%H%M%S")}',
        'monthlyPcQcCnt': 1000,
        'monthlyMobileQcCnt': 2000,
        'monthlyAvePcClkCnt': 100,
        'monthlyAveMobileClkCnt': 200,
        'monthlyAvePcCtr': 10.5,
        'monthlyAveMobileCtr': 12.3,
        'plAvgDepth': 8,
        'compIdx': 75
    }

    # DB 형식으로 변환
    db_data = convert_keyword_data_to_db_format(test_keyword)

    print(f"삽입할 데이터: {db_data['keyword']}")

    # 삽입
    result = client.insert_keyword_search(db_data)

    if result:
        print("✅ 데이터 삽입 성공")
        print(f"   ID: {result[0]['id']}")
        return True
    else:
        print("❌ 데이터 삽입 실패")
        return False


def test_insert_bulk(client):
    """일괄 데이터 삽입 테스트"""
    print("\n" + "=" * 50)
    print("여러 키워드 일괄 삽입 테스트")
    print("=" * 50)

    # 테스트 데이터들
    test_keywords = [
        {
            'relKeyword': 'Python',
            'monthlyPcQcCnt': 10000,
            'monthlyMobileQcCnt': 20000,
            'monthlyAvePcClkCnt': 1000,
            'monthlyAveMobileClkCnt': 2000,
            'monthlyAvePcCtr': 10.0,
            'monthlyAveMobileCtr': 12.0,
            'plAvgDepth': 8,
            'compIdx': 80
        },
        {
            'relKeyword': 'JavaScript',
            'monthlyPcQcCnt': 8000,
            'monthlyMobileQcCnt': 15000,
            'monthlyAvePcClkCnt': 800,
            'monthlyAveMobileClkCnt': 1500,
            'monthlyAvePcCtr': 10.5,
            'monthlyAveMobileCtr': 11.5,
            'plAvgDepth': 7,
            'compIdx': 75
        },
        {
            'relKeyword': 'Java',
            'monthlyPcQcCnt': 7000,
            'monthlyMobileQcCnt': 12000,
            'monthlyAvePcClkCnt': 700,
            'monthlyAveMobileClkCnt': 1200,
            'monthlyAvePcCtr': 10.2,
            'monthlyAveMobileCtr': 11.0,
            'plAvgDepth': 6,
            'compIdx': 70
        }
    ]

    # DB 형식으로 변환
    db_data_list = [convert_keyword_data_to_db_format(kw) for kw in test_keywords]

    print(f"삽입할 키워드: {[d['keyword'] for d in db_data_list]}")

    # 일괄 삽입
    success = client.insert_keyword_searches_bulk(db_data_list)

    if success:
        print("✅ 일괄 삽입 성공")
        return True
    else:
        print("❌ 일괄 삽입 실패")
        return False


def test_query(client):
    """데이터 조회 테스트"""
    print("\n" + "=" * 50)
    print("데이터 조회 테스트")
    print("=" * 50)

    # 최근 데이터 조회
    results = client.get_keyword_searches(limit=5)

    if results:
        print(f"✅ 조회 성공: {len(results)}개 데이터")
        print("\n최근 5개 키워드:")
        for idx, item in enumerate(results, 1):
            print(f"  {idx}. {item['keyword']} - 총 검색량: {item['total_search_count']}")
        return True
    else:
        print("❌ 조회 실패 또는 데이터 없음")
        return False


def test_search(client):
    """키워드 검색 테스트"""
    print("\n" + "=" * 50)
    print("키워드 검색 테스트")
    print("=" * 50)

    keyword = "Python"
    results = client.search_by_keyword(keyword)

    if results:
        print(f"✅ '{keyword}' 검색 성공: {len(results)}개 결과")
        for idx, item in enumerate(results[:3], 1):
            print(f"  {idx}. PC: {item['pc_search_count']}, "
                  f"Mobile: {item['mobile_search_count']}, "
                  f"생성일: {item['created_at']}")
        return True
    else:
        print(f"❌ '{keyword}' 검색 결과 없음")
        return False


def main():
    """메인 테스트 함수"""
    print("\n")
    print("╔" + "═" * 58 + "╗")
    print("║" + " " * 10 + "Supabase 연동 테스트 시작" + " " * 23 + "║")
    print("╚" + "═" * 58 + "╝")
    print()

    # 1. 연결 테스트
    client = test_connection()
    if not client:
        return

    # 2. 단일 삽입 테스트
    test_insert_single(client)

    # 3. 일괄 삽입 테스트
    test_insert_bulk(client)

    # 4. 조회 테스트
    test_query(client)

    # 5. 검색 테스트
    test_search(client)

    print("\n" + "=" * 50)
    print("모든 테스트 완료!")
    print("=" * 50)
    print()
    print("📊 Supabase 대시보드에서 데이터를 확인하세요:")
    print("   https://app.supabase.com → Table Editor → keyword_searches")
    print()


if __name__ == "__main__":
    main()
