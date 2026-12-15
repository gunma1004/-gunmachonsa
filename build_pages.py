import os
import json
import hashlib
import urllib.parse

BASE_URL = "https://gunmachonsa.shop"
BRAND_NAME = "건마천사"

KEYWORDS = ["마사지"]

LOCAL_CONTEXT_POOL = [
    {
        "zone": "역세권 및 업무지구 중심 생활권",
        "lead": "평일 저녁 퇴근길 피로 해소를 위해 인근 지역 마사지 정보를 찾는 직장인 및 거주 비중이 높은 권역입니다.",
        "care_focus": "장시간 책상 앞 업무로 뭉친 승모근·어깨와 하체 피로를 중심으로 코스별 구성을 비교해 볼 수 있습니다."
    },
    {
        "zone": "대단지 아파트 및 주거 밀집 권역",
        "lead": "생활 편의시설과 주거 단지가 어우러져 집 근처 마사지 및 테라피 안내 수요가 꾸준한 지역입니다.",
        "care_focus": "건식·아로마·스웨디시 등 코스 특성과 이용 시간을 미리 확인한 뒤 편리하게 안내받으실 수 있습니다."
    },
    {
        "zone": "상업·문화 및 복합 상권 생활권",
        "lead": "유동 인구가 많고 접근성이 좋아 낮과 저녁 시간대 모두 지역 마사지 정보를 찾는 방문객이 많은 권역입니다.",
        "care_focus": "60분·90분·120분 등 시간대별 코스와 기준 요금을 사전에 파악할 수 있도록 정리했습니다."
    },
    {
        "zone": "교통 요충지 및 인접 생활권",
        "lead": "주요 간선도로와 대중교통이 연결되어 이동 중 피로를 풀기 위한 지역 마사지 안내 수요가 이어지는 곳입니다.",
        "care_focus": "위치와 코스 구성을 한눈에 비교해 본인에게 맞는 관리 유형을 선택하기 좋습니다."
    },
    {
        "zone": "신도시 및 계획 주거 생활권",
        "lead": "쾌적한 상권과 주거 환경이 조성되어 쾌적하고 정돈된 지역 마사지 정보를 선호하는 권역입니다.",
        "care_focus": "프로그램별 특징과 정찰 기준 요금을 투명하게 안내하여 처음 이용하는 분들도 쉽게 비교할 수 있습니다."
    }
]

REVIEW_POOL = [
    ("김*현", "전신 아로마 90분", "지역별로 코스와 기준 가격이 정리되어 있어서 비교하기 편했습니다. 어깨와 다리 피로를 푸는 데 도움이 되었어요."),
    ("이*진", "감성 스웨디시 60분", "찾고 있던 동네 기준으로 안내가 잘 되어 있어 빠르게 정보를 확인할 수 있었습니다."),
    ("박*우", "베이직 건식 90분", "시간별 요금 계산기로 미리 예산을 가늠해 보고 이용할 수 있어서 좋았습니다."),
    ("정*아", "프리미엄 전신 90분", "설명과 안내가 깔끔하게 정리되어 있어 처음 찾는 분들도 부담 없이 살펴볼 수 있습니다."),
    ("최*민", "하체·어깨 집중 120분", "오래 앉아 있어서 어깨랑 다리가 뻐근했는데 맞는 코스를 고르는 데 참고가 많이 되었습니다."),
    ("강*서", "전신 아로마 120분", "서울·경기·인천 구와 동 단위로 세분화되어 있어 우리 동네 정보만 골라 보기 편리합니다.")
]

SHOPS_DATA = [
    {
        "name": "퀸즈홈테라피",
        "phone": "0507-1280-3296",
        "desc": "체형 맞춤 피로회복 특화 프로그램 및 천연 에센셜 오일 케어 안내",
        "price": "80,000원부터~",
        "score": "4.9",
        "img": "/images/shop1.jpg"
    },
    {
        "name": "한국미인테라피",
        "phone": "0507-1280-3140",
        "desc": "일상 피로 완화에 초점을 맞춘 맞춤형 테라피 및 릴렉싱 프로그램",
        "price": "70,000원부터~",
        "score": "4.9",
        "img": "/images/shop2.jpg"
    },
    {
        "name": "오늘밤테라피",
        "phone": "0507-1280-3199",
        "desc": "건식, 전신아로마 및 감성 힐링 코스를 투명한 조건으로 안내",
        "price": "60,000원부터~",
        "score": "4.9",
        "img": "/images/shop3.jpg"
    },
    {
        "name": "주주테라피",
        "phone": "0507-1280-3197",
        "desc": "위생 관리와 스웨디시 프로그램 중심으로 구성된 힐링 서비스 안내",
        "price": "60,000원부터~",
        "score": "4.8",
        "img": "/images/shop4.jpg"
    },
    {
        "name": "기쁨테라피",
        "phone": "0507-1280-3183",
        "desc": "어깨·다리·전신 컨디션 회복을 돕는 세심한 테라피 코스 안내",
        "price": "60,000원부터~",
        "score": "4.9",
        "img": "/images/shop5.jpg"
    },
    {
        "name": "미인클럽테라피",
        "phone": "0507-1280-3180",
        "desc": "스페셜 아로마 오일과 감성 케어를 결합한 릴렉싱 프로그램",
        "price": "70,000원부터~",
        "score": "4.9",
        "img": "/images/shop6.jpg"
    }
]

