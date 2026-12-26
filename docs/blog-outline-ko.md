# 블로그 초안 개요 (Velog / Tistory용)

- **제목 후보 1:** API 키·가입 없이 쓰는 한국 주식·DART 공시 MCP 서버 구축기 (aikstockdata.com)
- **제목 후보 2:** 왜 나는 실시간 API 대신 하루 한 번 정적 JSON + 원격 MCP를 선택했나
- **타깃 키워드:** 한국 주식 데이터 무료 API, DART 공시 접수 시각, KRX MCP 서버, Claude 주식 연동

## 본문 구조 (H2)

1. **왜 만들었나: 기존 한국 주식 데이터의 세 가지 장벽**
   - 공식 API(OpenDART·금융위) 키 발급 장벽
   - OpenDART 공시검색 API에 없는 **접수 시각(`HH:MM`)** 문제 (`pre_open` / `intraday` / `after_close` 구분 불가 시 당일 종가 오판)
   - 결측값과 `0`을 구분하지 못하는 스키마
2. **아키텍처: 정적 JSON 발행 + 무상태 원격 MCP**
   - 매 거래일 18:30 KST 전후 일괄 발행 → CDN 캐시(`Access-Control-Allow-Origin: *`)
   - 원격 Streamable HTTP MCP(https://mcp.aikstockdata.com/mcp)로 12개 읽기 전용 도구 제공
   - 장점: 서버 유지비·쿼터 걱정 없이 키리스·무가입 연결
3. **데이터 정직성 설계: `null` vs `0`, `stale` 상태 공개**
   - 모르는 값을 `0`으로 채우지 않기
   - `index.json`에 `coverage`와 신선도 상태(`stale`)를 계산값으로 노출
   - 실패·정정 로그를 숨기지 않는 운영 원칙
4. **공공데이터 한계와 이용 조건 투명화**
   - 시세는 실시간이 아닌 금융위 T+1 확정 종가
   - 코드는 MIT, 데이터는 출처 표기 비영리 이용(`aiksd-public-1.1`)
5. **10초 체험 코드 (링크 연결)**
   - `examples/disclosures_watch.py`, `examples/curl_recipes.sh` 실행 예시
   - Claude/Cursor/VS Code 원격 MCP 주소 붙여넣기

## 본문 내 자연스러운 링크

- 서비스 홈: https://aikstockdata.com/
- 데이터 카탈로그: https://aikstockdata.com/data/public/index.json
- 공시 데이터: https://aikstockdata.com/data/public/disclosures.json
- GitHub 저장소(MIT): https://github.com/na77tech-creator/aikstockdata
