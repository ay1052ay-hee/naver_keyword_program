"""
네이버 검색광고 API 연동 모듈
"""
import json
import hashlib
import hmac
import base64
import time
import requests
from typing import List, Dict, Optional


class NaverSearchAdAPI:
    """네이버 검색광고 API 클래스"""

    BASE_URL = "https://api.naver.com"

    def __init__(self, client_id: str, client_secret: str, customer_id: str):
        """
        초기화

        Args:
            client_id: API 클라이언트 ID
            client_secret: API 클라이언트 시크릿
            customer_id: 고객 ID
        """
        self.client_id = client_id
        self.client_secret = client_secret
        self.customer_id = customer_id

    def _generate_signature(self, timestamp: str, method: str, uri: str) -> str:
        """
        API 요청 서명 생성

        Args:
            timestamp: 타임스탬프
            method: HTTP 메소드
            uri: 요청 URI

        Returns:
            생성된 서명
        """
        message = f"{timestamp}.{method}.{uri}"
        signature = hmac.new(
            self.client_secret.encode('utf-8'),
            message.encode('utf-8'),
            hashlib.sha256
        ).digest()
        return base64.b64encode(signature).decode('utf-8')

    def get_keyword_search_volume(self, keywords: List[str]) -> List[Dict]:
        """
        키워드 검색량 조회

        Args:
            keywords: 검색할 키워드 리스트

        Returns:
            검색량 정보 리스트
        """
        uri = "/keywordstool"
        method = "GET"
        timestamp = str(int(time.time() * 1000))

        headers = {
            "X-Timestamp": timestamp,
            "X-API-KEY": self.client_id,
            "X-Customer": self.customer_id,
            "X-Signature": self._generate_signature(timestamp, method, uri)
        }

        results = []

        # 네이버 API는 한 번에 최대 5개의 키워드만 조회 가능
        batch_size = 5
        for i in range(0, len(keywords), batch_size):
            batch = keywords[i:i + batch_size]

            params = {
                "hintKeywords": ",".join(batch),
                "showDetail": "1"
            }

            try:
                response = requests.get(
                    f"{self.BASE_URL}{uri}",
                    headers=headers,
                    params=params,
                    timeout=10
                )

                if response.status_code == 200:
                    data = response.json()
                    if "keywordList" in data:
                        results.extend(data["keywordList"])
                else:
                    # 에러 발생 시 키워드별로 에러 정보 추가
                    for keyword in batch:
                        results.append({
                            "relKeyword": keyword,
                            "monthlyPcQcCnt": "API 에러",
                            "monthlyMobileQcCnt": "API 에러",
                            "monthlyAvePcClkCnt": "API 에러",
                            "monthlyAveMobileClkCnt": "API 에러",
                            "monthlyAvePcCtr": "API 에러",
                            "monthlyAveMobileCtr": "API 에러",
                            "plAvgDepth": "API 에러",
                            "compIdx": "API 에러",
                            "error": f"Status {response.status_code}"
                        })

            except Exception as e:
                # 예외 발생 시 키워드별로 에러 정보 추가
                for keyword in batch:
                    results.append({
                        "relKeyword": keyword,
                        "monthlyPcQcCnt": "에러",
                        "monthlyMobileQcCnt": "에러",
                        "monthlyAvePcClkCnt": "에러",
                        "monthlyAveMobileClkCnt": "에러",
                        "monthlyAvePcCtr": "에러",
                        "monthlyAveMobileCtr": "에러",
                        "plAvgDepth": "에러",
                        "compIdx": "에러",
                        "error": str(e)
                    })

            # API 요청 간격 (Rate Limiting 방지)
            time.sleep(0.1)

        return results

    @staticmethod
    def load_config(config_path: str = "config.json") -> Optional['NaverSearchAdAPI']:
        """
        설정 파일에서 API 인스턴스 생성

        Args:
            config_path: 설정 파일 경로

        Returns:
            NaverSearchAdAPI 인스턴스 또는 None
        """
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)

            naver_config = config.get('naver_api', {})
            return NaverSearchAdAPI(
                client_id=naver_config.get('client_id', ''),
                client_secret=naver_config.get('client_secret', ''),
                customer_id=naver_config.get('customer_id', '')
            )
        except Exception as e:
            print(f"설정 파일 로드 실패: {e}")
            return None