REGION_DATA = {
    'seoul': {
        'name': '서울특별시',
        'districts': {
            'jongno': {'name': '종로구', 'dongs': ['청운동', '효자동', '사직동', '삼청동', '부암동', '평창동', '무악동', '교남동', '가회동', '종로1.2.3.4가동', '종로5.6가동', '이화동', '혜화동', '창신1동', '창신2동', '창신3동', '숭인1동', '숭인2동']},
            'jung': {'name': '중구', 'dongs': ['소공동', '회현동', '명동', '필동', '장충동', '광희동', '을지로동', '신당동', '다산동', '약수동', '청구동', '동화동', '황학동', '중림동']},
            'yongsan': {'name': '용산구', 'dongs': ['후암동', '용산2가동', '남영동', '청파동', '원효로1동', '원효로2동', '효창동', '용문동', '이촌1동', '이촌2동', '이태원1동', '이태원2동', '한남동', '서빙고동', '보광동']},
            'seongdong': {'name': '성동구', 'dongs': ['왕십리2동', '왕십리도선동', '마장동', '사근동', '행당1동', '행당2동', '응봉동', '금호1가동', '금호2.3가동', '금호4가동', '옥수동', '성수1가1동', '성수1가2동', '성수2가1동', '성수2가3동', '송정동', '용답동']},
            'gwangjin': {'name': '광진구', 'dongs': ['중곡1동', '중곡2동', '중곡3동', '중곡4동', '능동', '구의1동', '구의2동', '구의3동', '광장동', '자양1동', '자양2동', '자양3동', '자양4동', '화양동', '군자동']},
            'dongdaemun': {'name': '동대문구', 'dongs': ['신설동', '용두동', '제기동', '전농1동', '전농2동', '답십리1동', '답십리2동', '장안1동', '장안2동', '청량리동', '회기동', '휘경1동', '휘경2동', '이문1동', '이문2동']},
            'jungnang': {'name': '중랑구', 'dongs': ['면목본동', '면목2동', '면목3.4동', '면목5동', '면목7동', '상봉1동', '상봉2동', '중화1동', '중화2동', '묵1동', '묵2동', '망우본동', '망우3동', '신내1동', '신내2동']},
            'seongbuk': {'name': '성북구', 'dongs': ['성북동', '삼선동', '동선동', '돈암1동', '돈암2동', '안암동', '보문동', '정릉1동', '정릉2동', '정릉3동', '정릉4동', '길음1동', '길음2동', '종암동', '월곡1동', '월곡2동', '장위1동', '장위2동', '장위3동', '석관동']},
            'gangbuk': {'name': '강북구', 'dongs': ['삼양동', '미아동', '송중동', '송천동', '삼각산동', '번1동', '번2동', '번3동', '수유1동', '수유2동', '수유3동', '우이동', '인수동']},
            'dobong': {'name': '도봉구', 'dongs': ['창1동', '창2동', '창3동', '창4동', '창5동', '도봉1동', '도봉2동', '쌍문1동', '쌍문2동', '쌍문3동', '쌍문4동', '방학1동', '방학2동', '방학3동']},
            'nowon': {'name': '노원구', 'dongs': ['상계1동', '상계2동', '상계3.4동', '상계5동', '상계6.7동', '상계8동', '상계9동', '상계10동', '중계본동', '중계1동', '중계2.3동', '중계4동', '하계1동', '하계2동', '공릉1동', '공릉2동']},
            'eunpyeong': {'name': '은평구', 'dongs': ['불광1동', '불광2동', '갈현1동', '갈현2동', '구산동', '대조동', '응암1동', '응암2동', '응암3동', '역촌동', '신사1동', '신사2동', '증산동', '수색동', '진관동']},
            'seodaemun': {'name': '서대문구', 'dongs': ['천연동', '북아현동', '충현동', '신촌동', '연희동', '홍제1동', '홍제2동', '홍제3동', '홍은1동', '홍은2동', '남가좌1동', '남가좌2동', '북가좌1동', '북가좌2동']},
            'mapo': {'name': '마포구', 'dongs': ['공덕동', '아현동', '도화동', '용강동', '대흥동', '염리동', '신수동', '서교동', '합정동', '망원1동', '망원2동', '연남동', '성산1동', '성산2동', '상암동']},
            'yangcheon': {'name': '양천구', 'dongs': ['목1동', '목2동', '목3동', '목4동', '목5동', '신월1동', '신월2동', '신월3동', '신월4동', '신월5동', '신월6동', '신월7동', '신정1동', '신정2동', '신정3동', '신정4동', '신정6동', '신정7동']},
            'gangseo': {'name': '강서구', 'dongs': ['등촌1동', '등촌2동', '등촌3동', '화곡본동', '화곡1동', '화곡2동', '화곡3동', '화곡4동', '화곡8동', '우장산동', '가양1동', '가양2동', '가양3동', '발산1동', '공항동', '방화1동', '방화2동', '방화3동']},
            'guro': {'name': '구로구', 'dongs': ['신도림동', '구로1동', '구로2동', '구로3동', '구로4동', '구로5동', '가리봉동', '고척1동', '고척2동', '개봉1동', '개봉2동', '개봉3동', '오류1동', '오류2동', '수궁동']},
            'geumcheon': {'name': '금천구', 'dongs': ['가산동', '독산1동', '독산2동', '독산3동', '독산4동', '시흥1동', '시흥2동', '시흥3동', '시흥4동', '시흥5동']},
            'yeongdeungpo': {'name': '영등포구', 'dongs': ['영등포본동', '영등포동', '여의동', '당산1동', '당산2동', '도림동', '문래동', '양평1동', '양평2동', '신길1동', '신길3동', '신길4동', '신길5동', '신길6동', '신길7동', '대림1동', '대림2동', '대림3동']},
            'dongjak': {'name': '동작구', 'dongs': ['노량진1동', '노량진2동', '상도1동', '상도2동', '상도3동', '상도4동', '흑석동', '사당1동', '사당2동', '사당3동', '사당4동', '사당5동', '대방동', '신대방1동', '신대방2동']},
            'gwanak': {'name': '관악구', 'dongs': ['보라매동', '청림동', '성현동', '행운동', '낙성대동', '청룡동', '은천동', '상현동', '서원동', '신원동', '서림동', '신사동', '난향동', '조원동', '대학동', '난곡동', '삼성동', '미성동']},
            'seocho': {'name': '서초구', 'dongs': ['서초1동', '서초2동', '서초3동', '서초4동', '잠원동', '반포본동', '반포1동', '반포2동', '반포3동', '반포4동', '방배본동', '방배1동', '방배2동', '방배3동', '방배4동', '양재1동', '양재2동', '내곡동']},
            'gangnam': {'name': '강남구', 'dongs': ['역삼1동', '역삼2동', '개포1동', '개포2동', '개포4동', '청담동', '삼성1동', '삼성2동', '대치1동', '대치2동', '대치4동', '신사동', '논현1동', '논현2동', '압구정동', '세곡동', '자곡동', '일원동', '수서동', '도곡1동', '도곡2동']},
            'songpa': {'name': '송파구', 'dongs': ['잠실본동', '잠실2동', '잠실3동', '잠실4동', '잠실6동', '잠실7동', '풍납1동', '풍납2동', '거여1동', '거여2동', '마천1동', '마천2동', '방이1동', '방이2동', '오륜동', '오금동', '송파1동', '송파2동', '석촌동', '삼전동', '가락본동', '가락1동', '가락2동', '문정1동', '문정2동', '장지동', '위례동', '잠실동']},
            'gangdong': {'name': '강동구', 'dongs': ['강일동', '상일1동', '상일2동', '명일1동', '명일2동', '고덕1동', '고덕2동', '암사1동', '암사2동', '암사3동', '천호1동', '천호2동', '천호3동', '성내1동', '성내2동', '성내3동', '둔촌1동', '둔촌2동']}
        }
    },
    'gyeonggi': {
        'name': '경기도',
        'districts': {
            'suwon_jangan': {'name': '수원시 장안구', 'dongs': ['파장동', '정자1동', '정자2동', '정자3동', '영화동', '송죽동', '조원1동', '조원2동', '율천동']},
            'suwon_gwonseon': {'name': '수원시 권선구', 'dongs': ['세류1동', '세류2동', '세류3동', '권선1동', '권선2동', '곡선동', '평동', '호매실동', '서둔동', '금곡동']},
            'suwon_paldal': {'name': '수원시 팔달구', 'dongs': ['매교동', '매산동', '고등동', '화서1동', '화서2동', '지동', '우만1동', '우만2동', '인계동']},
            'suwon_yeongtong': {'name': '수원시 영통구', 'dongs': ['매탄1동', '매탄2동', '매탄3동', '매탄4동', '원천동', '영통1동', '영통2동', '영통3동', '망포1동', '망포2동', '광교1동', '광교2동']},
            'seongnam_bundang': {'name': '성남시 분당구', 'dongs': ['분당동', '수내동', '정자동', '서현동', '이매동', '야탑동', '금곡동', '구미동', '판교동', '삼평동', '백현동', '운중동']},
            'goyang_ilsandong': {'name': '고양시 일산동구', 'dongs': ['식사동', '중산동', '정발산동', '풍산동', '백석동', '마두동', '장항동', '고봉동']},
            'yongin_suji': {'name': '용인시 수지구', 'dongs': ['풍덕천동', '신봉동', '죽전동', '동천동', '상현동', '성복동']},
            'bucheon_wonmi': {'name': '부천시 원미구', 'dongs': ['심곡동', '원미동', '소사동', '역곡동', '중동', '상동', '약대동']},
            'anyang_dongan': {'name': '안양시 동안구', 'dongs': ['비산동', '관양동', '평촌동', '호계동', '범계동', '달안동', '부흥동', '귀인동']},
            'hanam': {'name': '하남시', 'dongs': ['신장동', '덕풍동', '망월동', '풍산동', '미사동', '감일동', '위례동']},
            'gimpo': {'name': '김포시', 'dongs': ['사우동', '풍무동', '장기동', '구래동', '마산동', '운양동', '고촌읍']},
            'hwaseong': {'name': '화성시', 'dongs': ['봉담읍', '향남읍', '병점동', '반월동', '동탄동', '새솔동']}
        }
    },
    'incheon': {
        'name': '인천광역시',
        'districts': {
            'yeonsu': {'name': '연수구', 'dongs': ['옥련동', '선학동', '연수동', '청학동', '동춘동', '송도1동', '송도2동', '송도3동', '송도4동', '송도5동']},
            'namdong': {'name': '남동구', 'dongs': ['구월동', '간석동', '만수동', '서창동', '논현동', '논현고잔동']},
            'bupyeong': {'name': '부평구', 'dongs': ['부평동', '산곡동', '청천동', '갈산동', '삼산동', '부개동', '십정동']},
            'gyeyang': {'name': '계양구', 'dongs': ['효성동', '계산동', '작전동', '계양동']},
            'seohae': {'name': '서구', 'dongs': ['검암경서동', '연희동', '청라1동', '청라2동', '청라3동', '가정동', '석남동', '가좌동']}
        }
    }
}

