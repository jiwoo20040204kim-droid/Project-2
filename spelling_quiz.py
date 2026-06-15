import streamlit as st
import random
import html
import difflib

# Page Configuration
st.set_page_config(
    page_title="Spelling Tournament 🏆",
    page_icon="🏆",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# 60 Curated English Spelling Words Database (20 Easy, 20 Medium, 20 Hard)
# With simplified, highly concise English clues (definition_hint)
WORDS = [
    # --- EASY (20 words) ---
    {"word": "apple", "meaning": "사과", "part_of_speech": "명사", "definition_hint": "A round red or green sweet fruit.", "difficulty": "Easy", "wrong_choices": ["aple", "appel", "appal"]},
    {"word": "banana", "meaning": "바나나", "part_of_speech": "명사", "definition_hint": "A long yellow tropical fruit.", "difficulty": "Easy", "wrong_choices": ["bannana", "bananna", "bananar"]},
    {"word": "summer", "meaning": "여름", "part_of_speech": "명사", "definition_hint": "The warmest season of the year.", "difficulty": "Easy", "wrong_choices": ["sumer", "sommer", "summor"]},
    {"word": "library", "meaning": "도서관", "part_of_speech": "명사", "definition_hint": "A place containing books to read.", "difficulty": "Easy", "wrong_choices": ["libery", "librery", "librarey"]},
    {"word": "pencil", "meaning": "연필", "part_of_speech": "명사", "definition_hint": "A graphite tool for writing.", "difficulty": "Easy", "wrong_choices": ["pencel", "pensil", "pensel"]},
    {"word": "family", "meaning": "가족", "part_of_speech": "명사", "definition_hint": "A group of parents and children.", "difficulty": "Easy", "wrong_choices": ["famly", "fammily", "femily"]},
    {"word": "doctor", "meaning": "의사", "part_of_speech": "명사", "definition_hint": "A qualified medical practitioner.", "difficulty": "Easy", "wrong_choices": ["docter", "doctur", "docctor"]},
    {"word": "school", "meaning": "학교", "part_of_speech": "명사", "definition_hint": "An institution for education.", "difficulty": "Easy", "wrong_choices": ["scool", "schull", "shool"]},
    {"word": "winter", "meaning": "겨울", "part_of_speech": "명사", "definition_hint": "The coldest season of the year.", "difficulty": "Easy", "wrong_choices": ["winnter", "wintar", "wintur"]},
    {"word": "window", "meaning": "창문", "part_of_speech": "명사", "definition_hint": "An opening in a wall for light/air.", "difficulty": "Easy", "wrong_choices": ["widow", "windoe", "windoww"]},
    {"word": "yellow", "meaning": "노란색", "part_of_speech": "명사/형용사", "definition_hint": "The color of ripe lemons or sunflowers.", "difficulty": "Easy", "wrong_choices": ["yelow", "yallow", "yelloh"]},
    {"word": "market", "meaning": "시장", "part_of_speech": "명사", "definition_hint": "A gathering for buying and selling goods.", "difficulty": "Easy", "wrong_choices": ["marcket", "markit", "marquet"]},
    {"word": "flower", "meaning": "꽃", "part_of_speech": "명사", "definition_hint": "The colorful blooming part of a plant.", "difficulty": "Easy", "wrong_choices": ["flowar", "flowur", "flover"]},
    {"word": "coffee", "meaning": "커피", "part_of_speech": "명사", "definition_hint": "A hot drink made from roasted beans.", "difficulty": "Easy", "wrong_choices": ["cofee", "coffey", "cofie"]},
    {"word": "garden", "meaning": "정원", "part_of_speech": "명사", "definition_hint": "A piece of ground for growing plants.", "difficulty": "Easy", "wrong_choices": ["gardin", "gardon", "garten"]},
    {"word": "office", "meaning": "사무실", "part_of_speech": "명사", "definition_hint": "A room or building used for work.", "difficulty": "Easy", "wrong_choices": ["ofice", "offise", "offece"]},
    {"word": "ticket", "meaning": "표 / 티켓", "part_of_speech": "명사", "definition_hint": "A slip showing payment for admission.", "difficulty": "Easy", "wrong_choices": ["tickit", "ticet", "ticquet"]},
    {"word": "animal", "meaning": "동물", "part_of_speech": "명사", "definition_hint": "A living organism that can move.", "difficulty": "Easy", "wrong_choices": ["animel", "annimal", "animol"]},
    {"word": "street", "meaning": "거리 / 도로", "part_of_speech": "명사", "definition_hint": "A public road in a city or town.", "difficulty": "Easy", "wrong_choices": ["streat", "strete", "streit"]},
    {"word": "travel", "meaning": "여행하다", "part_of_speech": "동사/명사", "definition_hint": "To make a journey to other places.", "difficulty": "Easy", "wrong_choices": ["travle", "travvel", "travil"]},

    # --- MEDIUM (20 words) ---
    {"word": "beautiful", "meaning": "아름다운", "part_of_speech": "형용사", "definition_hint": "Pleasing to the senses or mind.", "difficulty": "Medium", "wrong_choices": ["beatiful", "beautifull", "beautifol"]},
    {"word": "delicious", "meaning": "맛있는", "part_of_speech": "형용사", "definition_hint": "Highly pleasant to the taste.", "difficulty": "Medium", "wrong_choices": ["delisious", "deliceous", "delishious"]},
    {"word": "calendar", "meaning": "달력", "part_of_speech": "명사", "definition_hint": "A chart showing days, weeks, months.", "difficulty": "Medium", "wrong_choices": ["calender", "calandar", "calendur"]},
    {"word": "separate", "meaning": "분리하다 / 개별의", "part_of_speech": "동사/형용사", "definition_hint": "To divide into parts; keep apart.", "difficulty": "Medium", "wrong_choices": ["seperate", "seprate", "seperat"]},
    {"word": "restaurant", "meaning": "식당", "part_of_speech": "명사", "definition_hint": "A place where cooked meals are served.", "difficulty": "Medium", "wrong_choices": ["resturant", "restaurante", "restarent"]},
    {"word": "government", "meaning": "정부", "part_of_speech": "명사", "definition_hint": "The governing body of a nation.", "difficulty": "Medium", "wrong_choices": ["goverment", "governement", "govrenment"]},
    {"word": "environment", "meaning": "환경", "part_of_speech": "명사", "definition_hint": "Surroundings in which organisms live.", "difficulty": "Medium", "wrong_choices": ["envirment", "environement", "enviornment"]},
    {"word": "experience", "meaning": "경험", "part_of_speech": "명사/동사", "definition_hint": "Practical contact and observation.", "difficulty": "Medium", "wrong_choices": ["expereence", "experianse", "expereanse"]},
    {"word": "important", "meaning": "중요한", "part_of_speech": "형용사", "definition_hint": "Of great significance or value.", "difficulty": "Medium", "wrong_choices": ["importent", "imporstant", "importunt"]},
    {"word": "structure", "meaning": "구조 / 구조물", "part_of_speech": "명사", "definition_hint": "The arrangement of complex parts.", "difficulty": "Medium", "wrong_choices": ["structur", "structuer", "structre"]},
    {"word": "necessary", "meaning": "필요한", "part_of_speech": "형용사", "definition_hint": "Required or essential to be done.", "difficulty": "Medium", "wrong_choices": ["neccessary", "neccesary", "necesary"]},
    {"word": "different", "meaning": "다른", "part_of_speech": "형용사", "definition_hint": "Not the same as another; unlike.", "difficulty": "Medium", "wrong_choices": ["diffrent", "differant", "differrent"]},
    {"word": "dangerous", "meaning": "위험한", "part_of_speech": "형용사", "definition_hint": "Likely to cause harm or injury.", "difficulty": "Medium", "wrong_choices": ["dangerus", "dangerouse", "dangrous"]},
    {"word": "passenger", "meaning": "승객", "part_of_speech": "명사", "definition_hint": "A traveler on public or private transport.", "difficulty": "Medium", "wrong_choices": ["passanger", "pasenger", "passinger"]},
    {"word": "secretary", "meaning": "비서", "part_of_speech": "명사", "definition_hint": "An assistant who handles office tasks.", "difficulty": "Medium", "wrong_choices": ["secratary", "secretery", "secratery"]},
    {"word": "vocabulary", "meaning": "어휘", "part_of_speech": "명사", "definition_hint": "The body of words used in a language.", "difficulty": "Medium", "wrong_choices": ["vocabuary", "vocabulery", "vocabularry"]},
    {"word": "chocolate", "meaning": "초콜릿", "part_of_speech": "명사", "definition_hint": "A sweet food made from cacao seeds.", "difficulty": "Medium", "wrong_choices": ["choclate", "chocolot", "choccolate"]},
    {"word": "vegetable", "meaning": "야채 / 채소", "part_of_speech": "명사", "definition_hint": "A plant or plant part used as food.", "difficulty": "Medium", "wrong_choices": ["vegatable", "vegtable", "vegetabel"]},
    {"word": "permission", "meaning": "허가 / 승인", "part_of_speech": "명사", "definition_hint": "Consent or authorization to do something.", "difficulty": "Medium", "wrong_choices": ["permision", "permiasion", "permisson"]},
    {"word": "standard", "meaning": "기준 / 표준", "part_of_speech": "명사/형용사", "definition_hint": "A level of quality or attainment.", "difficulty": "Medium", "wrong_choices": ["standerd", "standad", "standed"]},

    # --- HARD (20 words) ---
    {"word": "accommodation", "meaning": "숙소 / 숙박시설", "part_of_speech": "명사", "definition_hint": "A room or building in which to stay.", "difficulty": "Hard", "wrong_choices": ["accomodation", "acommodation", "accommadation"]},
    {"word": "embarrass", "meaning": "당황스럽게 만들다", "part_of_speech": "동사", "definition_hint": "To make someone feel awkward or ashamed.", "difficulty": "Hard", "wrong_choices": ["embaras", "embarass", "embarras"]},
    {"word": "occurrence", "meaning": "발생 / 사건", "part_of_speech": "명사", "definition_hint": "An event or incident that happens.", "difficulty": "Hard", "wrong_choices": ["occurence", "ocurence", "occurance"]},
    {"word": "hierarchy", "meaning": "계층 / 위계질서", "part_of_speech": "명사", "definition_hint": "A system of ranking by status/authority.", "difficulty": "Hard", "wrong_choices": ["hierachy", "heirarchy", "hirarchy"]},
    {"word": "conscious", "meaning": "의식하는 / 지각하는", "part_of_speech": "형용사", "definition_hint": "Aware of and responding to surroundings.", "difficulty": "Hard", "wrong_choices": ["concious", "conscous", "conscios"]},
    {"word": "rhythm", "meaning": "리듬", "part_of_speech": "명사", "definition_hint": "A strong, regular, repeated sound pattern.", "difficulty": "Hard", "wrong_choices": ["rythm", "rhythem", "rythem"]},
    {"word": "queue", "meaning": "대기 줄 / 대기열", "part_of_speech": "명사/동사", "definition_hint": "A line of people waiting their turn.", "difficulty": "Hard", "wrong_choices": ["que", "qeue", "queu"]},
    {"word": "liaison", "meaning": "연락 / 연락담당자", "part_of_speech": "명사", "definition_hint": "Cooperation facilitating close relationships.", "difficulty": "Hard", "wrong_choices": ["liason", "liasion", "liaision"]},
    {"word": "maintenance", "meaning": "유지보수 / 관리", "part_of_speech": "명사", "definition_hint": "The process of preserving something.", "difficulty": "Hard", "wrong_choices": ["maintainance", "maintenence", "maintainence"]},
    {"word": "supersede", "meaning": "대체하다 / 대신하다", "part_of_speech": "동사", "definition_hint": "To take the place of; supplant.", "difficulty": "Hard", "wrong_choices": ["supercede", "superceed", "superseid"]},
    {"word": "consensus", "meaning": "합의 / 일치", "part_of_speech": "명사", "definition_hint": "A general agreement among a group.", "difficulty": "Hard", "wrong_choices": ["concensus", "consencus", "concencus"]},
    {"word": "conscience", "meaning": "양심", "part_of_speech": "명사", "definition_hint": "An inner feeling of right and wrong.", "difficulty": "Hard", "wrong_choices": ["consciense", "consience", "concscience"]},
    {"word": "miniature", "meaning": "축소 모형 / 소형의", "part_of_speech": "명사/형용사", "definition_hint": "A replica much smaller than normal.", "difficulty": "Hard", "wrong_choices": ["minature", "miniachure", "miniatuer"]},
    {"word": "privilege", "meaning": "특권 / 영광", "part_of_speech": "명사", "definition_hint": "A special right or advantage granted.", "difficulty": "Hard", "wrong_choices": ["privelege", "priviledge", "privelige"]},
    {"word": "receipt", "meaning": "영수증", "part_of_speech": "명사", "definition_hint": "Statement confirming money is received.", "difficulty": "Hard", "wrong_choices": ["reciept", "receit", "reciet"]},
    {"word": "dynamic", "meaning": "역동적인", "part_of_speech": "형용사", "definition_hint": "Constant change, activity, or progress.", "difficulty": "Hard", "wrong_choices": ["dinamic", "dynamec", "dynamick"]},
    {"word": "sovereign", "meaning": "군주 / 주권이 있는", "part_of_speech": "명사/형용사", "definition_hint": "A supreme ruler or possessing power.", "difficulty": "Hard", "wrong_choices": ["soverign", "soverain", "soveregn"]},
    {"word": "questionnaire", "meaning": "설문조사서", "part_of_speech": "명사", "definition_hint": "A written set of questions for surveys.", "difficulty": "Hard", "wrong_choices": ["questionaire", "questionare", "questionnair"]},
    {"word": "parallel", "meaning": "평행의 / 나란한", "part_of_speech": "형용사/명사", "definition_hint": "Side by side with equal distance.", "difficulty": "Hard", "wrong_choices": ["paralell", "paralel", "parrallel"]},
    {"word": "exercise", "meaning": "운동 / 연습", "part_of_speech": "명사/동사", "definition_hint": "Physical effort to improve health.", "difficulty": "Hard", "wrong_choices": ["exersise", "exercize", "excersise"]}
]

# Round Specifications dictionary
ROUNDS_INFO = [
    {
        "name": "16강전 ⚔️", 
        "pass_score": 14, 
        "desc": "예선 통과를 위해 14문제 이상 정답을 맞혀야 합니다.",
        "progression": "1~10번: 4지선다 객관식 | 11~20번: 부분 빈칸 넣기 ✍️"
    },
    {
        "name": "8강전 ⚡", 
        "pass_score": 15, 
        "desc": "준결승 진출을 위해 15문제 이상 정답을 맞혀야 합니다.",
        "progression": "1~8번: 객관식 | 9~14번: 부분 빈칸 | 15~20번: 전체 빈칸 ✍️"
    },
    {
        "name": "준결승전 🔥", 
        "pass_score": 16, 
        "desc": "결승 진출을 위해 16문제 이상 정답을 맞혀야 합니다.",
        "progression": "1~5번: 객관식 | 6~12번: 부분 빈칸 | 13~20번: 전체 빈칸 ✍️"
    },
    {
        "name": "결승전 🏆", 
        "pass_score": 17, 
        "desc": "최종 챔피언 트로피를 얻기 위해 17문제 이상 정답을 맞혀야 합니다.",
        "progression": "1~3번: 객관식 | 4~8번: 부분 빈칸 | 9~20번: 전체 빈칸 ✍️"
    }
]

# Custom CSS for Premium Design
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&family=Noto+Sans+KR:wght@300;400;500;700&display=swap');

    /* Font Setup */
    html, body, [class*="css"], .stApp {
        font-family: 'Outfit', 'Noto Sans KR', sans-serif;
    }

    /* Elegant Dark Gradient Background */
    .stApp {
        background: linear-gradient(135deg, #0b0f19 0%, #111827 50%, #030712 100%);
        color: #f8fafc;
    }

    /* Glowing Titles */
    .main-title {
        font-size: 3.2rem;
        font-weight: 800;
        background: linear-gradient(to right, #06b6d4, #6366f1, #a855f7);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-top: 1.5rem;
        margin-bottom: 0.3rem;
        letter-spacing: -0.04em;
    }
    
    .sub-title {
        font-size: 1.15rem;
        color: #94a3b8;
        text-align: center;
        margin-bottom: 2.2rem;
        font-weight: 300;
    }

    /* Glassmorphic Bracket Card Styles */
    .travel-card {
        background: rgba(30, 41, 59, 0.45);
        backdrop-filter: blur(16px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 24px;
        padding: 2.2rem;
        box-shadow: 0 20px 45px rgba(0, 0, 0, 0.4);
        margin-top: 0.5rem;
        margin-bottom: 1.5rem;
        transition: all 0.3s ease;
    }

    .travel-card:hover {
        border-color: rgba(99, 102, 241, 0.3);
        box-shadow: 0 20px 45px rgba(99, 102, 241, 0.12);
    }

    /* Core Spelling Word Details */
    .quiz-korean-word {
        font-size: 3rem;
        font-weight: 700;
        color: #f8fafc;
        text-align: center;
        margin-top: 0.5rem;
        margin-bottom: 1rem;
        letter-spacing: -0.02em;
        text-shadow: 0 0 20px rgba(255, 255, 255, 0.1);
    }

    /* Badges */
    .badge-container {
        display: flex;
        justify-content: center;
        gap: 10px;
        margin-bottom: 1.2rem;
        flex-wrap: wrap;
    }

    .badge {
        padding: 0.4rem 0.9rem;
        border-radius: 12px;
        font-size: 0.85rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        border: 1px solid rgba(255, 255, 255, 0.15);
    }

    .badge-easy {
        background: rgba(16, 185, 129, 0.15);
        color: #34d399;
        border-color: rgba(16, 185, 129, 0.3);
    }

    .badge-medium {
        background: rgba(59, 130, 246, 0.15);
        color: #60a5fa;
        border-color: rgba(59, 130, 246, 0.3);
    }

    .badge-hard {
        background: rgba(139, 92, 246, 0.15);
        color: #a78bfa;
        border-color: rgba(139, 92, 246, 0.3);
    }

    .badge-pos {
        background: rgba(245, 158, 11, 0.15);
        color: #fbbf24;
        border-color: rgba(245, 158, 11, 0.3);
    }

    .hint-container {
        background: rgba(15, 23, 42, 0.5);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 16px;
        padding: 1.2rem;
        margin-bottom: 1.5rem;
        text-align: center;
        font-size: 1.05rem;
        line-height: 1.6;
        color: #cbd5e1;
    }

    /* Custom Progress Bar */
    .custom-progress-container {
        background: rgba(255, 255, 255, 0.06);
        border-radius: 9999px;
        height: 10px;
        width: 100%;
        margin-bottom: 2.2rem;
        overflow: hidden;
        border: 1px solid rgba(255, 255, 255, 0.04);
    }
    
    .custom-progress-bar {
        background: linear-gradient(to right, #06b6d4, #6366f1, #a855f7);
        height: 100%;
        border-radius: 9999px;
        transition: width 0.5s cubic-bezier(0.4, 0, 0.2, 1);
    }

    /* Tournament Bracket Grid Dashboard */
    .bracket-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
        gap: 1.5rem;
        margin-top: 1rem;
        margin-bottom: 2rem;
    }

    .bracket-node {
        background: rgba(15, 23, 42, 0.5);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 20px;
        padding: 1.5rem;
        text-align: center;
        position: relative;
        transition: all 0.3s ease;
    }

    .node-unlocked {
        border-color: rgba(99, 102, 241, 0.4);
        background: rgba(30, 41, 59, 0.4);
        box-shadow: 0 8px 20px rgba(99, 102, 241, 0.08);
    }
    
    .node-current {
        border-color: rgba(168, 85, 247, 0.6) !important;
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.6) 0%, rgba(124, 58, 237, 0.1) 100%) !important;
        box-shadow: 0 10px 25px rgba(168, 85, 247, 0.18) !important;
    }

    .node-passed {
        border-color: rgba(16, 185, 129, 0.4);
        background: rgba(16, 185, 129, 0.05);
    }

    .node-locked {
        opacity: 0.5;
        cursor: not-allowed;
    }

    .node-status-txt {
        font-size: 0.8rem;
        font-weight: 600;
        margin-top: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }

    /* Interactive Feedback Cards */
    .feedback-card {
        border-radius: 20px;
        padding: 1.8rem;
        margin-top: 0.5rem;
        margin-bottom: 1.8rem;
        box-shadow: 0 15px 35px rgba(0, 0, 0, 0.25);
        border: 1px solid rgba(255, 255, 255, 0.1);
        text-align: center;
    }

    .correct-card {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.18) 0%, rgba(5, 150, 105, 0.28) 100%);
        border-color: rgba(16, 185, 129, 0.4);
        color: #e6fbf4;
    }

    .incorrect-card {
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.18) 0%, rgba(185, 28, 28, 0.28) 100%);
        border-color: rgba(239, 68, 68, 0.4);
        color: #fef2f2;
    }

    .comparison-table {
        background: rgba(15, 23, 42, 0.6);
        border-radius: 16px;
        padding: 1.2rem;
        margin-top: 1rem;
        margin-bottom: 0.8rem;
        border: 1px solid rgba(255, 255, 255, 0.06);
    }

    .comparison-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 0.6rem 0;
        font-size: 1.15rem;
    }

    .comparison-row:not(:last-child) {
        border-bottom: 1px solid rgba(255, 255, 255, 0.05);
    }

    .comparison-label {
        color: #94a3b8;
        font-weight: 500;
    }

    /* MONOSPACE ALIGNED AND OVERALL ENLARGED COMPARISON VALUES */
    .comparison-val {
        font-weight: 800;
        font-family: 'Outfit', monospace;
        font-size: 2.2rem !important; /* Increased from 1.8rem */
        letter-spacing: 0.08em;
    }

    /* Scoreboard styles */
    .score-badge {
        font-size: 4.8rem;
        font-weight: 800;
        background: linear-gradient(to right, #60a5fa, #c084fc);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-top: 1rem;
        margin-bottom: 0.5rem;
        font-family: 'Outfit', sans-serif;
    }

    .score-total {
        font-size: 2rem;
        color: #64748b;
        font-weight: 400;
    }

    /* Premium Review List Card */
    .review-item {
        background: rgba(30, 41, 59, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 16px;
        padding: 1.2rem;
        margin-bottom: 1rem;
        transition: all 0.2s ease;
    }

    .review-item:hover {
        background: rgba(30, 41, 59, 0.45);
        border-color: rgba(99, 102, 241, 0.2);
        transform: translateY(-1px);
    }

    /* General/Lobby/Utility Buttons (Normal Size) */
    div.stButton button {
        background: rgba(30, 41, 59, 0.6) !important;
        color: #cbd5e1 !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 14px !important;
        padding: 0.7rem 1.2rem !important;
        font-size: 1.15rem !important;
        font-weight: 600 !important;
        font-family: 'Outfit', sans-serif !important;
        transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.2) !important;
    }
    div.stButton button p, div.stButton button span {
        font-size: 1.15rem !important;
        font-weight: 600 !important;
        font-family: 'Outfit', sans-serif !important;
    }

    /* Multiple-Choice Spelling Buttons (Enlarged for readability) */
    div:has(.quiz-choices-anchor) ~ div button {
        background: rgba(30, 41, 59, 0.6) !important;
        color: #e2e8f0 !important;
        border: 1px solid rgba(255, 255, 255, 0.15) !important;
        border-radius: 20px !important; 
        padding: 1.6rem 1.2rem !important; 
        font-size: 2.2rem !important; 
        font-weight: 800 !important;
        font-family: 'Outfit', sans-serif !important;
        box-shadow: 0 8px 15px -1px rgba(0, 0, 0, 0.25) !important;
        letter-spacing: 0.05em !important;
        white-space: nowrap !important;
    }
    div:has(.quiz-choices-anchor) ~ div button p, 
    div:has(.quiz-choices-anchor) ~ div button span {
        font-size: 2.2rem !important;
        font-weight: 800 !important;
        font-family: 'Outfit', sans-serif !important;
        white-space: nowrap !important;
    }
    div:has(.quiz-choices-anchor) ~ div button:hover {
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%) !important;
        color: #ffffff !important;
        border-color: #a78bfa !important;
        box-shadow: 0 12px 30px -3px rgba(124, 58, 237, 0.5) !important;
        transform: translateY(-2px) !important;
    }
    div:has(.quiz-choices-anchor) ~ div button:active {
        transform: translateY(0px) !important;
    }

    /* Elegant Custom Form Submit/Pass Buttons (Normal Size) */
    div.stFormSubmitButton button {
        background: rgba(30, 41, 59, 0.6) !important;
        color: #e2e8f0 !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 14px !important;
        padding: 0.8rem 1.5rem !important;
        font-size: 1.15rem !important;
        font-weight: 600 !important;
        font-family: 'Outfit', sans-serif !important;
        transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.2) !important;
    }
    div.stFormSubmitButton button p, div.stFormSubmitButton button span {
        font-size: 1.15rem !important;
        font-weight: 600 !important;
        font-family: 'Outfit', sans-serif !important;
    }

    /* Submit button - Primary Green style */
    div[data-testid="column"]:nth-child(1) div.stFormSubmitButton button {
        background: linear-gradient(135deg, #059669 0%, #10b981 100%) !important;
        border-color: #34d399 !important;
        color: #ffffff !important;
    }
    div[data-testid="column"]:nth-child(1) div.stFormSubmitButton button:hover {
        background: linear-gradient(135deg, #047857 0%, #059669 100%) !important;
        border-color: #6ee7b7 !important;
        box-shadow: 0 8px 20px -4px rgba(16, 185, 129, 0.5) !important;
    }

    /* Pass button - Secondary Slate-Gray style */
    div[data-testid="column"]:nth-child(2) div.stFormSubmitButton button {
        background: linear-gradient(135deg, #374151 0%, #4b5563 100%) !important;
        border-color: #6b7280 !important;
        color: #f3f4f6 !important;
    }
    div[data-testid="column"]:nth-child(2) div.stFormSubmitButton button:hover {
        background: linear-gradient(135deg, #1f2937 0%, #374151 100%) !important;
        border-color: #9ca3af !important;
        box-shadow: 0 8px 20px -4px rgba(75, 85, 99, 0.5) !important;
    }

    div.stButton button:hover {
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%) !important;
        color: #ffffff !important;
        border-color: #a78bfa !important;
        box-shadow: 0 10px 20px -3px rgba(99, 102, 241, 0.4) !important;
        transform: translateY(-3px) !important;
    }

    div.stButton button:active {
        transform: translateY(-1px) !important;
    }

    /* Unique Next Button Accent (Normal Size) */
    .next-btn button {
        background: linear-gradient(135deg, #059669 0%, #10b981 100%) !important;
        border-color: #34d399 !important;
        color: #ffffff !important;
        padding: 0.8rem 1.6rem !important;
        font-size: 1.2rem !important;
        border-radius: 14px !important;
    }
    .next-btn button p, .next-btn button span {
        font-size: 1.2rem !important;
        font-weight: 700 !important;
    }
    
    .next-btn button:hover {
        background: linear-gradient(135deg, #047857 0%, #059669 100%) !important;
        border-color: #6ee7b7 !important;
        box-shadow: 0 8px 20px -4px rgba(16, 185, 129, 0.5) !important;
    }

    /* Small Pronounce Button */
    div:has(.audio-btn) + div {
        display: flex !important;
        justify-content: center !important;
    }
    div:has(.audio-btn) + div button {
        background: rgba(99, 102, 241, 0.15) !important;
        color: #818cf8 !important;
        border: 1px solid rgba(99, 102, 241, 0.3) !important;
        font-size: 0.95rem !important;
        padding: 0.6rem 1.2rem !important;
        border-radius: 12px !important;
        white-space: nowrap !important;
        width: max-content !important;
    }
    div:has(.audio-btn) + div button p, 
    div:has(.audio-btn) + div button span {
        font-size: 0.95rem !important;
        font-weight: 600 !important;
        white-space: nowrap !important;
    }
    
    div:has(.audio-btn) + div button:hover {
        background: rgba(99, 102, 241, 0.3) !important;
        color: #ffffff !important;
        border-color: #818cf8 !important;
        box-shadow: 0 4px 12px rgba(99, 102, 241, 0.25) !important;
    }

    /* Wordle-style text-input styling */
    div.stTextInput > div > div > input {
        background-color: rgba(15, 23, 42, 0.65) !important;
        color: #fbbf24 !important;
        border: 2px solid rgba(255, 255, 255, 0.15) !important;
        text-align: center !important;
        font-family: 'Outfit', sans-serif !important;
        padding: 0 !important;
        transition: all 0.3s ease !important;
    }

    div.stTextInput > div > div > input:focus {
        border-color: #a855f7 !important;
        box-shadow: 0 0 0 3px rgba(168, 85, 247, 0.2) !important;
        background-color: rgba(15, 23, 42, 0.8) !important;
    }

    /* Footer styling */
    .footer {
        text-align: center;
        margin-top: 5rem;
        font-size: 0.85rem;
        color: #475569;
        font-weight: 300;
        border-top: 1px solid rgba(255, 255, 255, 0.05);
        padding-top: 1.8rem;
        padding-bottom: 2rem;
    }
    </style>
""", unsafe_allow_html=True)


# Initialize Session State
if "quiz_initialized" not in st.session_state:
    st.session_state.quiz_initialized = True
    st.session_state.quiz_started = False
    st.session_state.unlocked_round = 0 
    st.session_state.tournament_round = 0 
    st.session_state.current_index = 0
    st.session_state.score = 0
    st.session_state.user_answers = {}
    st.session_state.wrong_indices = []
    st.session_state.stage_words = []
    st.session_state.used_words = []
    st.session_state.current_submitted = False
    st.session_state.current_correct = False
    st.session_state.audio_trigger = 0
    st.session_state.current_choices = []
    st.session_state.current_choices_idx = -1
    st.session_state.round_status = "lobby"


# TITLE / HEADER
st.markdown('<div class="main-title">Spelling Tournament 🏆</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">철자 오답 부위 시각 대비 시스템 & 직관적 에듀테인먼트 레이아웃</div>', unsafe_allow_html=True)


# Spelling difference highlighting helper
def highlight_spelling_diff(user_ans, correct_word):
    """
    Compare user's answer and correct answer character-by-character.
    Returns safe, styled HTML markup showing:
    - Neutral light gray for correct letter matches (keeps layout clean)
    - Red outline/text (#f87171) for any incorrect, extra, or missing letters (popout errors)
    """
    u_clean = user_ans.strip().lower()
    c_clean = correct_word.strip().lower()
    
    s = difflib.SequenceMatcher(None, u_clean, c_clean)
    user_highlighted = []
    correct_highlighted = []
    
    for tag, i1, i2, j1, j2 in s.get_opcodes():
        if tag == 'equal':
            val = correct_word[j1:j2]
            user_highlighted.append(html.escape(val))
            correct_highlighted.append(html.escape(val))
        elif tag == 'replace':
            val_wrong = user_ans[i1:i2]
            val_right = correct_word[j1:j2]
            user_highlighted.append(f'<span style="color:#f87171; border-bottom:3px solid #ef4444; font-weight:800;">{html.escape(val_wrong)}</span>')
            correct_highlighted.append(f'<span style="color:#f87171; border-bottom:3px dashed #f87171; font-weight:800;">{html.escape(val_right)}</span>')
        elif tag == 'delete':
            val_wrong = user_ans[i1:i2]
            user_highlighted.append(f'<span style="color:#f87171; border-bottom:3px solid #ef4444; font-weight:800;">{html.escape(val_wrong)}</span>')
        elif tag == 'insert':
            val_right = correct_word[j1:j2]
            correct_highlighted.append(f'<span style="color:#f87171; border-bottom:3px dashed #f87171; font-weight:800;">{html.escape(val_right)}</span>')
            
    return "".join(user_highlighted), "".join(correct_highlighted)


# Progressive Masking Helpers
def make_partial_blank(word):
    """Mask odd indices characters with '_' to form partial hints."""
    result = []
    for idx, char in enumerate(word):
        if char in [" ", "/", "-", "_"]:
            result.append(char)
        elif idx % 2 == 1:
            result.append("_")
        else:
            result.append(char)
    return " ".join(result)

def make_pure_blank(word):
    """Mask all characters with '_'."""
    result = []
    for char in word:
        if char in [" ", "/", "-", "_"]:
            result.append(char)
        else:
            result.append("_")
    return " ".join(result)

def get_question_type(round_idx, q_idx):
    """Determine dynamic progressive question type based on stage and index."""
    if round_idx == 0:  # 16강전
        return "choice" if q_idx < 10 else "partial"
    elif round_idx == 1:  # 8강전
        if q_idx < 8: return "choice"
        elif q_idx < 14: return "partial"
        else: return "pure"
    elif round_idx == 2:  # 준결승전
        if q_idx < 5: return "choice"
        elif q_idx < 12: return "partial"
        else: return "pure"
    else:  # 결승전
        if q_idx < 3: return "choice"
        elif q_idx < 8: return "partial"
        else: return "pure"

def get_correct_missing(word, q_type):
    """Get only the missing letters belonging in the blanks."""
    if q_type == "partial":
        return "".join([word[idx] for idx in range(len(word)) if idx % 2 == 1])
    else:
        return word

def reconstruct_word(word, input_missing, q_type):
    """
    Reconstruct the full word by weaving the user's missing letters input into the blanks.
    Useful for creating an accurate visual comparison layout.
    """
    if input_missing == "(패스함)":
        if q_type == "partial":
            chars = list(word)
            for idx in range(len(chars)):
                if idx % 2 == 1:
                    chars[idx] = "_"
            return "".join(chars)
        else:
            return "_" * len(word)
            
    if q_type == "partial":
        chars = list(word)
        missing_idx = 0
        for idx in range(len(chars)):
            if idx % 2 == 1:
                if missing_idx < len(input_missing):
                    chars[idx] = input_missing[missing_idx]
                    missing_idx += 1
                else:
                    chars[idx] = "_"
        if missing_idx < len(input_missing):
            chars.append(f"({input_missing[missing_idx:]})")
        return "".join(chars)
    else:
        return input_missing


# ---------------- TOURNAMENT LOBBY (DASHBOARD) ----------------
if st.session_state.round_status == "lobby":
    
    if st.session_state.unlocked_round >= 4:
        st.session_state.round_status = "champion"
        st.rerun()

    # Introduction Card
    st.markdown("""
        <div class="travel-card">
            <h3 style="text-align: center; color: #a855f7; margin-top: 0; font-size: 1.5rem; font-weight: 700; margin-bottom: 1rem;">🏆 스펠링 토너먼트 대진표</h3>
            <p style="text-align: center; color: #cbd5e1; line-height: 1.7; font-size: 1.05rem; margin-bottom: 0;">
                영어 스펠링 챔피언십에 오신 것을 환영합니다! 16강부터 결승까지 토너먼트를 정복해보세요.<br>
                <b>실시간 난이도 보정</b>: 맞춘 문제 수에 따라 출제되는 단어가 실시간으로 어려워집니다.<br>
                <b>유형 진화</b>: 각 라운드 뒤로 갈수록 <b>객관식 ➡️ 부분 빈칸 ➡️ 전체 빈칸</b>의 타이핑 유형으로 난이도가 진화합니다!
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
        <h4 style="color: #f8fafc; font-weight: 700; font-size: 1.3rem; margin-top: 2rem; margin-bottom: 1.2rem; border-left: 4px solid #6366f1; padding-left: 12px;">
            토너먼트 대진표 진행 현황
        </h4>
    """, unsafe_allow_html=True)
    
    # Bracket Grid Dashboard
    st.markdown('<div class="bracket-grid">', unsafe_allow_html=True)
    
    cols = st.columns(4)
    for i, r_info in enumerate(ROUNDS_INFO):
        with cols[i]:
            is_locked = i > st.session_state.unlocked_round
            is_passed = i < st.session_state.unlocked_round
            is_current = i == st.session_state.unlocked_round
            
            node_class = "bracket-node"
            status_txt = ""
            status_color = "#64748b"
            
            if is_passed:
                node_class += " node-passed"
                status_txt = "통과 완료 ✅"
                status_color = "#10b981"
            elif is_current:
                node_class += " node-unlocked node-current"
                status_txt = "도전 가능 🎮"
                status_color = "#a855f7"
            else:
                node_class += " node-locked"
                status_txt = "잠김 🔒"
                status_color = "#475569"
                
            st.markdown(f"""
                <div class="{node_class}">
                    <div style="font-size: 1.3rem; font-weight: 800; color: #f8fafc; margin-bottom: 0.3rem;">{r_info["name"]}</div>
                    <div style="font-size: 0.85rem; color: #94a3b8; font-weight: 400; min-height: 40px; display: flex; align-items: center; justify-content: center;">
                        목표: {r_info["pass_score"]} / 20 문제
                    </div>
                    <div class="node-status-txt" style="color: {status_color};">{status_txt}</div>
                </div>
            """, unsafe_allow_html=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            if not is_locked:
                btn_lbl = "재도전하기 🔄" if is_passed else "라운드 도전 🎮"
                if st.button(btn_lbl, key=f"bracket_btn_{i}", use_container_width=True):
                    st.session_state.tournament_round = i
                    st.session_state.current_index = 0
                    st.session_state.score = 0
                    st.session_state.user_answers = {}
                    st.session_state.wrong_indices = []
                    st.session_state.stage_words = []
                    st.session_state.used_words = []
                    st.session_state.current_submitted = False
                    st.session_state.current_correct = False
                    st.session_state.audio_trigger = 0
                    st.session_state.current_choices = []
                    st.session_state.current_choices_idx = -1
                    st.session_state.round_status = "playing"
                    st.rerun()
            else:
                st.button("도전 불가 🔒", key=f"bracket_btn_disabled_{i}", disabled=True, use_container_width=True)
                
    st.markdown('</div>', unsafe_allow_html=True)
    
    current_idx_info = min(st.session_state.unlocked_round, 3)
    r_target = ROUNDS_INFO[current_idx_info]
    
    st.markdown(f"""
        <div class="travel-card" style="border-left: 4px solid #a855f7; background: rgba(30,41,59,0.3); padding: 1.5rem;">
            <div style="font-weight: 700; color: #a855f7; font-size: 1.1rem; margin-bottom: 0.4rem;">🎯 현재 타겟 라운드 스펙: {r_target["name"]}</div>
            <div style="color: #cbd5e1; font-size: 0.95rem; line-height: 1.6;">
                • <b>통과 기준:</b> {r_target["desc"]}<br>
                • <b>유형 구성:</b> {r_target["progression"]}
            </div>
        </div>
    """, unsafe_allow_html=True)


# ---------------- TOURNAMENT GAMEPLAY SCREEN ----------------
elif st.session_state.round_status == "playing":
    current_idx = st.session_state.current_index
    round_idx = st.session_state.tournament_round
    round_info = ROUNDS_INFO[round_idx]
    
    # Dynamic Adaptive Difficulty matching logic
    if len(st.session_state.stage_words) <= current_idx:
        accuracy = st.session_state.score / current_idx if current_idx > 0 else 0.6
        
        if accuracy >= 0.8:
            diff_pool = [w for w in WORDS if w["difficulty"] == "Hard"]
        elif accuracy >= 0.5:
            diff_pool = [w for w in WORDS if w["difficulty"] == "Medium"]
        else:
            diff_pool = [w for w in WORDS if w["difficulty"] == "Easy"]
            
        available_words = [w for w in diff_pool if w["word"] not in st.session_state.used_words]
        
        if not available_words:
            available_words = [w for w in WORDS if w["word"] not in st.session_state.used_words]
        if not available_words:
            available_words = WORDS.copy()
            
        chosen_word = random.choice(available_words)
        st.session_state.stage_words.append(chosen_word)
        st.session_state.used_words.append(chosen_word["word"])
        
    word_info = st.session_state.stage_words[current_idx]
    
    # Progress Calculation
    progress_percent = int((current_idx / 20) * 100)
    
    # Render Progress Bar
    st.markdown(f"""
        <div class="custom-progress-container">
            <div class="custom-progress-bar" style="width: {progress_percent}%"></div>
        </div>
    """, unsafe_allow_html=True)
    
    q_type = get_question_type(round_idx, current_idx)
    
    # Calculate real-time accuracy to display difficulty badge level
    rt_accuracy = st.session_state.score / current_idx if current_idx > 0 else 0.6
    
    if rt_accuracy >= 0.8:
        engine_badge = '<span class="badge" style="background: rgba(168, 85, 247, 0.2); border-color: rgba(168, 85, 247, 0.4); color: #c084fc; font-weight:700;">난이도: 고급 🟣</span>'
    elif rt_accuracy >= 0.5:
        engine_badge = '<span class="badge" style="background: rgba(99, 102, 241, 0.2); border-color: rgba(99, 102, 241, 0.4); color: #818cf8; font-weight:700;">난이도: 중급 🔵</span>'
    else:
        engine_badge = '<span class="badge" style="background: rgba(16, 185, 129, 0.2); border-color: rgba(16, 185, 129, 0.4); color: #34d399; font-weight:700;">난이도: 초급 🟢</span>'
        
    type_badge = ""
    if q_type == "choice":
        type_badge = '<span class="badge" style="background: rgba(6, 182, 212, 0.15); border-color: rgba(6, 182, 212, 0.3); color: #22d3ee;">4지선다 객관식 🟢</span>'
    elif q_type == "partial":
        type_badge = '<span class="badge" style="background: rgba(245, 158, 11, 0.15); border-color: rgba(245, 158, 11, 0.3); color: #fbbf24;">부분 빈칸 넣기 🟡</span>'
    else:
        type_badge = '<span class="badge" style="background: rgba(239, 68, 68, 0.15); border-color: rgba(239, 68, 68, 0.3); color: #fca5a5;">전체 빈칸 타이핑 🔴</span>'
        
    pos_badge = f'<span class="badge badge-pos">{word_info["part_of_speech"]}</span>'
    
    # Question Header Bar
    st.markdown(f"""
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.8rem; font-size: 0.95rem; color: #94a3b8; font-weight: 500;">
            <span>🛡️ {round_info["name"]} 도전 중</span>
            <span>문제 <b>{current_idx + 1}</b> / <b>20</b></span>
        </div>
    """, unsafe_allow_html=True)
    
    # 1. Main Question Glassmorphic Card
    st.markdown(f"""
        <div class="travel-card" style="padding: 1.8rem; margin-bottom: 1.2rem;">
            <div class="quiz-korean-word">{word_info["meaning"]}</div>
            <div class="badge-container">
                {engine_badge}
                {type_badge}
                {pos_badge}
            </div>
            <div style="background: rgba(15, 23, 42, 0.4); border-radius: 12px; padding: 1rem; border: 1px solid rgba(255, 255, 255, 0.04); font-size: 0.95rem; color: #cbd5e1; text-align: left;">
                🔑 <b>단어 클루 (Clue):</b> {word_info["definition_hint"]}
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    # Audio play helper
    if st.session_state.audio_trigger > 0:
        audio_url = f"https://dict.youdao.com/dictvoice?type=2&audio={word_info['word']}&t={st.session_state.audio_trigger}"
        st.markdown(f'<audio src="{audio_url}" autoplay style="display:none;"></audio>', unsafe_allow_html=True)
        
    # Pronounce row (Centered layout)
    audio_col1, audio_col2, audio_col3 = st.columns([1, 2, 1])
    with audio_col2:
        st.markdown('<div class="audio-btn"></div>', unsafe_allow_html=True)
        if st.button("🔊 발음 듣기", key=f"audio_play_{current_idx}"):
            st.session_state.audio_trigger += 1
            st.rerun()
        st.markdown('<div style="font-size:0.9rem; color:#64748b; text-align: center; margin-top: 8px;">발음 오디오 힌트를 듣고 싶다면 클릭하세요.</div>', unsafe_allow_html=True)
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    correct_word = word_info["word"]
    
    # 2. Gameplay input section (differs by question type)
    if not st.session_state.current_submitted:
        
        # --- A. MULTIPLE CHOICE MODE ---
        if q_type == "choice":
            if st.session_state.current_choices_idx != current_idx:
                choices = [word_info["word"]] + word_info["wrong_choices"]
                random.shuffle(choices)
                st.session_state.current_choices = choices
                st.session_state.current_choices_idx = current_idx
                
            st.markdown('<h5 style="color: #94a3b8; font-weight:600; font-size:0.95rem; margin-bottom:0.6rem;">올바른 철자를 고르세요:</h5>', unsafe_allow_html=True)
            
            choices_list = st.session_state.current_choices
            selected_choice = None
            
            st.markdown('<div class="quiz-choices-anchor"></div>', unsafe_allow_html=True)
            c_col1, c_col2 = st.columns(2)
            with c_col1:
                if st.button(choices_list[0], use_container_width=True, key=f"btn_c0_{current_idx}"):
                    selected_choice = choices_list[0]
                if st.button(choices_list[1], use_container_width=True, key=f"btn_c1_{current_idx}"):
                    selected_choice = choices_list[1]
            with c_col2:
                if st.button(choices_list[2], use_container_width=True, key=f"btn_c2_{current_idx}"):
                    selected_choice = choices_list[2]
                if st.button(choices_list[3], use_container_width=True, key=f"btn_c3_{current_idx}"):
                    selected_choice = choices_list[3]
                    
            if selected_choice is not None:
                is_correct = selected_choice == correct_word
                st.session_state.user_answers[current_idx] = selected_choice
                st.session_state.current_submitted = True
                st.session_state.current_correct = is_correct
                
                if is_correct:
                    st.session_state.score += 1
                else:
                    st.session_state.wrong_indices.append(current_idx)
                st.rerun()
                
        # --- B. WORDLE-STYLE SIDE-BY-SIDE DIRECT INPUT BLANK MODES (Partial & Pure) ---
        else:
            word_len = len(correct_word)
            
            # Dynamically calculate layout box size based on word length to prevent overflow (Further Enlarged Sizes!)
            if word_len <= 7:
                box_h = 90
                font_s = "3.2rem"
                line_h = "84px"
            elif word_len <= 10:
                box_h = 78
                font_s = "2.6rem"
                line_h = "72px"
            else:
                box_h = 65
                font_s = "2.0rem"
                line_h = "58px"
                
            # Inject dynamic box styling for single-character inputs
            st.markdown(f"""
                <style>
                div.stTextInput > div > div > input {{
                    height: {box_h}px !important;
                    font-size: {font_s} !important;
                    font-weight: 800 !important;
                    border-radius: 12px !important;
                    border: 2px solid rgba(255, 255, 255, 0.15) !important;
                }}
                </style>
            """, unsafe_allow_html=True)
            
            st.markdown('<h5 style="color: #94a3b8; font-weight:600; font-size:0.95rem; margin-bottom:0.8rem;">빈칸에 들어갈 알파벳을 직접 입력하세요:</h5>', unsafe_allow_html=True)
            
            with st.form(key=f"char_blank_form_{current_idx}", clear_on_submit=False):
                # Row of columns representing characters
                cols = st.columns(word_len)
                user_char_inputs = {}
                
                for idx in range(word_len):
                    with cols[idx]:
                        is_blank = (q_type == "partial" and idx % 2 == 1) or (q_type == "pure")
                        
                        if is_blank:
                            # Render interactive input box directly in the blank space
                            user_char_inputs[idx] = st.text_input(
                                "",
                                max_chars=1,
                                key=f"char_in_{current_idx}_{idx}",
                                label_visibility="collapsed"
                            )
                        else:
                            # Render static character block (Enlarged)
                            letter = correct_word[idx]
                            st.markdown(f"""
                                <div style="width: 100%; height: {box_h}px; line-height: {line_h}; font-size: {font_s}; font-weight: 800; text-align: center; background: rgba(255,255,255,0.04); border: 2px solid rgba(255, 255, 255, 0.08); border-radius: 12px; color: #94a3b8; font-family: 'Outfit';">
                                    {html.escape(letter)}
                                </div>
                            """, unsafe_allow_html=True)
                
                st.markdown("""
                    <div style="font-size: 0.85rem; color: #64748b; margin-top: 0.5rem; text-align: center;">
                        💡 <b>Tip:</b> 알파벳 입력 후 <b>Tab</b> 키를 누르면 다음 빈칸으로 편리하게 입력 포커스가 자동 이동합니다.
                    </div>
                """, unsafe_allow_html=True)
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                # Side-by-side action buttons inside the form (Submit on the left, Pass on the right)
                col_btn1, col_btn2 = st.columns(2)
                with col_btn1:
                    submit_btn = st.form_submit_button("정답 제출하기 🚀", use_container_width=True)
                with col_btn2:
                    pass_btn = st.form_submit_button("모르면 패스하기 ⏭️", use_container_width=True)
                
                if submit_btn:
                    # Reconstruct answer based on inputs
                    typed_chars = []
                    has_typed_any = False
                    for idx in range(word_len):
                        is_blank = (q_type == "partial" and idx % 2 == 1) or (q_type == "pure")
                        if is_blank:
                            val = user_char_inputs[idx].strip().lower()
                            if val:
                                has_typed_any = True
                            typed_chars.append(val if val else "_")
                        else:
                            typed_chars.append(correct_word[idx].lower())
                            
                    reconstructed_word_str = "".join(typed_chars)
                    
                    if not has_typed_any:
                        st.warning("⚠️ 최소 한 개 이상의 빈칸 스펠링을 기입하세요! 모를 경우 '패스하기' 버튼을 누르세요.")
                    else:
                        is_correct = reconstructed_word_str == correct_word.lower()
                        st.session_state.user_answers[current_idx] = reconstructed_word_str
                        st.session_state.current_submitted = True
                        st.session_state.current_correct = is_correct
                        
                        if is_correct:
                            st.session_state.score += 1
                        else:
                            st.session_state.wrong_indices.append(current_idx)
                        st.rerun()
                
                elif pass_btn:
                    # User skipped the word
                    st.session_state.user_answers[current_idx] = "(패스함)"
                    st.session_state.current_submitted = True
                    st.session_state.current_correct = False
                    st.session_state.wrong_indices.append(current_idx)
                    st.rerun()
                        
    else:
        # Display feedback (Correct/Incorrect) after submission
        user_ans = st.session_state.user_answers.get(current_idx, "")
        
        # Display feedback card based on correctness
        if st.session_state.current_correct:
            st.markdown(f"""
                <div class="feedback-card correct-card" style="padding: 1.5rem; margin-top: 1rem; margin-bottom: 1.5rem;">
                    <div style="font-size: 1.8rem; font-weight: 700; margin-bottom: 0.4rem;">🎉 정답입니다!</div>
                    <div style="font-size: 2.4rem; font-family:'Outfit'; font-weight:800; letter-spacing:0.04em; margin-bottom:0.2rem; color:#a7f3d0;">
                        {html.escape(correct_word)}
                    </div>
                    <div style="font-size: 0.95rem; color:#cbd5e1;">철자를 정확하게 마스터했습니다.</div>
                </div>
            """, unsafe_allow_html=True)
            
        else:
            # Reconstruct spelling for visual comparison
            reconstructed_user = reconstruct_word(correct_word, user_ans, q_type)
            
            # Generate diff visual highlights
            user_diff, correct_diff = highlight_spelling_diff(reconstructed_user, correct_word)
            
            # Show original typed input to keep it super clear what they selected
            display_user_typed = user_ans
            if user_ans == "(패스함)":
                display_user_typed = "모름 (패스함)"
            
            st.markdown(f"""
                <h5 style="color: #94a3b8; font-weight: 600; font-size: 0.95rem; margin-bottom: 0.5rem; margin-top: 1rem;">🔍 오답 스펠링 교정 분석:</h5>
                <div class="comparison-table">
                    <div class="comparison-row">
                        <span class="comparison-label">내가 입력한 값:</span>
                        <span class="comparison-val" style="font-family:'Outfit'; font-size:2.2rem; color:#f87171;">
                            {user_diff if user_ans != "(패스함)" else html.escape(display_user_typed)}
                        </span>
                    </div>
                    <div class="comparison-row" style="border-top: 1px solid rgba(255,255,255,0.08);">
                        <span class="comparison-label">올바른 정답 철자:</span>
                        <span class="comparison-val">{correct_diff}</span>
                    </div>
                </div>
                
                <div style="text-align: center; font-size: 0.8rem; color: #64748b; margin-top: -0.4rem; margin-bottom: 1.5rem;">
                    오답 교정 가이드: <span style="color:#f87171; font-weight:700; border-bottom:2px dashed #f87171;">빨간색 표시 부분</span>이 틀린 철자 부위입니다.
                </div>
                
                <div class="feedback-card incorrect-card" style="padding: 1.3rem; margin-bottom: 1.5rem;">
                    <div style="font-size: 1.6rem; font-weight: 700; margin-bottom: 0.2rem;">😢 {"패스한 문제입니다" if user_ans == "(패스함)" else "아쉽게도 틀렸습니다"}</div>
                    <div style="font-size: 1rem;">단어 구조 내 빨간색 밑줄로 표시된 철자 차이를 확인해 보세요.</div>
                </div>
            """, unsafe_allow_html=True)
            
        # Navigation to Next Word or Results
        is_last = (current_idx + 1) == 20
        btn_label = "라운드 도전 완료! 결과 보기 🏆" if is_last else "다음 문제 풀기 ➡️"
        
        st.markdown('<div class="next-btn">', unsafe_allow_html=True)
        if st.button(btn_label, use_container_width=True):
            if is_last:
                pass_score = round_info["pass_score"]
                if st.session_state.score >= pass_score:
                    st.session_state.round_status = "result_pass"
                else:
                    st.session_state.round_status = "result_fail"
            else:
                st.session_state.current_index += 1
                st.session_state.current_submitted = False
                st.session_state.current_correct = False
                st.session_state.audio_trigger = 0
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)


# ---------------- TOURNAMENT ROUND PASS SCREEN ----------------
elif st.session_state.round_status == "result_pass":
    round_idx = st.session_state.tournament_round
    round_info = ROUNDS_INFO[round_idx]
    score = st.session_state.score
    
    if st.session_state.unlocked_round == round_idx and st.session_state.unlocked_round < 3:
        st.session_state.unlocked_round += 1
    elif st.session_state.unlocked_round == round_idx and round_idx == 3:
        st.session_state.unlocked_round = 4
        st.session_state.round_status = "champion"
        st.rerun()
        
    st.markdown(f"""
        <div class="travel-card" style="text-align: center; border-color: rgba(16, 185, 129, 0.5); background: linear-gradient(135deg, rgba(30,41,59,0.5) 0%, rgba(16,185,129,0.08) 100%);">
            <h3 style="color: #34d399; font-weight: 700; font-size: 1.8rem; margin-top: 0;">🎉 {round_info["name"]} 진출 성공!</h3>
            <div class="score-badge">
                {score} <span class="score-total">/ 20</span>
            </div>
            <div style="font-size: 1.4rem; font-weight: 700; color: #f8fafc; margin-top: 0.8rem; margin-bottom: 0.8rem;">
                축하합니다! 기준 점수인 {round_info["pass_score"]}점을 넘어 통과했습니다.
            </div>
            <p style="color: #cbd5e1; font-size: 1.05rem; line-height: 1.6; max-width: 500px; margin: 0 auto;">
                훌륭한 스펠링 정밀성으로 다음 토너먼트 대진표 단계의 락을 정식 해제했습니다.
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.components.v1.html(
        """
        <script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.6.0/dist/confetti.browser.min.js"></script>
        <script>
            setTimeout(function() {
                confetti({
                    particleCount: 80,
                    spread: 60,
                    origin: { y: 0.6 }
                });
            }, 200);
        </script>
        """,
        height=0,
    )
    
    if st.button("🏆 토너먼트 대진표 대시보드로 돌아가기", use_container_width=True):
        st.session_state.round_status = "lobby"
        st.rerun()


# ---------------- TOURNAMENT ROUND FAIL SCREEN ----------------
elif st.session_state.round_status == "result_fail":
    round_idx = st.session_state.tournament_round
    round_info = ROUNDS_INFO[round_idx]
    score = st.session_state.score
    wrong_count = len(st.session_state.wrong_indices)
    
    st.markdown(f"""
        <div class="travel-card" style="text-align: center; border-color: rgba(239, 68, 68, 0.5); background: linear-gradient(135deg, rgba(30,41,59,0.5) 0%, rgba(239,68,68,0.08) 100%);">
            <h3 style="color: #fca5a5; font-weight: 700; font-size: 1.8rem; margin-top: 0;">❌ {round_info["name"]} 탈락</h3>
            <div class="score-badge" style="background: linear-gradient(to right, #fca5a5, #f87171); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
                {score} <span class="score-total">/ 20</span>
            </div>
            <div style="font-size: 1.4rem; font-weight: 700; color: #f8fafc; margin-top: 0.8rem; margin-bottom: 0.8rem;">
                아쉽게도 커트라인 {round_info["pass_score"]}점에 도달하지 못해 탈락했습니다.
            </div>
            <p style="color: #cbd5e1; font-size: 1.05rem; line-height: 1.6; max-width: 500px; margin: 0 auto;">
                오답 노트를 통해 틀린 철자 함정 형태를 눈으로 복습한 뒤 다시 도전해 보세요! 연습을 거치면 극복할 수 있습니다.
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    # ---------------- INTERACTIVE WRONG ANSWERS NOTE (오답노트) ----------------
    if wrong_count > 0:
        st.markdown("""
            <h4 style="color: #f8fafc; font-weight: 700; font-size: 1.3rem; margin-top: 2.5rem; margin-bottom: 1rem; border-left: 4px solid #ef4444; padding-left: 12px;">
                📝 토너먼트 오답 집중 훈련
            </h4>
            <p style="color: #94a3b8; font-size: 0.95rem; margin-bottom: 1.5rem;">
                틀린 철자의 글자 단위 오차 범위 대비를 통해 틀렸던 철자 부위를 명확히 암기하세요.
            </p>
        """, unsafe_allow_html=True)
        
        for w_idx in st.session_state.wrong_indices:
            w_info = st.session_state.stage_words[w_idx]
            user_input_err = st.session_state.user_answers.get(w_idx, "")
            
            # Fetch round context for question type
            w_q_type = get_question_type(round_idx, w_idx)
            
            escaped_meaning = html.escape(w_info["meaning"])
            escaped_pos = html.escape(w_info["part_of_speech"])
            
            # Reconstruct visual string
            reconstructed_user = reconstruct_word(w_info["word"], user_input_err, w_q_type)
            
            # Generate diff visual highlights
            user_diff, correct_diff = highlight_spelling_diff(reconstructed_user, w_info["word"])
            
            display_user_typed = user_input_err
            if user_input_err == "(패스함)":
                display_user_typed = "모름 (패스함)"
            
            st.markdown(f"""
                <div class="review-item">
                    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.5rem;">
                        <span style="font-weight:700; font-size:1.15rem; color:#f1f5f9;">{escaped_meaning} <span style="font-size:0.85rem; font-weight:400; color:#fbbf24; margin-left:6px;">[{escaped_pos}]</span></span>
                        <span class="badge" style="font-size:0.75rem; border:1px solid rgba(239,68,68,0.2); background:rgba(239,68,68,0.08); color:#fca5a5;">철자 재분석 ❌</span>
                    </div>
                    <div style="background:rgba(15,23,42,0.4); border-radius:12px; padding:0.8rem; border:1px solid rgba(255,255,255,0.04); margin-bottom:0.6rem;">
                        <div style="display:flex; justify-content:space-between; align-items:center; padding:0.4rem 0; font-size:0.95rem;">
                            <span style="color:#94a3b8;">내가 입력했던 값:</span>
                            <span style="font-family:'Outfit'; font-weight:700; color:#fca5a5; font-size:1.8rem;">
                                {user_diff if user_input_err != "(패스함)" else html.escape(display_user_typed)}
                            </span>
                        </div>
                        <div style="display:flex; justify-content:space-between; align-items:center; padding:0.4rem 0; font-size:0.95rem; border-top:1px solid rgba(255,255,255,0.05);">
                            <span style="color:#94a3b8;">올바른 정답 철자:</span>
                            <span style="font-family:'Outfit'; font-weight:700; color:#cbd5e1; font-size:1.8rem;">{correct_diff}</span>
                        </div>
                    </div>
                    <div style="font-size:0.9rem; color:#94a3b8; margin-bottom:0.4rem;">
                        📖 <b>단어 클루:</b> {html.escape(w_info['definition_hint'])}
                    </div>
                </div>
            """, unsafe_allow_html=True)
            
            review_audio_url = f"https://dict.youdao.com/dictvoice?type=2&audio={w_info['word']}"
            st.audio(review_audio_url, format="audio/mp3")
            
        st.markdown("<br>", unsafe_allow_html=True)
        
    col_f1, col_f2 = st.columns(2)
    with col_f1:
        if st.button("🔄 해당 라운드 다시 도전하기", use_container_width=True):
            st.session_state.current_index = 0
            st.session_state.score = 0
            st.session_state.user_answers = {}
            st.session_state.wrong_indices = []
            st.session_state.stage_words = []
            st.session_state.used_words = []
            st.session_state.current_submitted = False
            st.session_state.current_correct = False
            st.session_state.audio_trigger = 0
            st.session_state.current_choices = []
            st.session_state.current_choices_idx = -1
            st.session_state.round_status = "playing"
            st.rerun()
    with col_f2:
        if st.button("🚪 대진표 대시보드로 돌아가기", use_container_width=True):
            st.session_state.round_status = "lobby"
            st.rerun()


# ---------------- TOURNAMENT CHAMPION FINALS WIN SCREEN ----------------
elif st.session_state.round_status == "champion":
    st.markdown("""
        <div class="travel-card" style="text-align: center; border-color: rgba(251, 191, 36, 0.7); background: linear-gradient(135deg, rgba(30,41,59,0.6) 0%, rgba(251,191,36,0.1) 100%);">
            <div style="font-size: 8rem; margin-top: 1rem; margin-bottom: 0.5rem; text-shadow: 0 0 40px rgba(251,191,36,0.4);">🏆</div>
            <h2 style="color: #fbbf24; font-weight: 800; font-size: 2.8rem; margin-top: 0; letter-spacing: -0.03em;">스펠링 토너먼트 최종 우승!</h2>
            <div style="font-size: 1.5rem; font-weight: 700; color: #f8fafc; margin-top: 1rem; margin-bottom: 1.5rem;">
                👑 스펠링 마스터 챔피언 트로피 획득 👑
            </div>
            <p style="color: #cbd5e1; font-size: 1.1rem; line-height: 1.8; max-width: 600px; margin: 0 auto;">
                대단합니다! 16강, 8강, 준결승을 넘어 최고 난이도의 스펠링 결승전까지 정답률 85% 이상으로 돌파하셨습니다.<br>
                실시간 레벨업 어휘와 난도 높은 주관식 빈칸 마스킹 함정을 완벽하게 격파하여 최고 철자 권위의 정점에 등극했습니다.
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.components.v1.html(
        """
        <script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.6.0/dist/confetti.browser.min.js"></script>
        <script>
            setTimeout(function() {
                var duration = 8 * 1000;
                var end = Date.now() + duration;

                (function frame() {
                    confetti({
                        particleCount: 8,
                        angle: 60,
                        spread: 75,
                        origin: { x: 0, y: 0.6 }
                    });
                    confetti({
                        particleCount: 8,
                        angle: 120,
                        spread: 75,
                        origin: { x: 1, y: 0.6 }
                    });

                    if (Date.now() < end) {
                        requestAnimationFrame(frame);
                    }
                }());
            }, 300);
        </script>
        """,
        height=0,
    )
    
    if st.button("🔄 토너먼트 처음부터 새 전설 쓰기 (Reset Tournament)", use_container_width=True):
        st.session_state.unlocked_round = 0
        st.session_state.tournament_round = 0
        st.session_state.current_index = 0
        st.session_state.score = 0
        st.session_state.user_answers = {}
        st.session_state.wrong_indices = []
        st.session_state.stage_words = []
        st.session_state.used_words = []
        st.session_state.current_submitted = False
        st.session_state.current_correct = False
        st.session_state.audio_trigger = 0
        st.session_state.current_choices = []
        st.session_state.current_choices_idx = -1
        st.session_state.round_status = "lobby"
        st.rerun()


# FOOTER (Elegant design copyright details)
st.markdown("""
    <div class="footer">
        © 2026 영어 스펠링 토너먼트 마스터(Spelling Tournament) - All rights reserved.<br>
        Powered by character-level diff highlighting, progressive mechanics, and secure web rendering.
    </div>
""", unsafe_allow_html=True)
