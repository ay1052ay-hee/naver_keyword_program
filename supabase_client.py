"""
Supabase 데이터베이스 연동 모듈
"""
import httpx
from typing import List, Dict, Optional
from datetime import datetime
import json


class SupabaseClient:
    """Supabase 클라이언트"""

    def __init__(self, url: str, api_key: str):
        """
        초기화

        Args:
            url: Supabase 프로젝트 URL
            api_key: Supabase API 키 (anon key)
        """
        self.url = url.rstrip('/')
        self.api_key = api_key
        self.headers = {
            'apikey': api_key,
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json',
            'Prefer': 'return=representation'
        }

    def insert_keyword_search(self, keyword_data: Dict) -> Optional[Dict]:
        """
        키워드 검색 데이터 삽입

        Args:
            keyword_data: 키워드 검색 데이터

        Returns:
            삽입된 데이터 또는 None
        """
        endpoint = f"{self.url}/rest/v1/keyword_searches"

        try:
            with httpx.Client() as client:
                response = client.post(
                    endpoint,
                    headers=self.headers,
                    json=keyword_data,
                    timeout=10.0
                )

                if response.status_code in [200, 201]:
                    return response.json()
                else:
                    print(f"삽입 실패: {response.status_code}, {response.text}")
                    return None

        except Exception as e:
            print(f"삽입 중 오류 발생: {e}")
            return None

    def insert_keyword_searches_bulk(self, keywords_data: List[Dict]) -> bool:
        """
        여러 키워드 검색 데이터 일괄 삽입

        Args:
            keywords_data: 키워드 검색 데이터 리스트

        Returns:
            성공 여부
        """
        endpoint = f"{self.url}/rest/v1/keyword_searches"

        try:
            with httpx.Client() as client:
                response = client.post(
                    endpoint,
                    headers=self.headers,
                    json=keywords_data,
                    timeout=30.0
                )

                if response.status_code in [200, 201]:
                    print(f"{len(keywords_data)}개 키워드 데이터 삽입 성공")
                    return True
                else:
                    print(f"일괄 삽입 실패: {response.status_code}, {response.text}")
                    return False

        except Exception as e:
            print(f"일괄 삽입 중 오류 발생: {e}")
            return False

    def get_keyword_searches(self, limit: int = 100, offset: int = 0) -> List[Dict]:
        """
        키워드 검색 데이터 조회

        Args:
            limit: 조회할 개수
            offset: 시작 위치

        Returns:
            검색 데이터 리스트
        """
        endpoint = f"{self.url}/rest/v1/keyword_searches"
        params = {
            'limit': limit,
            'offset': offset,
            'order': 'created_at.desc'
        }

        try:
            with httpx.Client() as client:
                response = client.get(
                    endpoint,
                    headers=self.headers,
                    params=params,
                    timeout=10.0
                )

                if response.status_code == 200:
                    return response.json()
                else:
                    print(f"조회 실패: {response.status_code}, {response.text}")
                    return []

        except Exception as e:
            print(f"조회 중 오류 발생: {e}")
            return []

    def search_by_keyword(self, keyword: str) -> List[Dict]:
        """
        특정 키워드로 검색

        Args:
            keyword: 검색할 키워드

        Returns:
            검색 결과 리스트
        """
        endpoint = f"{self.url}/rest/v1/keyword_searches"
        params = {
            'keyword': f'eq.{keyword}',
            'order': 'created_at.desc'
        }

        try:
            with httpx.Client() as client:
                response = client.get(
                    endpoint,
                    headers=self.headers,
                    params=params,
                    timeout=10.0
                )

                if response.status_code == 200:
                    return response.json()
                else:
                    print(f"검색 실패: {response.status_code}, {response.text}")
                    return []

        except Exception as e:
            print(f"검색 중 오류 발생: {e}")
            return []

    def delete_keyword_search(self, search_id: int) -> bool:
        """
        키워드 검색 데이터 삭제

        Args:
            search_id: 삭제할 데이터 ID

        Returns:
            성공 여부
        """
        endpoint = f"{self.url}/rest/v1/keyword_searches"
        params = {'id': f'eq.{search_id}'}

        try:
            with httpx.Client() as client:
                response = client.delete(
                    endpoint,
                    headers=self.headers,
                    params=params,
                    timeout=10.0
                )

                if response.status_code == 204:
                    print(f"ID {search_id} 삭제 성공")
                    return True
                else:
                    print(f"삭제 실패: {response.status_code}, {response.text}")
                    return False

        except Exception as e:
            print(f"삭제 중 오류 발생: {e}")
            return False

    @staticmethod
    def load_config(config_path: str = "config.json") -> Optional['SupabaseClient']:
        """
        설정 파일에서 Supabase 클라이언트 생성

        Args:
            config_path: 설정 파일 경로

        Returns:
            SupabaseClient 인스턴스 또는 None
        """
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)

            supabase_config = config.get('supabase', {})
            url = supabase_config.get('url', '')
            api_key = supabase_config.get('api_key', '')

            if url and api_key:
                return SupabaseClient(url, api_key)
            else:
                print("Supabase 설정이 config.json에 없습니다.")
                return None

        except FileNotFoundError:
            print(f"설정 파일 {config_path}를 찾을 수 없습니다.")
            return None
        except Exception as e:
            print(f"설정 파일 로드 실패: {e}")
            return None


def convert_keyword_data_to_db_format(keyword_data: Dict) -> Dict:
    """
    네이버 API 응답을 Supabase DB 형식으로 변환

    Args:
        keyword_data: 네이버 API 응답 데이터

    Returns:
        DB 저장용 데이터
    """
    return {
        'keyword': keyword_data.get('relKeyword', ''),
        'pc_search_count': safe_int(keyword_data.get('monthlyPcQcCnt', 0)),
        'mobile_search_count': safe_int(keyword_data.get('monthlyMobileQcCnt', 0)),
        'total_search_count': safe_int(keyword_data.get('monthlyPcQcCnt', 0)) +
                             safe_int(keyword_data.get('monthlyMobileQcCnt', 0)),
        'pc_click_count': safe_int(keyword_data.get('monthlyAvePcClkCnt', 0)),
        'mobile_click_count': safe_int(keyword_data.get('monthlyAveMobileClkCnt', 0)),
        'pc_ctr': safe_float(keyword_data.get('monthlyAvePcCtr', 0.0)),
        'mobile_ctr': safe_float(keyword_data.get('monthlyAveMobileCtr', 0.0)),
        'competition': safe_int(keyword_data.get('plAvgDepth', 0)),
        'competition_index': safe_int(keyword_data.get('compIdx', 0)),
        'created_at': datetime.now().isoformat()
    }


def safe_int(value, default=0) -> int:
    """안전하게 정수로 변환"""
    try:
        if isinstance(value, str):
            value = value.replace(',', '').replace('<', '').strip()
        return int(float(value))
    except (ValueError, TypeError):
        return default


def safe_float(value, default=0.0) -> float:
    """안전하게 실수로 변환"""
    try:
        if isinstance(value, str):
            value = value.replace(',', '').strip()
        return float(value)
    except (ValueError, TypeError):
        return default