HTML_TEMPLATE = """<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="robots" content="{robots_content}">
  <meta name="Yeti" content="{robots_content}">
  <title>{page_title}</title>
  <meta name="description" content="{meta_description}">
  <link rel="canonical" href="{canonical_url}">
  
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{brand}">
  <meta property="og:title" content="{page_title}">
  <meta property="og:description" content="{meta_description}">
  <meta property="og:url" content="{canonical_url}">
  <meta property="og:image" content="https://gunmachonsa.shop/images/gallery1.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="alternate" type="application/rss+xml" title="건마천사 지역 안내" href="/rss.xml">

  <script type="application/ld+json">
{json_ld}
  </script>

  <style>
    :root {{
      --bg-dark: #0f1218;
      --card-bg: #171c26;
      --card-inner: #12161e;
      --card-border: #273042;
      --text-main: #f1f5f9;
      --text-muted: #94a3b8;
      --accent-blue: #38bdf8;
      --accent-blue-hover: #0ea5e9;
      --star-color: #f59e0b;
      --font-family: -apple-system, BlinkMacSystemFont, "Apple SD Gothic Neo", "Pretendard", Roboto, "Noto Sans KR", sans-serif;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{ background-color: var(--bg-dark); color: var(--text-main); font-family: var(--font-family); line-height: 1.65; }}
    a {{ color: inherit; text-decoration: none; }}
    .wrap {{ max-width: 1040px; margin: 0 auto; padding: 0 16px; }}
    header.top {{ border-bottom: 1px solid var(--card-border); background: rgba(15, 18, 24, 0.96); position: sticky; top: 0; z-index: 100; backdrop-filter: blur(8px); }}
    .header-row {{ display: flex; align-items: center; justify-content: space-between; height: 64px; }}
    .brand {{ font-size: 1.4rem; font-weight: 800; letter-spacing: -0.5px; color: #fff; }}
    .brand span {{ color: var(--accent-blue); }}
    .nav {{ display: flex; gap: 14px; font-size: 0.9rem; font-weight: 600; }}
    .page-head {{ padding: 24px 0 16px; }}
    .breadcrumbs {{ font-size: 0.82rem; color: var(--text-muted); margin-bottom: 8px; }}
    .breadcrumbs a:hover {{ text-decoration: underline; color: var(--accent-blue); }}
    .title-line h1 {{ font-size: 1.65rem; font-weight: 800; margin-bottom: 6px; }}
    .page-description {{ font-size: 0.93rem; color: var(--text-muted); }}
    .star-summary-bar {{ display: inline-flex; align-items: center; gap: 8px; background: var(--card-inner); border: 1px solid var(--card-border); padding: 6px 14px; border-radius: 20px; font-size: 0.85rem; margin-top: 10px; flex-wrap: wrap; }}
    .star-summary-bar .stars {{ color: var(--star-color); font-weight: bold; }}
    
    .search-box {{ display:flex; gap:8px; margin:16px 0 4px; }} .search-box input {{ flex:1; background:var(--card-inner); border:1px solid var(--card-border); color:#fff; padding:11px 14px; border-radius:8px; font-size:0.95rem; }} .search-box button {{ background:var(--accent-blue); color:#0b111a; border:0; padding:11px 18px; border-radius:8px; font-weight:800; cursor:pointer; }}
    .tags {{ display: flex; flex-wrap: wrap; gap: 8px; margin: 16px 0 24px; }}
    .tag {{ background: var(--card-inner); border: 1px solid var(--card-border); padding: 6px 14px; border-radius: 20px; font-size: 0.85rem; transition: 0.2s; }}
    .tag:hover {{ border-color: var(--accent-blue); color: #0b111a; background: var(--accent-blue); font-weight: 700; }}

    .calc-box {{ background: var(--card-bg); border: 1px solid var(--accent-blue); border-radius: 12px; padding: 18px; margin: 16px 0 20px; }}
    .calc-box h2 {{ font-size: 1.1rem; margin-bottom: 10px; color: var(--accent-blue); }}
    .calc-grid {{ display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 10px; align-items: center; }}
    .calc-grid select {{ width: 100%; background: var(--card-inner); border: 1px solid var(--card-border); color: #fff; padding: 9px; border-radius: 8px; font-size: 0.88rem; }}
    .calc-result {{ background: var(--card-inner); border: 1px solid var(--card-border); padding: 10px 14px; border-radius: 8px; text-align: right; }}
    .calc-result span {{ display: block; font-size: 0.76rem; color: var(--text-muted); }}
    .calc-result strong {{ font-size: 1.2rem; color: var(--accent-blue); }}

    .panel {{ background: var(--card-bg); border: 1px solid var(--card-border); border-radius: 12px; padding: 24px; margin-bottom: 20px; }}
    .panel h2 {{ font-size: 1.22rem; font-weight: 700; margin-bottom: 16px; color: #fff; }}
    
    .shop-list {{ display: flex; flex-direction: column; gap: 14px; }}
    .shop-card-item {{ background: var(--card-inner); border: 1px solid var(--card-border); border-radius: 12px; padding: 16px; display: flex; gap: 16px; align-items: center; transition: 0.2s; }}
    .shop-card-item:hover {{ border-color: var(--accent-blue); transform: translateY(-2px); }}
    .shop-card-item img {{ width: 120px; height: 120px; object-fit: cover; border-radius: 8px; flex-shrink: 0; }}
    .shop-card-info {{ flex: 1; min-width: 0; }}
    .shop-card-info h3 {{ font-size: 1.1rem; font-weight: 800; color: #fff; margin-bottom: 4px; display: flex; align-items: center; gap: 8px; }}
    .shop-card-info p {{ font-size: 0.86rem; color: var(--text-muted); margin-bottom: 10px; line-height: 1.45; }}
    .shop-card-bottom {{ display: flex; justify-content: space-between; align-items: center; }}
    .shop-card-bottom .price {{ color: var(--star-color); font-weight: 800; font-size: 1rem; }}
    .call-btn-mini {{ background: var(--accent-blue); color: #0b111a; padding: 8px 16px; border-radius: 6px; font-size: 0.85rem; font-weight: 800; }}
    .call-btn-mini:hover {{ background: var(--accent-blue-hover); }}

    .type-box {{ background: var(--card-inner); border: 1px solid var(--card-border); padding: 16px; border-radius: 8px; margin-bottom: 12px; }}
    .type-box h3 {{ color: var(--accent-blue); font-size: 1rem; margin-bottom: 6px; }}
    .type-box p {{ font-size: 0.89rem; color: #cbd5e1; line-height: 1.55; }}

    details.faq-item {{ background: var(--card-inner); border: 1px solid var(--card-border); border-radius: 8px; padding: 14px 16px; margin-bottom: 10px; cursor: pointer; }}
    details.faq-item summary {{ font-weight: 700; color: #fff; font-size: 0.92rem; list-style: none; display: flex; justify-content: space-between; align-items: center; }}
    details.faq-item summary::after {{ content: "+"; color: var(--accent-blue); font-size: 1.2rem; }}
    details.faq-item[open] summary::after {{ content: "−"; }}
    details.faq-item p {{ margin-top: 10px; padding-top: 10px; border-top: 1px solid var(--card-border); font-size: 0.87rem; color: var(--text-muted); }}

    .review-item {{ background: var(--card-inner); border: 1px solid var(--card-border); border-radius: 8px; padding: 14px; margin-bottom: 10px; }}
    .review-top {{ display: flex; justify-content: space-between; font-size: 0.85rem; margin-bottom: 6px; }}
    .review-top strong {{ color: #fff; }}
    .review-stars {{ color: var(--star-color); font-weight: bold; }}
    .review-item p {{ font-size: 0.86rem; color: #cbd5e1; line-height: 1.5; }}

    .map-frame {{ width: 100%; height: 320px; border: 0; border-radius: 8px; margin-top: 12px; }}
    footer {{ border-top: 1px solid var(--card-border); padding: 30px 0; text-align: center; color: var(--text-muted); font-size: 0.85rem; margin-top: 40px; }}
    .biz-info {{ margin-top: 10px; line-height: 1.75; color: var(--text-muted); font-size: 0.82rem; }}
    .biz-info span {{ display: inline-block; margin: 0 8px; }}
    .mobile-call-bar {{ display:none; }}
    @media (max-width: 768px) {{
      .mobile-call-bar {{ display:flex; position:fixed; left:0; right:0; bottom:0; z-index:200; background:#0b111a; border-top:1px solid var(--card-border); padding:10px 12px calc(10px + env(safe-area-inset-bottom)); gap:10px; }}
      .mobile-call-bar a {{ flex:1; text-align:center; padding:12px; border-radius:8px; font-weight:800; }}
      .mobile-call-bar .call {{ background:var(--accent-blue); color:#0b111a; }}
      .mobile-call-bar .list {{ background:var(--card-inner); color:#fff; border:1px solid var(--card-border); }}
      body {{ padding-bottom:76px; }}
      .calc-grid {{ grid-template-columns: 1fr; }}
      .shop-card-item {{ flex-direction: column; align-items: flex-start; }}
      .shop-card-item img {{ width: 100%; height: 160px; }}
    }}
  </style>
</head>
<body>
  <header class="top">
    <div class="wrap header-row">
      <a class="brand" href="/">건마<span>천사.</span></a>
      <nav class="nav">
        <a href="/">메인 홈</a>
        <a href="/region/seoul/">서울</a>
        <a href="/region/gyeonggi/">경기</a>
        <a href="/region/incheon/">인천</a>
      </nav>
    </div>
  </header>

  <main id="main">
    <div class="wrap">
      <div class="page-head">
        <div class="breadcrumbs">{breadcrumbs}</div>
        <div class="title-line">
          <h1>{page_title_h1}</h1>
          <p class="page-description">{location_title} 지역 {keyword} 정보를 안내하는 마사지 플랫폼 건마천사입니다. 코스별 기준 요금과 지역 특징을 확인하세요.</p>
        </div>
        <div class="star-summary-bar">
          <span class="stars">지역 안내</span>
          <span>|</span>
          <span>생활권 유형: <strong>{zone_label}</strong></span>
          <span>|</span>
          <span style="color: var(--accent-blue);">건마천사 지역 안내</span>
        </div>
      </div>

      {tag_section}

      <!-- 인터랙티브 요금 시뮬레이터 -->
      <section class="calc-box">
        <h2>{location_title} {keyword} 기준 요금 확인</h2>
        <div class="calc-grid">
          <select id="courseType" onchange="calcPrice()">
            <option value="60000">베이직 건식 코스</option>
            <option value="70000">전신 아로마 코스</option>
            <option value="90000">감성 스웨디시 코스</option>
            <option value="100000">하체·어깨 집중 케어</option>
            <option value="140000">프리미엄 전신 코스</option>
          </select>
          <select id="courseTime" onchange="calcPrice()">
            <option value="0">60분 기본 코스</option>
            <option value="20000">90분 집중 코스 (+2만원)</option>
            <option value="40000">120분 풀케어 코스 (+4만원)</option>
          </select>
          <div class="calc-result">
            <span>{location_title} 안내 기준 금액</span>
            <strong id="totalPriceDisplay">60,000원</strong>
          </div>
        </div>
      </section>

      <!-- 지역 생활권 맞춤 특징 -->
      <section class="panel">
        <h2>{location_title} 지역 특성 및 {keyword} 안내</h2>
        <div class="type-box">
          <h3>📍 {location_title} 권역 안내 — {zone_label}</h3>
          <p>{zone_lead} 건마천사에서는 해당 권역 이용자들이 자주 찾는 코스와 시간대 정보를 정리해 제공합니다.</p>
        </div>
        <div class="type-box">
          <h3>📍 {location_title} 코스 선택 포인트</h3>
          <p>{zone_care_focus} 세부 일정과 코스 구성은 안내 번호를 통해 직접 확인하실 수 있습니다.</p>
        </div>
      </section>

      <!-- 제휴업체 목록 -->
      <section class="panel" id="shops">
        <h2>{location_title} {keyword} 제휴 안내 목록 (6곳)</h2>
        <p style="color:var(--text-muted);font-size:0.88rem;margin-bottom:12px;">아래 업체는 지역 공통 제휴 안내입니다. 실제 위치와 예약 가능 시간은 상담 시 확인해 주세요.</p>
        <div class="shop-list">
          {shop_cards_html}
        </div>
      </section>

      <!-- 지역 맞춤형 이용 후기 -->
      <section class="panel">
        <h2>{location_title} 이용 전 확인 사항</h2>
        {reviews_html}
      </section>

      <!-- 인터랙티브 FAQ -->
      <section class="panel">
        <h2>{location_title} 자주 묻는 질문</h2>
        {faq_html}
      </section>

      <!-- 지도 -->
      <section class="panel">
        <h2>{location_title} 위치 지도</h2>
        <iframe class="map-frame" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={map_query}&output=embed" title="{location_title} 지도"></iframe>
      </section>
    </div>
  </main>

  <footer>
    <div class="wrap">
      <p>© 2026 {brand} (gunmachonsa.shop). All Rights Reserved.</p>
      <div class="biz-info">
        <span>상호명: (주)에이치아이행복지킴이</span>
        <span>대표자: 최이정</span>
        <span>사업장주소: 서울 영등포구 당산로41길 11 (당산동4가, 당산 SK V1 center) 414-1</span><br>
        <span>연락처: 02-1599-9746</span>
        <span>사업자등록번호: 803-81-00107</span>
        <span>통신판매업신고번호: 2021-서울영등포-0841</span><br>
        <span>대표자 이메일: happyloanstar@gmail.com</span><br>
        <span><a href="https://pf.kakao.com/_AmzDX" target="_blank" rel="noopener">카카오 채널</a></span><span><a href="/privacy/">개인정보처리방침</a></span><span><a href="/terms/">이용약관</a></span>
      </div>
    </div>
  </footer>

  <div class="mobile-call-bar"><a class="list" href="#shops">업체 목록</a><a class="call" href="tel:0507-1280-3296">전화 상담</a></div>
  <script>
    function calcPrice() {{
      const base = parseInt(document.getElementById('courseType').value, 10);
      const add = parseInt(document.getElementById('courseTime').value, 10);
      document.getElementById('totalPriceDisplay').textContent = (base + add).toLocaleString('ko-KR') + '원';
    }}
  </script>
</body>
</html>
"""

def get_deterministic_seed(text):
    return int(hashlib.md5(text.encode('utf-8')).hexdigest(), 16)

def generate_shop_cards(location_name, keyword, seed):
    offset = seed % len(SHOPS_DATA)
    ordered_shops = SHOPS_DATA[offset:] + SHOPS_DATA[:offset]
    cards = []
    for shop in ordered_shops:
        card = f"""
        <div class="shop-card-item">
          <img src="{shop['img']}" alt="{shop['name']} 안내 이미지">
          <div class="shop-card-info">
            <h3>{shop['name']}</h3>
            <p>{shop['desc']}</p>
            <div class="shop-card-bottom">
              <span class="price">{shop['price']}</span>
              <a class="call-btn-mini" href="tel:{shop['phone']}">상담연결 {shop['phone']}</a>
            </div>
          </div>
        </div>
        """
        cards.append(card)
    return "".join(cards)

def generate_reviews_html(location_name, seed):
    items = [
        ("위치와 이동 시간", "상담 시 실제 위치와 도착 가능 시간을 먼저 확인하세요."),
        ("코스와 총 요금", "코스 시간, 기준 요금 외 추가 비용이 있는지 확인하세요."),
        ("예약 변경·취소", "예약 변경과 취소 가능 시간을 미리 확인하세요."),
        ("컨디션 전달", "집중 관리가 필요한 부위와 피해야 할 부위를 상담 시 알려 주세요."),
    ]
    return "".join(f'<div class="review-item"><div class="review-top"><strong>{t}</strong></div><p>{d}</p></div>' for t, d in items)

def generate_faq_html(location_name, level):
    if level == "home":
        qs = [("지역은 어떻게 찾나요?", "상단 검색창에 구나 동 이름을 입력하거나 서울·경기·인천 메뉴에서 지역을 선택하세요."),
              ("요금은 확정 금액인가요?", "요금 계산기는 기준 금액 안내입니다. 실제 금액은 업체와 코스에 따라 상담 시 확인하세요.")]
    elif level == "region":
        qs = [(f"{location_name} 하위 지역은 어디인가요?", "이 페이지의 지역 태그에서 구·시 단위 페이지로 이동할 수 있습니다."),
              ("업체 위치는 어디인가요?", "제휴 업체의 실제 위치와 예약 가능 시간은 상담 전화로 확인하세요.")]
    elif level == "district":
        qs = [(f"{location_name} 동별 페이지는 어떻게 보나요?", "이 페이지의 동 태그를 선택하면 동 단위 안내로 이동합니다."),
              ("코스와 요금은 어떻게 비교하나요?", "상단 요금 계산기에서 기준 금액을 확인하고, 세부 조건은 업체 상담 시 확인하세요.")]
    else:
        qs = [(f"{location_name}에서 상담할 때 무엇을 확인해야 하나요?", "실제 위치, 도착 가능 시간, 코스 총 요금을 먼저 확인하세요."),
              ("인근 동 정보도 볼 수 있나요?", "페이지 상단의 인근 동 링크에서 같은 구의 다른 동 안내로 이동할 수 있습니다.")]
    return "".join(f'<details class="faq-item"{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(qs))

def build_json_ld(brand, page_title_h1, meta_description, canonical_url, location_title, breadcrumb_items):
    breadcrumb_list = [
        {"@type": "ListItem", "position": idx, "name": name, "item": url}
        for idx, (name, url) in enumerate(breadcrumb_items, start=1)
    ]
    graph_data = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "@id": f"{canonical_url}#webpage",
                "url": canonical_url,
                "name": page_title_h1,
                "description": meta_description,
                "inLanguage": "ko-KR"
            },
            {
                "@type": "BreadcrumbList",
                "@id": f"{canonical_url}#breadcrumb",
                "itemListElement": breadcrumb_list
            },
            {
                "@type": "HealthAndBeautyBusiness",
                "@id": f"{canonical_url}#business",
                "name": f"{page_title_h1} - {brand}",
                "description": meta_description,
                "url": canonical_url,
                "areaServed": location_title,
                "priceRange": "60,000원 ~ 180,000원"
            }
        ]
    }
    return json.dumps(graph_data, ensure_ascii=False, indent=2)

def make_page(path, html_content):
    os.makedirs(path, exist_ok=True)
    with open(os.path.join(path, "index.html"), "w", encoding="utf-8") as f:
        f.write(html_content)

urls = [f"{BASE_URL}/"]

for reg_key, reg_val in REGION_DATA.items():
    reg_name = reg_val['name']
    seed = get_deterministic_seed(reg_name)
    kw = KEYWORDS[seed % len(KEYWORDS)]
    ctx = LOCAL_CONTEXT_POOL[seed % len(LOCAL_CONTEXT_POOL)]

    reg_dir = os.path.join("region", reg_key)
    reg_url = f"{BASE_URL}/region/{reg_key}/"
    urls.append(reg_url)

    p_title = f"{reg_name} 지역 {kw} | {BRAND_NAME}"
    m_desc = f"{reg_name} 지역 {kw} 정보를 제공하는 마사지 플랫폼 {BRAND_NAME}. 코스와 기준 요금을 한눈에 확인하세요."
    p_h1 = f"{reg_name} {kw} 플랫폼 안내"

    dist_tags = "".join([f'<a class="tag" href="/region/{reg_key}/{d_key}/">{d_val["name"]}</a>' for d_key, d_val in reg_val['districts'].items()])
    bc_items = [("홈", f"{BASE_URL}/"), (reg_name, reg_url)]

    make_page(reg_dir, HTML_TEMPLATE.format(
        brand=BRAND_NAME,
        robots_content="index,follow,max-image-preview:large",
        faq_html=generate_faq_html(reg_name, "region"),
        map_query=urllib.parse.quote(reg_name),
        page_title=p_title,
        page_title_h1=p_h1,
        meta_description=m_desc,
        canonical_url=reg_url,
        keyword=kw,
        zone_label=ctx["zone"],
        zone_lead=ctx["lead"],
        zone_care_focus=ctx["care_focus"],
        json_ld=build_json_ld(BRAND_NAME, p_h1, m_desc, reg_url, reg_name, bc_items),
        location_title=reg_name,
        breadcrumbs=f'<a href="/">홈</a> › {reg_name}',
        tag_section=f'<div class="tags">{dist_tags}</div>',
        shop_cards_html=generate_shop_cards(reg_name, kw, seed),
        reviews_html=generate_reviews_html(reg_name, seed)
    ))

    for dist_key, dist_val in reg_val['districts'].items():
        dist_name = dist_val['name']
        full_dist = f"{reg_name} {dist_name}"
        d_seed = get_deterministic_seed(full_dist)
        d_kw = KEYWORDS[d_seed % len(KEYWORDS)]
        d_ctx = LOCAL_CONTEXT_POOL[d_seed % len(LOCAL_CONTEXT_POOL)]

        dist_dir = os.path.join(reg_dir, dist_key)
        dist_url = f"{BASE_URL}/region/{reg_key}/{dist_key}/"
        urls.append(dist_url)

        p_title = f"{full_dist} {d_kw} | {BRAND_NAME}"
        m_desc = f"{full_dist} 지역 {d_kw} 플랫폼 {BRAND_NAME} 안내. 지역 특성과 코스 정보를 확인하세요."
        p_h1 = f"{full_dist} {d_kw} 안내"

        dong_tags = "".join([f'<a class="tag" href="/region/{reg_key}/{dist_key}/{urllib.parse.quote(d)}/">{d}</a>' for d in dist_val['dongs']])
        bc_items = [("홈", f"{BASE_URL}/"), (reg_name, reg_url), (dist_name, dist_url)]

        make_page(dist_dir, HTML_TEMPLATE.format(
            brand=BRAND_NAME,
            robots_content="index,follow,max-image-preview:large",
            faq_html=generate_faq_html(full_dist, "district"),
            map_query=urllib.parse.quote(full_dist),
            page_title=p_title,
            page_title_h1=p_h1,
            meta_description=m_desc,
            canonical_url=dist_url,
            keyword=d_kw,
            zone_label=d_ctx["zone"],
            zone_lead=d_ctx["lead"],
            zone_care_focus=d_ctx["care_focus"],
            json_ld=build_json_ld(BRAND_NAME, p_h1, m_desc, dist_url, full_dist, bc_items),
            location_title=full_dist,
            breadcrumbs=f'<a href="/">홈</a> › <a href="/region/{reg_key}/">{reg_name}</a> › {dist_name}',
            tag_section=f'<div class="tags">{dong_tags}</div>',
            shop_cards_html=generate_shop_cards(full_dist, d_kw, d_seed),
            reviews_html=generate_reviews_html(full_dist, d_seed)
        ))

        for dong in dist_val['dongs']:
            full_dong = f"{reg_name} {dist_name} {dong}"
            dong_seed = get_deterministic_seed(full_dong)
            dong_kw = KEYWORDS[dong_seed % len(KEYWORDS)]
            dong_ctx = LOCAL_CONTEXT_POOL[dong_seed % len(LOCAL_CONTEXT_POOL)]

            dong_dir = os.path.join(dist_dir, dong)
            dong_url = f"{BASE_URL}/region/{reg_key}/{dist_key}/{urllib.parse.quote(dong)}/"
            urls.append(dong_url)

            p_title = f"{full_dong} {dong_kw} | {BRAND_NAME}"
            m_desc = f"{full_dong} 지역 {dong_kw} 플랫폼 {BRAND_NAME} 안내. 코스 및 기준 요금 정보를 제공합니다."
            p_h1 = f"{full_dong} {dong_kw} 안내"

            bc_items = [("홈", f"{BASE_URL}/"), (reg_name, reg_url), (dist_name, dist_url), (dong, dong_url)]

            make_page(dong_dir, HTML_TEMPLATE.format(
                brand=BRAND_NAME,
                robots_content="noindex,follow",
                faq_html=generate_faq_html(full_dong, "dong"),
                map_query=urllib.parse.quote(full_dong),
                page_title=p_title,
                page_title_h1=p_h1,
                meta_description=m_desc,
                canonical_url=dong_url,
                keyword=dong_kw,
                zone_label=dong_ctx["zone"],
                zone_lead=dong_ctx["lead"],
                zone_care_focus=dong_ctx["care_focus"],
                json_ld=build_json_ld(BRAND_NAME, p_h1, m_desc, dong_url, full_dong, bc_items),
                location_title=full_dong,
                breadcrumbs=f'<a href="/">홈</a> › <a href="/region/{reg_key}/">{reg_name}</a> › <a href="/region/{reg_key}/{dist_key}/">{dist_name}</a> › {dong}',
                tag_section=f'<div class="tags">' + "".join([f'<a class="tag" href="/region/{reg_key}/{dist_key}/{urllib.parse.quote(d)}/">{d}</a>' for d in dist_val["dongs"] if d != dong]) + "</div>",
                shop_cards_html=generate_shop_cards(full_dong, dong_kw, dong_seed),
                reviews_html=generate_reviews_html(full_dong, dong_seed)
            ))

# 루트 메인 인덱스 페이지(index.html) 생성
root_seed = get_deterministic_seed(BRAND_NAME)
root_kw = KEYWORDS[root_seed % len(KEYWORDS)]
root_ctx = LOCAL_CONTEXT_POOL[root_seed % len(LOCAL_CONTEXT_POOL)]
root_tags = "".join([
    f'<a class="tag" href="/region/{r_key}/">{r_val["name"]}</a>'
    for r_key, r_val in REGION_DATA.items()
])
root_title = f"{BRAND_NAME} | 서울·경기·인천 지역별 마사지 안내"
root_desc = f"서울·경기·인천 지역 {root_kw} 및 테라피 코스와 기준 요금 정보를 안내하는 {BRAND_NAME}입니다."
root_h1 = f"{BRAND_NAME} 지역별 안내 플랫폼"

search_map = {}
for _rk, _rv in REGION_DATA.items():
    search_map[_rv["name"]] = f"/region/{_rk}/"
    for _dk, _dv in _rv["districts"].items():
        search_map[_dv["name"]] = f"/region/{_rk}/{_dk}/"
        for _dong in _dv["dongs"]:
            search_map.setdefault(_dong, f"/region/{_rk}/{_dk}/{urllib.parse.quote(_dong)}/")
            search_map[f"{_dv['name']} {_dong}"] = f"/region/{_rk}/{_dk}/{urllib.parse.quote(_dong)}/"
search_options = "".join(f'<option value="{k}"></option>' for k in search_map)
search_html = f'''<form class="search-box" onsubmit="return goRegion()"><input id="regionSearch" list="regionList" placeholder="구·동 이름으로 지역 검색 (예: 강남구, 역삼1동)" autocomplete="off"><datalist id="regionList">{search_options}</datalist><button type="submit">검색</button></form><script>const REGION_MAP={json.dumps(search_map, ensure_ascii=False)};function goRegion(){{const v=document.getElementById("regionSearch").value.trim();const u=REGION_MAP[v]||Object.entries(REGION_MAP).find(([k])=>k.includes(v))?.[1];if(u){{location.href=u;}}else{{alert("지역을 찾지 못했습니다. 구나 동 이름을 확인해 주세요.");}}return false;}}</script>'''
root_html = HTML_TEMPLATE.format(
    brand=BRAND_NAME,
    robots_content="index,follow,max-image-preview:large",
    faq_html=generate_faq_html("서울·경기·인천", "home"),
    map_query=urllib.parse.quote("서울특별시"),
    page_title=root_title,
    page_title_h1=root_h1,
    meta_description=root_desc,
    canonical_url=f"{BASE_URL}/",
    keyword=root_kw,
    zone_label=root_ctx["zone"],
    zone_lead=root_ctx["lead"],
    zone_care_focus=root_ctx["care_focus"],
    json_ld=build_json_ld(BRAND_NAME, root_h1, root_desc, f"{BASE_URL}/", "서울·경기·인천", [("홈", f"{BASE_URL}/")]),
    location_title="서울·경기·인천",
    breadcrumbs="홈",
    tag_section=search_html + f'<div class="tags">{root_tags}</div>',
    shop_cards_html=generate_shop_cards("서울·경기·인천", root_kw, root_seed),
    reviews_html=generate_reviews_html("서울·경기·인천", root_seed)
)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(root_html)

sitemap_xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    depth = u.replace(BASE_URL, "").strip("/").count("/")
    if depth >= 3:
        continue
    prio = "1.0" if u == f"{BASE_URL}/" else ("0.9" if depth <= 1 else "0.7")
    sitemap_xml.append(f"  <url><loc>{u}</loc><lastmod>2026-12-15</lastmod><priority>{prio}</priority></url>")
sitemap_xml.append('</urlset>')

with open("sitemap.xml", "w", encoding="utf-8") as f:
    f.write("\n".join(sitemap_xml))

with open("robots.txt", "w", encoding="utf-8") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n")

rss_items = []
for u in urls:
    depth = u.replace(BASE_URL, "").strip("/").count("/")
    if depth >= 3:
        continue
    rss_items.append(f"    <item><title>{BRAND_NAME} 지역 안내</title><link>{u}</link><guid>{u}</guid><pubDate>Tue, 15 Dec 2026 00:00:00 +0900</pubDate></item>")
with open("rss.xml", "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>건마천사</title><link>https://gunmachonsa.shop/</link><description>서울·경기·인천 지역별 마사지 안내</description>\n' + "\n".join(rss_items) + "\n</channel></rss>\n")

simple_page = lambda title, body: f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} | {BRAND_NAME}</title><style>body{{background:#0f1218;color:#f1f5f9;font-family:-apple-system,'Noto Sans KR',sans-serif;line-height:1.7;margin:0}}.wrap{{max-width:760px;margin:0 auto;padding:40px 16px}}a{{color:#38bdf8}}</style></head><body><div class="wrap"><h1>{title}</h1>{body}<p><a href="/">홈으로 돌아가기</a></p></div></body></html>"""
with open("404.html", "w", encoding="utf-8") as f:
    f.write(simple_page("페이지를 찾을 수 없습니다", "<p>요청하신 주소가 없거나 이동되었습니다.</p><p><a href='/region/seoul/'>서울</a> · <a href='/region/gyeonggi/'>경기</a> · <a href='/region/incheon/'>인천</a> 지역 안내에서 다시 찾아보세요.</p>"))
os.makedirs("privacy", exist_ok=True)
with open("privacy/index.html", "w", encoding="utf-8") as f:
    f.write(simple_page("개인정보처리방침", "<p>건마천사는 사이트 운영에 필요한 범위에서만 정보를 처리합니다.</p><p>전화 상담 과정에서 전달된 정보는 상담 응대 목적 외로 사용하지 않습니다.</p><p>문의: happyloanstar@gmail.com</p>"))
os.makedirs("terms", exist_ok=True)
with open("terms/index.html", "w", encoding="utf-8") as f:
    f.write(simple_page("이용약관", "<p>본 사이트는 지역별 마사지·테라피 업체 안내 정보를 제공합니다.</p><p>표시된 요금은 기준 금액이며, 실제 요금과 예약 가능 여부는 각 업체 상담 시 확인해야 합니다.</p><p>사이트 정보는 예고 없이 변경될 수 있습니다.</p>"))

print(f"건마천사({BASE_URL}) 메인 index.html 포함 총 {len(urls)}개 페이지 및 sitemap.xml, robots.txt 생성 완료!")