"""Build 24 bilingual SEO & GEO/AEO content pages for Somi Kids World plus llms.txt / llms-full.txt."""
from html import escape
import json
from urllib.parse import quote
import build_brand_pages as brand

APP_ID = brand.BASE + '/games/somi-kids-world/#app'
HUB_KO = '/games/somi-kids-world/'
HUB_EN = '/en/games/somi-kids-world/'

# Notice: NEVER reference the separate coloring app slug or package ID on any Somi Kids World page.
PAPER_THEATER_SHOWS = [
    ('무료 기본', 'Free', '아기 돼지 삼 형제', 'The Three Little Pigs'),
    ('무료 기본', 'Free', '토끼와 자라', 'The Rabbit and the Turtle'),
    ('무료 기본', 'Free', '해와 달이 된 오누이', 'The Sun and the Moon'),
    ('유료 팩', 'Paid pack', '신데렐라', 'Cinderella'),
    ('유료 팩', 'Paid pack', '의좋은 형제', 'The Good Brothers'),
    ('유료 팩', 'Paid pack', '금도끼 은도끼', 'The Gold and Silver Axes'),
    ('유료 팩', 'Paid pack', '사자와 생쥐', 'The Lion and the Mouse'),
    ('유료 팩', 'Paid pack', '북풍과 해님', 'North Wind and the Sun'),
    ('유료 팩', 'Paid pack', '여우와 두루미', 'The Fox and the Crane'),
    ('유료 팩', 'Paid pack', '토끼와 거북이', 'Tortoise and the Hare'),
    ('유료 팩', 'Paid pack', '팥죽 할머니와 호랑이', 'Granny and the Tiger'),
    ('유료 팩', 'Paid pack', '청개구리 이야기', 'The Little Green Frog'),
]

STORYBOOK_SERIES = [
    ('VOL.1 · 10권', 'VOL.1 · 10 books', '소미 가족 이야기', 'Somi Family Stories'),
    ('VOL.1 · 10권', 'VOL.1 · 10 books', '콩콩 이야기', 'Kongkong Stories'),
    ('VOL.1 · 10권', 'VOL.1 · 10 books', '한국 전래동화', 'Korean Folk Tales'),
    ('VOL.1 · 10권', 'VOL.1 · 10 books', '세계 명작 극장', 'World Classics Theater'),
    ('VOL.1 · 10권', 'VOL.1 · 10 books', '이솝 생각 놀이터', 'Aesop Thinking Playground'),
    ('VOL.1 · 10권', 'VOL.1 · 10 books', '꼬마 과학자 루루', 'Little Scientist Lulu'),
    ('VOL.1 · 10권', 'VOL.1 · 10 books', '냠냠 꼬마 요리사', 'Yummy Little Chef'),
    ('VOL.1 · 10권', 'VOL.1 · 10 books', '감정 크레용', 'Emotion Crayon'),
    ('VOL.1 · 10권', 'VOL.1 · 10 books', '뮤지컬 그림책 극장', 'Musical Storybook Theater'),
    ('VOL.2 · 30권', 'VOL.2 · 30 books', '위인 한 걸음', 'Great People One Step'),
    ('VOL.2 · 20권', 'VOL.2 · 20 books', '생각 단서 놀이터', 'Thinking Clue Playground'),
]

NURSERY_ALBUMS = [
    ('10곡', '10 tracks', '한글놀이 결과 BGM', 'Word Match Songs'),
    ('9곡', '9 tracks', '소미네 가족', "Somi's Family"),
    ('10곡', '10 tracks', '우리 옛이야기', 'Korean Folk Tales'),
    ('10곡', '10 tracks', '세계명작 음악극장', 'World Classics Theatre'),
    ('40곡', '40 tracks', '뮤지컬 동화극장', 'Musical Storybook Theatre'),
]

MUSIC_INSTRUMENTS = [
    ('자유 연주', 'Free play', '뮤직벨', 'Music Bells'),
    ('자유 연주', 'Free play', '드럼세트', 'Drum Kit'),
    ('자유 연주', 'Free play', '피아노', 'Piano'),
    ('자유 연주', 'Free play', '실로폰', 'Xylophone'),
    ('자유 연주', 'Free play', '손북', 'Hand Drums'),
    ('자유 연주', 'Free play', '흔들 악기', 'Shakers'),
    ('자유 연주', 'Free play', '리듬 악기', 'Rhythm Toys'),
    ('자유 연주', 'Free play', '동물 타악기', 'Animal Percussion'),
]

PLAYGROUND_GAMES = [
    ('구슬놀이 · 무료', 'Marble Run · Free', '빙글빙글 구슬길', "Somi's Marble Maze", 'marble-maze'),
    ('배달 미션 · 무료', 'Delivery · Free', '마을 심부름 (4개 퀘스트)', 'Town Errand (4 Quests)', None),
    ('양치 놀이 · 무료', 'Habit Play · Free', '공룡 양치', 'Dino Toothbrush', None),
    ('응원 경주 · 무료', 'Race · Free', '친구 경주', 'Friend Race', None),
    ('전략 놀이 · 무료', 'Territory · Free', '친구 동네 점령전', 'Neighborhood Challenge', None),
    ('찾기 놀이 · 무료', 'Parade · Free', '친구 퍼레이드', 'Friend Parade', None),
    ('생활 씻기 · 무료', 'Care Play · Free', '머리 감기', 'Hair Wash', None),
    ('생활 씻기 · 무료', 'Care Play · Free', '창문 닦기', 'Window Wipe', None),
    ('생활 씻기 · 무료', 'Care Play · Free', '세차 놀이', 'Car Wash', None),
    ('생활 씻기 · 무료', 'Care Play · Free', '장난감 닦기', 'Clean Toys', None),
    ('생활 씻기 · 무료', 'Care Play · Free', '신발 닦기', 'Clean Shoes', None),
    ('카메라 · 무료', 'Camera · Free', '셀카 놀이 (효과 39종 · 마스크 4종)', 'Selfie Fun (39 Effects · 4 Masks)', None),
    ('감각 놀이 · 무료', 'Sensory · Free', '뽁뽁이 (효과음 8종)', 'Bubble Pop (8 Pop Sounds)', None),
    ('단어 런 · 무료', 'Word Run · Free', '단어 달리기', 'Word Runner', None),
]

FAMILY_VIDEOS = [
    ('1화 · 무료', 'Ep. 1 · Free', '아침 준비하자', 'Get Ready in the Morning'),
    ('2화 · 무료', 'Ep. 2 · Free', '골고루 냠냠', 'Yummy, Balanced Bites'),
    ('3화 · 무료', 'Ep. 3 · Free', '치카치카 반짝', 'Brush, Brush, Sparkle'),
    ('4화 · 무료', 'Ep. 4 · Free', '한글 따라해요', "Let's Learn Hangul"),
    ('5화 · 무료', 'Ep. 5 · Free', '더하기 빼기', 'Add and Subtract'),
    ('6화 · 무료', 'Ep. 6 · Free', '아빠랑 신나게', 'Fun with Dad'),
]

COLORING_SERIES = [
    ('14자', '14 letters', '가나다라', 'Hangul Letters (Ga–Ha)'),
    ('10도안', '10 sheets', '생활 놀이', 'Everyday Play'),
    ('10도안', '10 sheets', '처음 사물', 'First Objects'),
    ('10도안', '10 sheets', '처음 사물 2', 'First Objects 2'),
    ('10도안', '10 sheets', '퍼즐 동물', 'Puzzle Animals'),
]

MARBLE_COURSES = [
    ('가이드 1', 'Guide 1', '또각또각 첫 길', 'First Loop Path'),
    ('가이드 2', 'Guide 2', '빙글 통통 길', 'Spin & Bounce Path'),
    ('가이드 3', 'Guide 3', '공 별 달 그림 문', 'Ball, Star, Moon Picture Gates'),
]

MARBLE_PIECES = [
    ('트랙 부품', 'Track piece', '직선 트랙', 'Straight Track'),
    ('트랙 부품', 'Track piece', '오른쪽 경사 트랙', 'Right Slope'),
    ('트랙 부품', 'Track piece', '왼쪽 경사 트랙', 'Left Slope'),
    ('트랙 부품', 'Track piece', '곡선 트랙', 'Curved Track'),
    ('특수 부품', 'Special piece', '빙글빙글 나선 트랙', 'Spiral Track'),
    ('특수 부품', 'Special piece', '통통 점프 트랙', 'Bouncy Track'),
    ('학습 부품', 'Word gate', '그림 단어 문 (공·별·달)', 'Picture Gate (Ball, Star, Moon)'),
]

TRAFFIC_ZONES = [
    ('구역 1', 'Zone 1', '큰길', 'Main Road'),
    ('구역 2', 'Zone 2', '학교 가는 길', 'School Route'),
    ('구역 3', 'Zone 3', '골목길', 'Alleyway'),
    ('구역 4', 'Zone 4', '더 조심할 때', 'Extra-Careful Crossings'),
]

SAND_TOOLS = [
    ('손 도구', 'Hand tool', '손으로 파기', 'Dig by hand'),
    ('손 도구', 'Hand tool', '손으로 밀기', 'Push by hand'),
    ('손 도구', 'Hand tool', '손으로 덮기', 'Cover by hand'),
    ('놀이 도구', 'Play tool', '갈퀴 (다섯 고랑)', 'Rake (five grooves)'),
    ('물 도구', 'Water tool', '물뿌리개', 'Watering can'),
    ('물 도구', 'Water tool', '스펀지', 'Sponge'),
    ('꾸미기', 'Decor', '작은 모양 도장 (8종)', 'Shape stamps (8 types)'),
    ('지형 도구', 'Terrain', '양동이·롤러 등 총 12가지 그림 도구', 'Bucket, roller & 12 total icon tools'),
]

HANGUL_SCENES = [
    ('장면 1 · 무료', 'Scene 1 · Free', '가족 인사', 'Family Greetings'),
    ('장면 2 · 무료', 'Scene 2 · Free', '아침 식탁', 'Morning Table'),
    ('장면 3', 'Scene 3', '놀이방', 'Playroom'),
    ('장면 4', 'Scene 4', '동물 친구', 'Animal Friends'),
    ('장면 5', 'Scene 5', '탈것', 'Vehicles'),
    ('장면 6', 'Scene 6', '몸과 표정', 'Body & Feelings'),
    ('장면 7', 'Scene 7', '옷 입기', 'Clothes & Bag'),
    ('장면 8', 'Scene 8', '씻기 시간', 'Bath Time'),
    ('장면 9', 'Scene 9', '바깥 산책', 'Outside Walk'),
    ('장면 10', 'Scene 10', '잠자리', 'Bedtime Room'),
]

CONTENT_PAGES = [
    dict(
        slug='paper-theater',
        icon='🎭',
        color='peach',
        name=['종이 인형극장', "Somi's Paper Theater"],
        short=['한지 무대 종이 인형극 12편', '12 hanji puppet theater shows'],
        title=['소미 종이 인형극장 (12편) | 소미 키즈월드 · CrayonSmile', "Somi's Paper Theater (12 Shows) | Somi Kids World · CrayonSmile"],
        desc=[
            '한지 질감의 종이 인형과 붉은 커튼 무대, 성우 연기와 오리지널 보컬 삽입곡, 하단 자막 자동 진행이 어우러진 어린이 종이 인형극 12편을 소미 키즈월드에서 만나보세요. 3편은 무료, 9편은 유료 팩과 전체팩 Vol.1에 포함됩니다.',
            'Watch 12 Korean hanji-textured Paper Theater shows inside Somi Kids World with voice acting, original vocal songs, and auto-playing subtitles. 3 shows are free; 9 episodes are in the paid pack and Complete Pack Vol. 1.',
        ],
        h1=['소미 종이 인형극장 (12편)', "Somi's Paper Theater (12 Shows)"],
        summary=[
            '소미 종이 인형극장은 소미 키즈월드(Android) 안에서 즐기는 광고 없는 한국어 어린이 인형극입니다. 한지 질감의 종이 인형과 붉은 커튼 무대, 성우 연기, 오리지널 보컬 삽입곡, 하단 자막 자동 진행으로 전래동화와 세계명작 12편을 보여줍니다. 기본 앱 설치 시 아기 돼지 삼 형제·토끼와 자라·해와 달이 된 오누이 3편을 무료로 볼 수 있습니다.',
            "Somi's Paper Theater is an ad-free Korean puppet theater experience inside the Somi Kids World Android app. Across 12 hanji-textured stage shows featuring voice acting, original vocal songs, and auto-playing subtitles, children enjoy classic fairy tales and Korean folk stories. Three shows are free in the base app, and nine more are available via the paid pack or Complete Pack Vol. 1.",
        ],
        facts=[
            (['소속 앱', 'App'], ['소미 키즈월드 (Android)', 'Somi Kids World (Android)']),
            (['이용 비용', 'Pricing'], ['무료 3편 · 유료 팩 9편 (전체팩 Vol.1 포함)', '3 free · 9 paid pack (in Complete Pack Vol. 1)']),
            (['공연 언어', 'Language'], ['한국어 공연 (자막 자동 진행)', 'Korean audio & auto subtitles']),
            (['가족 녹음', 'Family Voice'], ['미포함 · 광고/계정 없음', 'Not included · No ads or account']),
        ],
        features=[
            ('한지 무대와 종이 인형', '종이 질감 원화와 붉은 커튼, 무대 전환, 커튼콜 연출로 극장에 온 듯한 몰입감을 줍니다.',
             'Hanji stage & curtain calls', 'Textured paper art, red stage curtains, scene transitions, and curtain calls feel like a real puppet show.'),
            ('성우 연기와 보컬 삽입곡', '작품마다 캐릭터 성우 연기와 오리지널 보컬 삽입곡, 가사 흐름을 함께 즐길 수 있습니다.',
             'Voice acting & vocal songs', 'Each episode pairs expressive Korean voice acting with original vocal songs and music.'),
            ('자막 자동 진행과 오프라인 시청', '하단 자막이 자동으로 이어져 아이 혼자서도 편하게 보며, 받은 공연은 인터넷 없이 재생됩니다.',
             'Auto subtitles & offline play', 'Bottom subtitles progress automatically, and downloaded episodes play offline without ads.'),
        ],
        catalog_title=['수록 작품 전체 목록 (12편)', 'Full Episode List (12 Shows)'],
        catalog_intro=['무료 기본 3편은 앱 설치 후 바로 감상할 수 있고, 나머지 9편은 보호자 영역의 종이 인형극 팩 또는 전체팩 Vol.1 구매 후 서가에서 바로 다운로드합니다.', 'The first 3 episodes are free upon installation. The remaining 9 episodes are unlocked through the Paper Theater pack or Complete Pack Vol. 1 in the parent area and downloaded straight from the shelf.'],
        catalog_items=PAPER_THEATER_SHOWS,
        shots=[
            ('paper_theater_lobby.png', ['소미 종이 인형극장 로비 화면 (12편 목록)', "Somi's Paper Theater lobby (12 shows)"]),
            ('paper_theater_stage.png', ['한지 무대 종이 인형극 공연 장면', 'Hanji paper theater stage performance']),
        ],
        faqs=[
            ('pt-free', '어린이 종이 인형극을 무료로 볼 수 있나요?', 'Is Paper Theater free to watch?',
             '네. 소미 키즈월드를 무료로 설치하면 아기 돼지 삼 형제, 토끼와 자라, 해와 달이 된 오누이 3편을 무료로 볼 수 있습니다. 나머지 9편은 유료 종이 인형극 팩과 전체팩 Vol.1에 포함됩니다.',
             'Yes. Installing Somi Kids World free unlocks 3 Paper Theater shows: The Three Little Pigs, The Rabbit and the Turtle, and The Sun and the Moon. The other 9 shows are included in the paid Paper Theater pack and Complete Pack Vol. 1.'),
            ('pt-english', '종이 인형극도 영어로 재생되나요?', 'Are Paper Theater shows available in English?',
             '종이 인형극 12편은 한국어 공연 콘텐츠로 제공됩니다. 영어 화면을 사용할 때는 한국어 공연 안내와 함께 영어 동화책·단어 놀이·놀이터 게임을 이용할 수 있습니다.',
             'All 12 Paper Theater shows are performed in Korean. When using the English interface, families can also enjoy English storybooks, word matching, coloring, puzzles, and playground mini-games.'),
            ('pt-record', '종이 인형극에도 부모 목소리를 녹음할 수 있나요?', 'Does Paper Theater include parent voice recording?',
             '아니요. 종이 인형극은 완성된 성우 연기와 보컬 삽입곡을 감상하는 공연이라 가족 녹음이 포함되지 않습니다. 가족 목소리 녹음은 시작 인사와 동화책 140권 및 지원 활동에서 기기 내부에 저장해 이용합니다.',
             'No. Paper Theater focuses on curated voice-acted performances and vocal songs, so family recording is not included. Guardian voice recording is supported for greetings, all 140 storybooks, and selected activities, stored locally on the device.'),
            ('pt-offline', '다운로드하면 인터넷 없이도 볼 수 있나요?', 'Can children watch downloaded shows offline?',
             '네. 기기에 설치·다운로드된 종이 인형극은 오프라인에서 광고 없이 시청할 수 있습니다. 구매한 9편은 서가에서 바로 눌러 내려받을 수 있습니다.',
             'Yes. Installed or downloaded episodes play offline without ads. Purchased episodes can be downloaded directly from the Paper Theater shelf.'),
        ],
        related=['storybooks', 'nursery-songs', 'traffic-safety', 'sand-garden'],
    ),
    dict(
        slug='traffic-safety',
        icon='🚦',
        color='mint',
        name=['초록불 탐험대', 'Green Light Explorers'],
        short=['무료 3D 교통안전 게임 · 21미션', 'Free 3D traffic safety · 21 missions'],
        title=['초록불 탐험대 | 무료 3D 어린이 교통안전 게임 · 소미 키즈월드', 'Green Light Explorers | Free 3D Kids Traffic Safety Game · Somi Kids World'],
        desc=[
            '초록불 탐험대는 소미 키즈월드에서 무료로 즐기는 3D 어린이 교통안전 게임입니다. 큰길·학교 가는 길·골목길·더 조심할 때 4개 구역 21개 미션(별 63개)으로 안전한 길 건너기 5단계 약속을 익힙니다.',
            'Green Light Explorers is a free 3D kids traffic safety game inside Somi Kids World (Korean mode). Across 4 zones and 21 missions (63 stars), children practice the 5-step safe road-crossing habit.',
        ],
        h1=['초록불 탐험대 (무료 3D 교통안전 게임)', 'Green Light Explorers (Free 3D Traffic Safety Game)'],
        summary=[
            '초록불 탐험대는 광고 없는 어린이 학습 앱 소미 키즈월드에 무료로 포함된 3D 교통안전 게임입니다(한국어 모드). 횡단보도, 학교 가는 길, 골목길 등 4개 구역 21개 미션에서 멈추기 → 살피기 → 손 들기 → 차 멈춤 확인 → 건너기의 5단계 길 건너기 약속을 직접 조작하며 익힙니다. 보호자 확인 화면을 거쳐 미션별 별 기록과 화면 설정을 관리할 수 있습니다.',
            'Green Light Explorers is a free 3D traffic safety game included in the ad-free Somi Kids World Android app (Korean mode). Children practice the 5-step safe road-crossing habit—stop, look, raise a hand, confirm cars stop, and cross—across 4 zones and 21 missions (63 stars). Parents can review progress and settings behind a parent gate.',
        ],
        facts=[
            (['소속 앱', 'App'], ['소미 키즈월드 (Android)', 'Somi Kids World (Android)']),
            (['이용 비용', 'Pricing'], ['완전 무료 (기본 앱 포함)', 'Free (included in base app)']),
            (['구성 규모', 'Content'], ['4개 구역 · 21개 미션 · 별 63개', '4 road zones · 21 missions · 63 stars']),
            (['지원 언어', 'Language'], ['한국어 모드 전용 · 광고 없음', 'Korean mode · Zero ads']),
        ],
        features=[
            ('길 건너는 5단계 약속 체험', '멈추기, 좌우 살피기, 손 들기, 차 멈춤 확인, 안전하게 건너기를 3D 횡단보도에서 몸으로 익힙니다.',
             '5-step safe crossing habit', 'Children practice stop, look, raise a hand, confirm cars stop, and cross in interactive 3D crosswalks.'),
            ('생활 밀착 4개 구역 21개 미션', '큰길부터 학교 가는 길, 시야가 좁은 골목길, 더 조심할 상황까지 단계별로 연습합니다.',
             '4 realistic zones & 21 missions', 'Progress from main roads to school routes, narrow alleys, and extra-careful crossing situations.'),
            ('보호자 확인 기록 화면', '보호자 확인을 거쳐 아이가 모은 별 기록과 화면 설정을 안전하게 확인할 수 있습니다.',
             'Parent-gated progress view', 'A guardian gate protects the star-progress report and display settings inside the app.'),
        ],
        catalog_title=['4개 교통안전 구역 (총 21개 미션)', '4 Traffic Safety Zones (21 Missions)'],
        catalog_intro=['각 미션마다 최대 별 3개(총 63개)를 모으며 일상 속 안전한 보행 습관을 반복해 익힙니다.', 'Children collect up to 3 stars per mission (63 total) while repeating everyday pedestrian safety habits.'],
        catalog_items=TRAFFIC_ZONES,
        shots=[
            ('traffic_safety_mission.png', ['초록불 탐험대 3D 교통안전 미션 화면', 'Green Light Explorers 3D traffic safety mission']),
        ],
        faqs=[
            ('ts-free', '초록불 탐험대는 광고나 추가 결제가 있나요?', 'Is Green Light Explorers free and ad-free?',
             '아니요. 초록불 탐험대는 소미 키즈월드 기본 앱에 무료로 포함되며, 광고나 별도 결제 없이 4개 구역 21개 미션을 모두 이용할 수 있습니다.',
             'No extra purchase or ads. Green Light Explorers is included free in the Somi Kids World base app with all 4 zones and 21 missions unlocked.'),
            ('ts-age', '어떤 어린이에게 추천하나요?', 'Which children is it designed for?',
             '횡단보도 신호와 골목길 안전 수칙을 놀이로 익히고 싶은 유아와 초등 저학년 어린이에게 적합합니다. 태블릿 큰 화면과 가로·세로 회전을 지원합니다.',
             'It is designed for preschool and early-elementary children learning crosswalk signals and street-safety habits, optimized for Android tablets in both landscape and portrait modes.'),
            ('ts-lang', '초록불 탐험대는 영어 모드에서도 보이나요?', 'Is it available in English mode?',
             '현재 초록불 탐험대는 한국어(ko-KR) 홈 화면에서 이용할 수 있는 무료 3D 모드입니다. 영어 모드에서는 한글을 제외한 영어 학습·동화책·퍼즐·놀이터 게임을 이용할 수 있습니다.',
             'Green Light Explorers is currently available from the Korean (ko-KR) home screen. English mode offers word matching, storybooks, coloring, puzzles, songs, and playground mini-games.'),
        ],
        related=['sand-garden', 'marble-maze', 'playground-games', 'paper-theater'],
    ),
    dict(
        slug='sand-garden',
        icon='🏖️',
        color='butter',
        name=['모래 정원', 'Sand Garden'],
        short=['무료 3D 모래·물 감각 놀이', 'Free 3D sand & water play'],
        title=['모래 정원 | 무료 3D 어린이 모래놀이 게임 · 소미 키즈월드', 'Sand Garden | Free 3D Kids Sand Play Game · Somi Kids World'],
        desc=[
            '모래 정원은 소미 키즈월드에서 무료로 즐기는 3D 모래·물길 감각 놀이 게임입니다. 손으로 파기·밀기·덮기, 갈퀴, 물뿌리개, 스펀지, 모양 도장 등 12종 그림 도구와 6개 해변·강 장면, 7종 생물을 지원합니다.',
            'Sand Garden is a free 3D sensory sand-and-water play game inside Somi Kids World (Korean mode), featuring 12 icon-first tools, 6 beach and river scenes, 7 sea creatures, and auto-save.',
        ],
        h1=['모래 정원 (무료 3D 모래놀이 게임)', 'Sand Garden (Free 3D Sand & Water Play)'],
        summary=[
            '모래 정원은 광고 없이 무료로 즐기는 어린이 3D 모래놀이 게임으로, 소미 키즈월드 기본 앱에 포함되어 있습니다(한국어 모드). 손으로 모래를 파고 밀고 덮으며 고랑과 둑, 물길을 만들고, 갈퀴·물뿌리개·스펀지·모양 도장 등 12가지 그림 도구를 글자 메뉴 없이 바로 다룹니다. 6개의 해변·강 장면과 바닷가 생물 7종, 자동 품질 조절, 나갈 때 자동 저장을 지원합니다.',
            'Sand Garden is a free, ad-free 3D sand-and-water sensory game included in the Somi Kids World Android app (Korean mode). Kids dig, push, and cover sand by hand, carve river channels, and play with 12 icon-first tools—no reading required. It features 6 beach and river scenes, 7 sea creatures, automatic quality scaling, and auto-save on exit.',
        ],
        facts=[
            (['소속 앱', 'App'], ['소미 키즈월드 (Android)', 'Somi Kids World (Android)']),
            (['이용 비용', 'Pricing'], ['완전 무료 (기본 앱 포함)', 'Free (included in base app)']),
            (['도구·장면', 'Tools & Scenes'], ['12종 그림 도구 · 6개 장면 · 생물 7종', '12 icon tools · 6 scenes · 7 creatures']),
            (['지원 언어', 'Language'], ['한국어 모드 · 자동 저장·품질 조절', 'Korean mode · Auto-save & quality']),
        ],
        features=[
            ('글자 없이 다루는 12종 그림 도구', '손 파기·밀기·덮기, 갈퀴, 물뿌리개, 스펀지, 작은 모양 도장 8종을 큰 그림 단추로 쉽게 고릅니다.',
             '12 icon-first play tools', 'Large picture buttons let kids switch between hand digging, pushing, covering, raking, watering, sponge, and shape stamps.'),
            ('6개 해변·강 장면과 생물 7종', '파도와 조수가 살아 있는 해변·강 장면을 고르고 귀여운 바닷가 생물 7종을 배치해 꾸밉니다.',
             '6 beach scenes & 7 creatures', 'Pick from 6 coastal and river scenes with tides and decorate them with 7 playful creatures.'),
            ('기기 맞춤 자동 품질과 자동 저장', '태블릿 사양에 맞춰 자동으로 해상도·품질을 조절하며, 놀이를 나가면 자동으로 저장되어 다음번에 이어합니다.',
             'Auto quality & auto-save', 'Performance scales automatically to fit each tablet, and sand creations save automatically when leaving.'),
        ],
        catalog_title=['주요 모래놀이 도구', 'Featured Sand Play Tools'],
        catalog_intro=['글자를 아직 못 읽는 아이도 그림 단추만 눌러 자유롭게 모래와 물을 만져볼 수 있습니다.', 'Designed so pre-readers can sculpt sand and water independently with icon-only buttons.'],
        catalog_items=SAND_TOOLS,
        shots=[
            ('sand_garden.png', ['모래 정원 3D 모래·물길 놀이 화면', 'Sand Garden 3D sand and water play']),
        ],
        faqs=[
            ('sg-free', '모래 정원 게임은 무료로 이용할 수 있나요?', 'Is Sand Garden free to play?',
             '네. 소미 키즈월드를 Google Play에서 무료로 설치하면 추가 결제나 광고 없이 모래 정원의 모든 도구와 6개 장면을 무료로 즐길 수 있습니다.',
             'Yes. Installing Somi Kids World free on Google Play gives full access to all 12 Sand Garden tools and 6 scenes with no ads or extra purchase.'),
            ('sg-save', '만든 모래성은 저장되나요?', 'Are sand creations saved?',
             '네. 놀이를 마치거나 나가면 기기 내부에 자동으로 저장되어 다음에 들어왔을 때 이어서 놀 수 있습니다. 외부 서버로 전송하지 않습니다.',
             'Yes. Sand creations are saved automatically on the local device when exiting so children can continue next time. Nothing is uploaded externally.'),
            ('sg-tablet', '사양이 낮은 태블릿에서도 부드럽게 돌아가나요?', 'Does it run smoothly on budget tablets?',
             '모래 정원은 기기 사양을 확인해 자동으로 낮음·중간·높음 품질과 격자를 조절합니다. 보급형 Android 태블릿에서도 안정적으로 플레이할 수 있도록 설계했습니다.',
             'Sand Garden automatically selects low, medium, or high quality and terrain resolution based on device specs for smooth play on Android tablets.'),
        ],
        related=['traffic-safety', 'marble-maze', 'playground-games', 'coloring-stickers'],
    ),
    dict(
        slug='marble-maze',
        icon='🔮',
        color='peach',
        name=['빙글빙글 구슬길', "Somi's Marble Maze"],
        short=['무료 구슬놀이 · 마블런 트랙 조립', 'Free marble run & track builder'],
        title=['빙글빙글 구슬길 | 무료 어린이 구슬놀이·마블런 게임 · 소미 키즈월드', "Somi's Marble Maze | Free Kids Marble Run Game · Somi Kids World"],
        desc=[
            '빙글빙글 구슬길은 소미 키즈월드 놀이동산에 무료로 포함된 어린이 구슬놀이(마블런) 게임입니다. 직선·경사·곡선·나선·통통 점프·그림 단어 문 7종 트랙 부품과 3개 가이드 코스, 자유 조립 모드로 구슬을 굴려보세요.',
            "Somi's Marble Maze is a free kids marble run game in Somi Kids World's Playground. Build tracks with 7 pieces across 3 guided courses or free-build mode and roll up to 5 marbles.",
        ],
        h1=['빙글빙글 구슬길 (어린이 구슬놀이 게임)', "Somi's Marble Maze (Marble Run Track Game)"],
        summary=[
            '빙글빙글 구슬길은 소미 키즈월드 놀이동산에 무료로 포함된 어린이 구슬놀이·마블런 트랙 조립 게임입니다. 한국어와 영어를 모두 지원하며, 7종 트랙 부품(직선, 오른쪽·왼쪽 경사, 곡선, 빙글빙글 나선, 통통 점프, 그림 단어 문)을 최대 18개까지 연결해 구슬을 최대 5개까지 동시에 굴립니다. 또각또각 첫 길·빙글 통통 길·공 별 달 그림 문 3개 가이드 코스와 자유 만들기를 제공합니다.',
            "Somi's Marble Maze is a free marble run track-building game inside Somi Kids World's Playground for both Korean and English modes. Children snap together up to 18 track pieces from 7 shapes—straight, left/right slopes, curves, spirals, bouncy pads, and word gates—and roll up to 5 marbles simultaneously across 3 guided courses or free-build mode.",
        ],
        facts=[
            (['소속 앱', 'App'], ['소미 키즈월드 · 놀이동산', 'Somi Kids World · Playground']),
            (['이용 비용', 'Pricing'], ['완전 무료 (한국어·영어)', 'Free (Korean & English)']),
            (['트랙·구슬', 'Tracks & Marbles'], ['부품 7종 (최대 18개) · 구슬 최대 5개', '7 piece types (up to 18) · up to 5 marbles']),
            (['코스 구성', 'Courses'], ['가이드 3코스 + 자유 조립 · 스티커 보상', '3 guided courses + free build · stickers']),
        ],
        features=[
            ('쉬운 자석 스냅 트랙 조립', '반짝이는 노란 + 연결점을 눌러 트랙을 착 붙이면 유아도 헷갈리지 않고 루프를 완성합니다.',
             'Snap-friendly track building', 'Glowing yellow + connectors guide young children to snap tracks together without frustration.'),
            ('특수 기믹과 그림 단어 문', '빙글빙글 나선 트랙과 통통 점프, 공·별·달 그림 단어 문을 지나며 소리와 반응이 살아납니다.',
             'Spirals, bounces & word gates', 'Spiral loops, bouncy tracks, and Ball/Star/Moon picture gates add playful physics and word learning.'),
            ('가이드 완성 후 스티커 보상', '또각또각 첫 길, 빙글 통통 길, 공 별 달 그림 문 3개 가이드를 완성할 때마다 스티커를 모읍니다.',
             'Sticker rewards for every guide', 'Completing each guided track unlocks a collectible sticker in the Family Sticker Book.'),
        ],
        catalog_title=['가이드 코스 3종 & 트랙 부품 7종', '3 Guided Courses & 7 Track Pieces'],
        catalog_intro=['따라 만들기 가이드 코스로 규칙을 익힌 뒤, 자유롭게 나만의 마블런 코스를 만들어 볼 수 있습니다.', 'Start with 3 guided loops to learn how tracks connect, then build custom marble runs freely.'],
        catalog_items=MARBLE_COURSES + MARBLE_PIECES,
        shots=[
            ('marble_maze_run.png', ['빙글빙글 구슬길 완성 트랙 주행 화면 (영어 모드 예시)', "Somi's Marble Maze completed track rolling"]),
            ('marble_maze_build.png', ['빙글빙글 구슬길 트랙 조립 화면 (7종 부품)', "Somi's Marble Maze track builder (7 piece types)"]),
        ],
        faqs=[
            ('mm-free', '어린이 구슬놀이 게임 빙글빙글 구슬길은 무료인가요?', "Is Somi's Marble Maze free?",
             '네. 소미 키즈월드 놀이동산의 14가지 미니게임 중 하나로, 별도 결제나 광고 없이 한국어·영어 모드 모두에서 무료로 즐길 수 있습니다.',
             'Yes. It is one of 14 free Playground mini-games in Somi Kids World, available in both Korean and English with zero ads.'),
            ('mm-where', '앱에서 구슬놀이는 어디에 있나요?', 'Where can I find the marble game in the app?',
             '소미 키즈월드 홈 화면에서 [놀이동산] 카드를 누르면 첫 번째 메뉴인 [빙글빙글 구슬길]에서 바로 시작할 수 있습니다.',
             "Open the Playground card on Somi Kids World's home screen and tap Marble Maze right at the front of the grid."),
            ('mm-limit', '트랙과 구슬은 몇 개까지 놓을 수 있나요?', 'How many tracks and marbles can children use?',
             '한 코스에 트랙 부품을 최대 18개까지 연결할 수 있고, 구슬을 최대 5개까지 추가해 동시에 굴려볼 수 있습니다.',
             'Children can connect up to 18 track pieces per loop and drop up to 5 marbles at the same time.'),
        ],
        related=['playground-games', 'sand-garden', 'traffic-safety', 'jigsaw-puzzle'],
    ),
    dict(
        slug='jigsaw-puzzle',
        icon='🧩',
        color='rose',
        name=['직소 퍼즐', 'Jigsaw Puzzles'],
        short=['101종 그림 퍼즐 · 6/12/24조각', '101 picture puzzles · 6/12/24 pieces'],
        title=['직소 퍼즐 | 광고 없는 유아·어린이 퍼즐 게임 · 소미 키즈월드', 'Jigsaw Puzzles | Ad-Free Kids Picture Puzzle Game · Somi Kids World'],
        desc=[
            '소미 키즈월드 직소 퍼즐은 광고 없이 집중력을 키우는 어린이 퍼즐 게임입니다. 전래동화·명작·동물·일상 그림 101종을 6조각·12조각·24조각 3단계 난이도로 맞추고 완성 보상을 받아보세요.',
            'Somi Kids World Jigsaw Puzzles offers 101 ad-free picture puzzles across folk tales, storybooks, animals, and everyday scenes with 6, 12, and 24-piece difficulty levels.',
        ],
        h1=['직소 퍼즐 (유아·어린이 퍼즐 게임)', 'Jigsaw Puzzles (Ad-Free Kids Puzzle Game)'],
        summary=[
            '소미 키즈월드 직소 퍼즐은 동화책 표지, 한국 전래동화, 귀여운 동물, 일상 장면 등 101종의 그림 퍼즐을 제공하는 광고 없는 어린이 퍼즐 게임입니다. 6조각(쉬움)·12조각(보통)·24조각(어려움) 3단계 난이도를 지원해 유아부터 초등 저학년까지 스스로 완성하며 집중력과 공간 감각을 기릅니다. 일부 기본 퍼즐(약 20%)은 무료이며 전체 퍼즐은 유료 팩으로 확장할 수 있습니다.',
            'Jigsaw Puzzles inside Somi Kids World gives kids 101 ad-free picture puzzles drawn from folk tales, storybooks, animals, and everyday scenes. With 6-piece (Easy), 12-piece (Normal), and 24-piece (Hard) modes, children build focus and spatial reasoning at their own pace. Starter puzzles (~20%) are free, with the full set unlocked via a paid pack.',
        ],
        facts=[
            (['소속 앱', 'App'], ['소미 키즈월드 (Android)', 'Somi Kids World (Android)']),
            (['이용 비용', 'Pricing'], ['무료 기본 약 20% · 유료 확장 가능', 'Free starter (~20%) · Paid expansion']),
            (['퍼즐·난이도', 'Puzzles & Levels'], ['101종 그림 · 6 / 12 / 24조각', '101 puzzles · 6 / 12 / 24 pieces']),
            (['지원 언어', 'Language'], ['한국어·영어 · 광고 없음', 'Korean & English · Zero ads']),
        ],
        features=[
            ('101종의 풍성한 그림 퍼즐', '전래동화·명작 동화책 그림과 동물, 일상 생활 장면 등 아이에게 친숙한 그림 101종을 고를 수 있습니다.',
             '101 familiar picture puzzles', 'Choose from 101 warm illustrations spanning folk tales, storybooks, animals, and daily scenes.'),
            ('아이 발달에 맞춘 3단계 조각 수', '처음 시작하는 유아용 6조각부터 12조각, 도전 욕구를 깨우는 24조각까지 자유롭게 바꿀 수 있습니다.',
             '3 child-friendly piece counts', 'Switch between 6-piece, 12-piece, and 24-piece boards as confidence grows.'),
            ('착 붙는 손맛과 완성 축하 연출', '조각을 맞추면 경쾌한 효과음과 반짝이 보상 연출이 나오고 스티커북으로 성취감이 이어집니다.',
             'Satisfying snap & rewards', 'Gentle audio snaps and celebratory animations reward every completed puzzle with stickers.'),
        ],
        catalog_title=None,
        catalog_intro=None,
        catalog_items=None,
        shots=[
            ('직소퍼즐.png', ['소미 키즈월드 직소 퍼즐 플레이 화면', 'Somi Kids World jigsaw puzzle gameplay']),
        ],
        faqs=[
            ('jp-pieces', '어린이 퍼즐 조각 수는 몇 단계인가요?', 'How many puzzle piece levels are available?',
             '쉬움 6조각, 보통 12조각, 어려움 24조각의 3단계 난이도를 지원해 만 3~7세 어린이가 수준에 맞게 선택할 수 있습니다.',
             'There are 3 difficulty levels: Easy (6 pieces), Normal (12 pieces), and Hard (24 pieces) to suit young children as they grow.'),
            ('jp-count', '퍼즐 그림은 몇 종류가 있나요?', 'How many puzzles are included?',
             '현재 목록에 101종의 직소 퍼즐이 수록되어 있으며, 그중 약 20%의 기본 퍼즐을 무료로 바로 즐길 수 있습니다.',
             'The shelf currently offers 101 visible picture puzzles, with roughly 20% available free to start.'),
            ('jp-ads', '퍼즐 도중 광고가 뜨지 않나요?', 'Are there pop-up ads while solving puzzles?',
             '네. 소미 키즈월드는 앱 전체에 광고가 없어 아이가 퍼즐에 집중하는 흐름이 끊기지 않습니다.',
             'No. Somi Kids World has zero ads throughout the entire app so play is never interrupted.'),
        ],
        related=['coloring-stickers', 'marble-maze', 'playground-games', 'storybooks'],
    ),
    dict(
        slug='nursery-songs',
        icon='🎵',
        color='mint',
        name=['동요 & 음악 교실', 'Songs & Music Class'],
        short=['동요 5앨범 79곡 · 악기 8종', '5 albums (79 songs) · 8 instruments'],
        title=['어린이 동요 79곡 & 음악 교실 (8종 악기) | 소미 키즈월드', '79 Kids Songs & Music Class (8 Instruments) | Somi Kids World'],
        desc=[
            '소미 키즈월드에서 광고 없는 어린이 동요 5개 앨범 79곡(우리 옛이야기·소미네 가족·세계명작·뮤지컬 동화극장)을 듣고, 피아노·실로폰·드럼 등 8종 악기를 음악 교실에서 자유롭게 연주하세요.',
            'Listen to 79 ad-free children’s songs across 5 albums (including Korean Folk Tales and Somi’s Family) and freely play 8 musical instruments in Somi Kids World’s Music Class.',
        ],
        h1=['동요 & 음악 교실 (79곡 · 8종 악기)', 'Nursery Songs & Music Class (79 Songs · 8 Instruments)'],
        summary=[
            '소미 키즈월드 동요와 음악 교실은 광고 없이 오프라인으로 즐기는 어린이 음악 공간입니다. 5개 앨범(한글놀이 결과 BGM 10곡, 소미네 가족 9곡, 우리 옛이야기 10곡, 세계명작 음악극장 10곡, 뮤지컬 동화극장 40곡) 총 79곡을 한 곡·이어서·섞어서 모드로 들을 수 있고, 음악 교실에서는 피아노·실로폰·뮤직벨·드럼세트 등 8종 악기를 자유롭게 연주합니다.',
            'Somi Kids World pairs a 79-track ad-free song library with an 8-instrument free-play Music Class. Five albums—Word Match Songs (10), Somi’s Family (9), Korean Folk Tales (10), World Classics Theatre (10), and Musical Storybook Theatre (40)—support Single, Album, and Shuffle playback, while Music Class invites kids to explore bells, drums, piano, xylophone, and more.',
        ],
        facts=[
            (['소속 앱', 'App'], ['소미 키즈월드 (Android)', 'Somi Kids World (Android)']),
            (['동요 앨범', 'Song Library'], ['5개 앨범 · 총 79곡', '5 albums · 79 total tracks']),
            (['음악 교실', 'Music Class'], ['8종 악기 자유 연주 모드', '8 free-play instruments']),
            (['재생 기능', 'Playback'], ['한 곡 · 이어서 · 섞어서 / 오프라인', 'Single · Album · Shuffle / Offline']),
        ],
        features=[
            ('5개 앨범 79곡 동요 라이브러리', '신규 우리 옛이야기 앨범(10곡)을 포함해 전래·명작·생활 동요까지 풍성하게 수록했습니다.',
             '5 albums & 79 kids songs', 'Includes the Korean Folk Tales album (10 tracks), Somi’s Family songs, Word Match tunes, and musical story tracks.'),
            ('한 곡 · 이어서 · 섞어서 재생', '아이가 좋아하는 곡을 반복해서 듣거나 앨범 전체를 순서대로·랜덤으로 편안하게 감상합니다.',
             'Single, album & shuffle modes', 'Replay a favorite song, listen to an album straight through, or shuffle tracks easily.'),
            ('8종 악기 자유 연주 음악 교실', '점수 경쟁 없이 뮤직벨·드럼·피아노·실로폰·손북·흔들 악기·리듬 악기·동물 타악기를 두드려봅니다.',
             'Pressure-free 8-instrument play', 'No scores or timers—just free exploration with bells, drums, piano, xylophone, hand drums, shakers, and percussion.'),
        ],
        catalog_title=['동요 5개 앨범 (79곡) & 음악 교실 악기 8종', '5 Song Albums (79 Tracks) & 8 Instruments'],
        catalog_intro=['동요는 앱과 팩이 내려받아진 상태에서 광고 없이 바로 재생할 수 있습니다(유료 동화책 연동 곡은 팩 상태에 따름).', 'Songs play ad-free offline once installed; songs linked to paid storybook packs follow pack ownership.'],
        catalog_items=NURSERY_ALBUMS + MUSIC_INSTRUMENTS,
        shots=[
            ('동요.png', ['소미 키즈월드 동요 앨범 라이브러리 화면', 'Somi Kids World nursery songs library']),
            ('음악교실.png', ['소미 키즈월드 음악 교실 자유 연주 화면', 'Somi Kids World Music Class free play']),
        ],
        faqs=[
            ('ns-count', '동요는 몇 곡이 들어 있나요?', 'How many songs are included?',
             '5개 앨범에 총 79곡이 들어 있습니다. 한글놀이 결과 BGM 10곡, 소미네 가족 9곡, 우리 옛이야기 10곡, 세계명작 음악극장 10곡, 뮤지컬 동화극장 40곡입니다.',
             'There are 79 tracks across 5 albums: Word Match Songs (10), Somi’s Family (9), Korean Folk Tales (10), World Classics Theatre (10), and Musical Storybook Theatre (40).'),
            ('ns-instruments', '음악 교실에서는 어떤 악기를 연주할 수 있나요?', 'Which instruments can kids play in Music Class?',
             '뮤직벨, 드럼세트, 피아노, 실로폰, 손북, 흔들 악기, 리듬 악기, 동물 타악기 등 8종 악기를 자유 연주로 체험할 수 있습니다.',
             'Children can freely play 8 instruments: Music Bells, Drum Kit, Piano, Xylophone, Hand Drums, Shakers, Rhythm Toys, and Animal Percussion.'),
            ('ns-ads', '동요 듣는 중간에 광고가 나오나요?', 'Do ads interrupt the songs?',
             '아니요. 소미 키즈월드에는 광고가 전혀 없어 아이가 동요를 듣고 악기를 연주할 때 방해받지 않습니다.',
             'No. Somi Kids World has zero ads, so music playback and instrument play are never interrupted.'),
        ],
        related=['paper-theater', 'storybooks', 'family-videos', 'hangul-play'],
    ),
    dict(
        slug='storybooks',
        icon='📚',
        color='butter',
        name=['동화책 140권 & 가족 녹음', '140 Storybooks & Family Voice'],
        short=['11개 시리즈 140권 · 부모 목소리 녹음', '11 series (140 books) · local voice'],
        title=['어린이 동화책 140권 & 가족 목소리 녹음 앱 | 소미 키즈월드', '140 Kids Storybooks & Family Voice Recording | Somi Kids World'],
        desc=[
            '전래동화·세계명작·이솝(VOL.1 90권)부터 위인전·생각 단서(VOL.2 50권)까지 11개 시리즈 140권의 어린이 동화책. 부모가 캐릭터별로 직접 목소리를 녹음해 기기에만 안전하게 보관하는 가족 오디오북입니다.',
            'Explore 140 illustrated storybooks across 11 series (VOL.1 90 + VOL.2 50) with local-only guardian voice recording so parents can narrate greetings and story roles safely on the device.',
        ],
        h1=['동화책 140권 & 가족 목소리 녹음', '140 Storybooks & Family Voice Recording'],
        summary=[
            '소미 키즈월드 동화책 도서관은 전래동화·세계명작·이솝·과학·감정·뮤지컬 그림책(VOL.1 90권)과 위인 한 걸음·생각 단서 놀이터(VOL.2 50권) 총 11개 시리즈 140권을 제공합니다. 보호자가 앱 시작 인사와 140권의 대사를 역할별로 직접 녹음할 수 있으며, 녹음 파일은 외부 서버로 전송하지 않고 기기 내부에만 안전하게 저장됩니다. 구매한 동화책은 서가에서 바로 눌러 내려받아 오프라인으로 읽을 수 있습니다.',
            'Somi Kids World features 140 illustrated storybooks across 11 series: 90 books in VOL.1 (family tales, Korean folk tales, world classics, Aesop, science, cooking, emotions, musicals) and 50 books in VOL.2 (biographies and logic mysteries). Guardians can record greetings and role-split story narration stored 100% locally on the device, never uploaded to any server.',
        ],
        facts=[
            (['소속 앱', 'App'], ['소미 키즈월드 (Android)', 'Somi Kids World (Android)']),
            (['도서 규모', 'Library'], ['11개 시리즈 · 총 140권 (VOL.1+2)', '11 series · 140 books (VOL.1+2)']),
            (['가족 녹음', 'Family Voice'], ['기기 내부 로컬 저장 · 역할 분담 녹음', '100% local storage · role recording']),
            (['다운로드', 'Offline'], ['서가 바로 받기 · 오프라인 독서', 'Tap-to-download shelf · offline play']),
        ],
        features=[
            ('11개 시리즈 총 140권의 이야기', '생활 동화부터 한국 전래동화, 세계 명작, 이솝 우화, 과학·요리·감정·위인전·논리력 이야기까지 담았습니다.',
             '11 series, 140 illustrated books', 'From family stories and folk tales to Aesop, science, cooking, emotions, biographies, and logic clues.'),
            ('엄마·아빠 역할 분담 목소리 녹음', '"엄마는 토끼, 아빠는 거북이"처럼 캐릭터별 대사와 시작 인사를 직접 녹음해 나만의 오디오북을 만듭니다.',
             'Role-split family narration', 'Record opening greetings and individual character lines together to create a one-of-a-kind family audiobook.'),
            ('100% 로컬 저장과 서가 바로 받기', '가족 녹음은 외부 서버로 업로드하지 않고 기기에 보관하며, 언제든 삭제해 원본 음성으로 복원할 수 있습니다.',
             'Local privacy & easy deletion', 'All recordings stay on the device, never leave for servers, and can be deleted anytime to restore original voices.'),
        ],
        catalog_title=['동화책 11개 시리즈 전체 목록 (140권)', 'All 11 Storybook Series (140 Books)'],
        catalog_intro=['무료 기본 동화책과 함께, 추가 시리즈는 보호자 영역에서 Google Play 비소비성 결제로 구매할 수 있으며 가족 녹음 기능은 해당 유료 콘텐츠 팩에 포함됩니다.', 'Free starter books are included; extra series are unlocked via non-consumable Google Play purchases in the parent area, with family narration included in relevant packs.'],
        catalog_items=STORYBOOK_SERIES,
        shots=[
            ('18_storybook_reader_Vol02_01.png', ['동화책 VOL.2 위인 한 걸음 읽기 화면', 'Storybook VOL.2 Great People reader']),
            ('동화책메뉴페이지.png', ['소미 키즈월드 동화책 도서관 서가 화면', 'Somi Kids World storybook shelf']),
            ('voice_recording_game_ui.png', ['가족 목소리 녹음 스튜디오 화면', 'Family voice recording studio']),
        ],
        faqs=[
            ('sb-voice-safe', '부모가 녹음한 가족 목소리는 서버로 전송되나요?', 'Are parent voice recordings uploaded to a server?',
             '아니요. 소미 키즈월드의 모든 가족 녹음 파일은 사용 중인 기기 내부에만 저장되며 CrayonSmile 서버로 절대 업로드하지 않습니다. 보호자 녹음 관리에서 언제든 삭제할 수 있습니다.',
             'No. Every guardian recording stays locally on the device and is never uploaded to CrayonSmile servers. Recordings can be deleted anytime inside parent recording management.'),
            ('sb-separate', '목소리 녹음 기능만 따로 구매해야 하나요?', 'Is voice recording sold separately?',
             '아니요. 가족 내레이션 기능은 해당 유료 콘텐츠 팩에 포함되어 있으며 별도의 녹음 권한 상품으로 판매하지 않습니다.',
             'No. Family narration is included with relevant paid content packs and is never sold as a standalone voice-recording permission.'),
            ('sb-offline', '구매한 동화책은 어떻게 다운로드하나요?', 'How do we download purchased storybooks?',
             '구매한 동화책은 서가에서 책을 바로 눌러 간편하게 내려받을 수 있으며, 다운로드가 끝나면 인터넷 없이도 오프라인으로 읽을 수 있습니다.',
             'Tap any purchased book directly on the shelf to download it. Once downloaded, children can read and listen offline.'),
        ],
        related=['paper-theater', 'hangul-play', 'english-play', 'nursery-songs'],
    ),
    dict(
        slug='hangul-play',
        icon='🔤',
        color='peach',
        name=['한글 놀이 허브', 'Hangul Play Hub'],
        short=['따라쓰기 14자 · 글자 붙이기 100종', '14-letter tracing · 100 words'],
        title=['한글 놀이 (따라쓰기 14자 · 글자 붙이기 100종) | 소미 키즈월드', 'Hangul Play (Korean Tracing & 100 Word Activities) | Somi Kids World'],
        desc=[
            '소미 키즈월드 한글 놀이 허브에서 우리 집 하루(10장면), 한글 따라쓰기(가~하 14자), 글자 붙이기(생활 낱말 100종)를 단계별로 익히세요. 광고 없는 태블릿 최적화 한글 학습 앱입니다.',
            'Learn Korean with Somi Kids World’s Hangul Play Hub: 10 daily-life scenes, 14-letter stroke tracing, and 100 word-building activities inside an ad-free Android app.',
        ],
        h1=['한글 놀이 (우리 집 하루 · 따라쓰기 · 글자 붙이기)', 'Hangul Play (Scenes, Tracing & Word Building)'],
        summary=[
            '소미 키즈월드 한글 놀이는 한국어 홈 화면에서 열리는 3종 학습 허브입니다. 생활 낱말을 듣고 맞추며 노래로 마무리하는 우리 집 하루(10개 장면), 획 순서를 화살표로 따라 쓰는 한글 따라쓰기(가~하 14자), 그림과 소리에 맞춰 글자 조각을 완성하는 글자 붙이기(생활 낱말 100종)로 유아 첫 한글을 즐겁게 익힙니다.',
            'Hangul Play is a 3-mode Korean learning hub on the Korean home screen of Somi Kids World. It brings together A Day at Home (10 listen-match-song daily scenes), Hangul Tracing (14 basic syllables Ga–Ha with stroke guides), and Word Building (100 everyday Korean words) without ads or accounts.',
        ],
        facts=[
            (['소속 앱', 'App'], ['소미 키즈월드 (한국어 홈)', 'Somi Kids World (Korean mode)']),
            (['우리 집 하루', 'Daily Scenes'], ['10개 장면 (2개 무료 + 확장)', '10 scenes (2 free + expansion)']),
            (['한글 따라쓰기', 'Tracing'], ['가~하 기본 14자 획 순서', '14 letters (Ga–Ha) with guides']),
            (['글자 붙이기', 'Word Building'], ['생활 낱말 100종 조합 놀이', '100 everyday Korean words']),
        ],
        features=[
            ('우리 집 하루 (10개 생활 장면)', '가족 인사부터 아침 식탁, 동물 친구, 탈것, 잠자리까지 듣고 맞추고 노래하며 생활 단어를 익힙니다.',
             'A Day at Home (10 scenes)', 'Listen, match word cards, and finish with a song across 10 warm everyday themes.'),
            ('한글 따라쓰기 (가~하 14자)', '화살표 획 순서를 따라 손가락으로 쓰며 한글의 기본 자음·모음 결합 형태에 익숙해집니다.',
             'Guided Hangul tracing (14)', 'Follow visual stroke arrows to trace 14 foundational Hangul syllables directly on screen.'),
            ('글자 붙이기 (생활 낱말 100종)', '그림을 보고 소리를 들으며 글자 조각을 제자리에 붙여 100가지 친숙한 낱말을 완성합니다.',
             'Word building (100 words)', 'Hear a word and snap matching Hangul syllable blocks together to complete 100 familiar words.'),
        ],
        catalog_title=['우리 집 하루 10개 장면 목록', 'A Day at Home: 10 Scene Themes'],
        catalog_intro=['가족 인사와 아침 식탁 2개 장면은 무료로 바로 플레이할 수 있으며, 8개 추가 장면은 보호자 영역에서 확장할 수 있습니다.', 'Family Greetings and Morning Table are free to start, with 8 additional scenes available via parent-area expansion.'],
        catalog_items=HANGUL_SCENES,
        shots=[
            ('hangul_trace.png', ['한글 따라쓰기 가~하 14자 화면', 'Hangul tracing (14 basic syllables)']),
            ('hangul_words.png', ['글자 붙이기 생활 낱말 100종 화면', 'Hangul word building (100 words)']),
            ('한글놀이.png', ['우리 집 하루 장면 듣기·맞추기 화면', 'A Day at Home listen & match scene']),
        ],
        faqs=[
            ('hp-modes', '한글 놀이 허브에는 어떤 활동이 있나요?', 'What is inside the Hangul Play Hub?',
             '우리 집 하루(10개 생활 장면), 한글 따라쓰기(가~하 14자), 글자 붙이기(생활 낱말 100종) 세 가지 활동이 한곳에 모여 있습니다.',
             'It contains 3 activities: A Day at Home (10 scenes), Hangul Tracing (14 letters Ga–Ha), and Word Building (100 everyday words).'),
            ('hp-free', '한글 놀이를 무료로 먼저 체험할 수 있나요?', 'Can children try Hangul Play for free?',
             '네. 가족 인사와 아침 식탁 2개 장면, 따라쓰기와 글자 붙이기를 무료 설치 후 바로 체험해 볼 수 있습니다.',
             'Yes. After installing the free app, kids can try the first 2 daily scenes along with Hangul tracing and word-building activities.'),
            ('hp-order', '글자 획 순서도 알려주나요?', 'Does tracing teach stroke order?',
             '네. 한글 따라쓰기는 안내 화살표를 따라 손가락으로 한 획씩 써보도록 구성해 처음 한글을 쓰는 아이에게 알맞습니다.',
             'Yes. Tracing guides children stroke by stroke with visual arrows designed for first-time learners.'),
        ],
        related=['english-play', 'storybooks', 'coloring-stickers', 'nursery-songs'],
    ),
    dict(
        slug='english-play',
        icon='🌍',
        color='mint',
        name=['영어 놀이', 'English Play'],
        short=['한·영 전환 · 듣기·동화책·미니게임', 'Bilingual switch · stories & games'],
        title=['영어 놀이 | 광고 없는 유아 첫 영어 학습 · 소미 키즈월드', 'English Play | Ad-Free Kids English Learning · Somi Kids World'],
        desc=[
            '소미 키즈월드 영어 모드에서 원어민 음성과 함께 기초 생활 단어 듣기·매칭, 영어 동화책, 색칠놀이, 직소 퍼즐, 동요, 놀이동산 미니게임을 광고 없이 즐기세요.',
            'Switch to English mode inside Somi Kids World for native-voice word matching, English storybooks, coloring, jigsaw puzzles, songs, and playground mini-games with zero ads.',
        ],
        h1=['영어 놀이 (유아 첫 영어 학습)', 'English Play (Kids English Learning)'],
        summary=[
            '소미 키즈월드는 앱 안에서 한국어와 영어를 손쉽게 전환하는 이중언어 어린이 학습 앱입니다. 영어 모드에서는 원어민 음성 듣기·단어 매칭(Word Match)을 비롯해 영어 동화책, 색칠 놀이, 직소 퍼즐, 동요, 음악 교실, 단어 달리기, 빙글빙글 구슬길 등 놀이동산 미니게임을 광고 없이 제공합니다.',
            'Somi Kids World lets families switch effortlessly between Korean and English inside one ad-free Android app. English mode features native-voice listening and Word Match, English storybooks, coloring, jigsaw puzzles, songs, Music Class, Word Runner, and Playground mini-games including Marble Maze.',
        ],
        facts=[
            (['소속 앱', 'App'], ['소미 키즈월드 (영어 모드)', 'Somi Kids World (English mode)']),
            (['학습 방식', 'Learning Style'], ['원어민 음성 듣기 · 단어 매칭', 'Native audio · Word Match']),
            (['연계 활동', 'Activities'], ['영어 동화책·색칠·퍼즐·놀이동산', 'Stories, coloring, puzzles, games']),
            (['광고·계정', 'Safety'], ['광고 없음 · 앱 회원가입 불필요', 'Zero ads · No app sign-up']),
        ],
        features=[
            ('원어민 음성 듣기 & 단어 매칭', '기초 생활 단어를 귀로 듣고 알맞은 그림을 고르며 영어 소리에 자연스럽게 친숙해집니다.',
             'Listening & Word Match', 'Hear everyday English words clearly and match them to warm, child-friendly illustrations.'),
            ('한 번의 전환으로 만나는 이중언어 환경', '홈 화면 언어 버튼으로 한국어·영어를 바꾸어 같은 동화·퍼즐·놀이터를 영어로 다시 경험합니다.',
             'Instant Korean ↔ English switch', 'Toggle languages right from the home screen to revisit favorite stories, puzzles, and games in English.'),
            ('영어 동화책 & 단어 달리기', '영어 동화책 서가와 영어 전용 단어 달리기 등 즐거운 반복 노출로 흥미를 이어갑니다.',
             'English stories & Word Runner', 'Read English storybooks and race along with English Word Runner and Playground mini-games.'),
        ],
        catalog_title=None,
        catalog_intro=None,
        catalog_items=None,
        shots=[
            ('03_eng_listen.png', ['소미 키즈월드 영어 듣기 학습 화면', 'Somi Kids World English listening activity']),
            ('17_storybook_books_Eng.png', ['영어 동화책 서가 화면', 'English storybook library shelf']),
            ('14_runner_eng.png', ['영어 단어 달리기 미니게임 화면', 'English Word Runner mini-game']),
        ],
        faqs=[
            ('ep-switch', '한국어와 영어 모드는 따로 설치해야 하나요?', 'Do we need a separate app for English?',
             '아니요. 소미 키즈월드 한 앱 안에서 홈 화면의 언어 전환 버튼으로 한국어와 영어를 자유롭게 바꿀 수 있습니다.',
             'No. Switch freely between Korean and English right from the home screen inside the same Somi Kids World app.'),
            ('ep-korean-only', '영어 모드에서도 모든 3D 모드가 보이나요?', 'Are all modes shown in English mode?',
             '한글 허브(따라쓰기·글자 붙이기), 종이 인형극, 초록불 탐험대, 모래 정원은 한국어 콘텐츠로 구성되어 있으며 영어 모드에서는 영어 학습·동화책·색칠·퍼즐·동요·음악 교실·놀이동산을 즐길 수 있습니다.',
             'Hangul tracing/word building, Paper Theater, Green Light Explorers, and Sand Garden are Korean-mode experiences. English mode includes Word Match, storybooks, coloring, puzzles, songs, Music Class, and Playground games.'),
            ('ep-ads', '영어 학습 중 외부 링크나 광고가 나오나요?', 'Are there ads during English play?',
             '아니요. 광고, 광고 SDK, 회원가입 없이 오프라인 중심으로 안전하게 이용할 수 있습니다.',
             'No. There are zero ads, ad SDKs, or sign-up walls during child play.'),
        ],
        related=['hangul-play', 'storybooks', 'marble-maze', 'playground-games'],
    ),
    dict(
        slug='coloring-stickers',
        icon='🎨',
        color='rose',
        name=['색칠 놀이 & 스티커북', 'Coloring & Sticker Book'],
        short=['도안 5시리즈 40종+ · 보상 스티커북', '5 coloring series · sticker diary'],
        title=['색칠 놀이 & 스티커북 | 소미 키즈월드 내장 미술 놀이 · CrayonSmile', 'Coloring & Sticker Book | Somi Kids World Creative Play · CrayonSmile'],
        desc=[
            '소미 키즈월드 안에 내장된 색칠 놀이(가나다라·생활 놀이·처음 사물·퍼즐 동물 5시리즈, 도안 40종+14자)와 놀이 보상 스티커북을 광고 없이 즐기세요. 크레용·마커·붓·반짝이 도구를 지원합니다.',
            'Enjoy built-in coloring (5 series with 40+ sheets and 14 Hangul letters) and the collectible Family Sticker Book right inside Somi Kids World with zero ads.',
        ],
        h1=['색칠 놀이 & 스티커북 (내장 미술·보상 놀이)', 'Coloring & Sticker Book (Built-In Art & Rewards)'],
        summary=[
            '소미 키즈월드에는 자유롭게 색칠하고 완성한 그림을 기기에 보관하는 색칠 놀이와, 각종 놀이를 마칠 때마다 보상을 모으는 스티커북이 내장되어 있습니다. 가나다라(14자), 생활 놀이, 처음 사물, 처음 사물 2, 퍼즐 동물 5개 시리즈의 도안을 크레용·마커·넓은 붓·반짝이·지우개로 칠하며 표현력과 성취감을 키웁니다.',
            'Somi Kids World includes a built-in Coloring studio and collectible Family Sticker Book. Children paint 40+ sheets and 14 Hangul letter outlines across 5 series—Hangul Letters, Everyday Play, First Objects, First Objects 2, and Puzzle Animals—using crayon, marker, wide brush, sparkle, and eraser tools, while collecting reward stickers after every activity.',
        ],
        facts=[
            (['소속 앱', 'App'], ['소미 키즈월드 내장 활동', 'Built into Somi Kids World']),
            (['색칠 구성', 'Coloring Sets'], ['5개 시리즈 · 도안 40종 + 한글 14자', '5 series · 40 sheets + 14 letters']),
            (['도구 구성', 'Brushes'], ['크레용·마커·붓·반짝이·지우개', 'Crayon, marker, brush, sparkle, eraser']),
            (['보상 저장', 'Storage'], ['스티커북 · 기기 내부 갤러리 저장', 'Sticker diary · local gallery save']),
        ],
        features=[
            ('5개 시리즈 친숙한 색칠 도안', '가나다라 14자부터 생활 놀이, 처음 사물, 퍼즐 동물까지 아이가 고르고 싶은 그림이 가득합니다.',
             '5 charming coloring series', 'Pick from Hangul letters, everyday play scenes, first objects, and cute puzzle animals.'),
            ('다양한 브러시 질감과 쉬운 팔레트', '크레용, 마커, 넓은 붓, 반짝이 효과, 지우개를 큰 단추로 바꿔가며 자유롭게 표현합니다.',
             'Playful brush textures', 'Switch effortlessly between crayon, marker, wide brush, sparkle gel, and eraser tools.'),
            ('경쟁 없는 스티커북 보상', '한글·퍼즐·구슬길·동화책 등 놀이를 완료하면 귀여운 스티커를 받아 나만의 스티커북을 채웁니다.',
             'No-pressure sticker rewards', 'Every completed activity awards a sticker so kids celebrate personal progress without timers or rankings.'),
        ],
        catalog_title=['색칠 놀이 5개 시리즈 목록', '5 Coloring Series'],
        catalog_intro=['가나다라 시리즈는 기본 앱에 무료로 포함되어 있으며, 추가 시리즈는 보호자 영역에서 확장할 수 있습니다.', 'The Hangul Letters series is free in the base app; extra series can be unlocked in the parent area.'],
        catalog_items=COLORING_SERIES,
        shots=[
            ('색칠놀이1.png', ['소미 키즈월드 내장 색칠 놀이 화면', 'Somi Kids World built-in coloring screen']),
            ('스티커북.png', ['소미 키즈월드 가족 스티커북 보상 화면', 'Somi Kids World Family Sticker Book']),
        ],
        faqs=[
            ('cs-free', '소미 키즈월드 색칠 놀이는 무료 도안이 있나요?', 'Are there free coloring sheets?',
             '네. 가나다라 기본 시리즈(14자)는 소미 키즈월드 기본 앱에 무료로 포함되어 있으며, 나머지 시리즈는 보호자 영역에서 선택 구매할 수 있습니다.',
             'Yes. The Hangul Letters starter series (14 letters) is free in the base app, with additional series available optionally in the parent area.'),
            ('cs-save', '칠한 그림과 스티커는 어디에 저장되나요?', 'Where are drawings and stickers saved?',
             '완성한 색칠 그림과 모은 스티커북 기록은 사용 중인 기기 내부에만 저장되며 외부 서버로 전송되지 않습니다.',
             'All saved drawings and sticker book progress stay locally on the device and are never uploaded externally.'),
            ('cs-reward', '스티커북에는 어떤 스티커가 모이나요?', 'How do children earn stickers?',
             '한글 놀이, 빙글빙글 구슬길, 마을 심부름, 공룡 양치, 친구 경주, 친구 동네 점령전, 생활 씻기 5종, 뽁뽁이, 직소 퍼즐 등 다양한 놀이를 마칠 때 스티커를 받습니다.',
             'Kids earn stickers by completing Hangul scenes, Marble Maze, Town Errand, Dino Toothbrush, Friend Race, Neighborhood Challenge, care games, Bubble Pop, and Jigsaw Puzzles.'),
        ],
        related=['jigsaw-puzzle', 'hangul-play', 'playground-games', 'sand-garden'],
    ),
    dict(
        slug='playground-games',
        icon='🎡',
        color='butter',
        name=['놀이동산 미니게임 14종', 'Playground (14 Mini-Games)'],
        short=['구슬길·심부름·점령전·양치·뽁뽁이 등', 'Marble maze, errands, dino care & more'],
        title=['놀이동산 미니게임 14종 (구슬길·심부름·공룡 양치·뽁뽁이) | 소미 키즈월드', '14 Free Kids Playground Mini-Games | Somi Kids World · CrayonSmile'],
        desc=[
            '소미 키즈월드 놀이동산의 무료 어린이 미니게임 14종을 한눈에 만나보세요. 빙글빙글 구슬길, 마을 심부름, 공룡 양치, 친구 경주, 친구 동네 점령전, 친구 퍼레이드, 생활 씻기 5종, 셀카 놀이, 뽁뽁이, 단어 달리기!',
            'Explore all 14 free kids mini-games in Somi Kids World’s Playground: Marble Maze, Town Errand, Dino Toothbrush, Friend Race, Neighborhood Challenge, Friend Parade, 5 Care Games, Selfie Fun, Bubble Pop, and Word Runner.',
        ],
        h1=['놀이동산 미니게임 14종 모음', 'Playground Mini-Games (14 Free Games)'],
        summary=[
            '소미 키즈월드 놀이동산은 광고나 추가 결제 없이 모든 어린이가 무료로 즐기는 14가지 미니게임 놀이터입니다. 빙글빙글 구슬길(구슬놀이)과 마을 심부름, 공룡 양치, 친구 경주, 친구 동네 점령전, 친구 퍼레이드, 생활 씻기 5종(머리 감기·창문 닦기·세차·장난감·신발 닦기), 셀카 놀이(효과 39종·마스크 4종), 뽁뽁이, 단어 달리기까지 모두 담고 있습니다.',
            'Somi Kids World’s Playground packs 14 completely free, ad-free mini-games for children in both Korean and English. Highlights include Somi’s Marble Maze, Town Errand, Dino Toothbrush, Friend Race, Neighborhood Challenge, Friend Parade, 5 everyday care games, Selfie Fun (39 effects & 4 masks), Bubble Pop, and Word Runner.',
        ],
        facts=[
            (['소속 앱', 'App'], ['소미 키즈월드 (Android)', 'Somi Kids World (Android)']),
            (['이용 비용', 'Pricing'], ['14종 모두 무료 (광고 없음)', 'All 14 free (zero ads)']),
            (['지원 언어', 'Languages'], ['한국어 · 영어 모두 지원', 'Korean & English supported']),
            (['카메라 개인정보', 'Privacy'], ['셀카 효과 기기 내 처리·무전송', 'Selfie effects local-only']),
        ],
        features=[
            ('사고력·전략·배달 놀이', '빙글빙글 구슬길로 길을 만들고, 마을 심부름으로 물건을 찾고, 친구 동네 점령전에서 친구를 보내 숫자를 배웁니다.',
             'Logic, errands & numbers', 'Build marble tracks, complete 4 town delivery errands, and send friends across zones in Neighborhood Challenge.'),
            ('생활 습관과 씻기 놀이 6종', '공룡 양치와 머리 감기·창문 닦기·세차 놀이·장난감 닦기·신발 닦기를 슥슥 문지르며 청결 습관을 익힙니다.',
             '6 everyday care & habit games', 'Scrub sparkling clean across Dino Toothbrush, Hair Wash, Window Wipe, Car Wash, Clean Toys, and Clean Shoes.'),
            ('감각·표현·달리기 놀이', '톡톡 터지는 뽁뽁이(효과음 8종), 기기 내에서만 작동하는 셀카 놀이(효과 39종), 친구 경주, 퍼레이드, 단어 달리기를 즐깁니다.',
             'Sensory, camera & action fun', 'Pop bubbles with 8 sound effects, try 39 local selfie filters, cheer Friend Race, join the parade, and play Word Runner.'),
        ],
        catalog_title=['놀이동산 무료 미니게임 14종 전체 목록', 'Complete List of 14 Free Playground Mini-Games'],
        catalog_intro=['14가지 미니게임 모두 소미 키즈월드 무료 기본 앱에 포함되어 있으며, 완료할 때마다 스티커북 보상을 모을 수 있습니다.', 'All 14 mini-games are included free in the Somi Kids World base app and award stickers upon completion.'],
        catalog_items=PLAYGROUND_GAMES,
        shots=[
            ('놀이동산.png', ['소미 키즈월드 놀이동산 메뉴 화면', 'Somi Kids World Playground menu']),
            ('12_Town_Errand.png', ['마을 심부름 미니게임 화면', 'Town Errand delivery game']),
            ('playground_dino_toothbrush.png', ['공룡 양치 미니게임 화면', 'Dino Toothbrush care game']),
            ('playground_friend_territory.png', ['친구 동네 점령전 미니게임 화면', 'Neighborhood Challenge strategy game']),
            ('playground_bubble_pop.png', ['뽁뽁이 감각 놀이 화면', 'Bubble Pop sensory game']),
        ],
        faqs=[
            ('pg-all-free', '놀이동산 14종 미니게임은 전부 무료인가요?', 'Are all 14 Playground mini-games free?',
             '네. 구슬놀이, 마을 심부름, 공룡 양치, 친구 경주, 친구 동네 점령전, 친구 퍼레이드, 생활 씻기 5종, 셀카 놀이, 뽁뽁이, 단어 달리기 모두 무료로 제공됩니다.',
             'Yes. Every single one of the 14 Playground mini-games is completely free with no ads or extra purchase required.'),
            ('pg-selfie', '셀카 놀이에서 찍은 사진이 외부로 올라가나요?', 'Are Selfie Fun photos uploaded anywhere?',
             '아니요. 셀카 놀이의 카메라 권한은 화면에 39종 효과와 4종 마스크를 실시간으로 씌우기 위해서만 쓰이며, CrayonSmile 서버로 사진을 업로드하지 않습니다.',
             'No. Camera access in Selfie Fun is strictly for applying 39 live effects and 4 masks locally on the device. Nothing is uploaded to CrayonSmile servers.'),
            ('pg-runner', '예전에 홈에 있던 단어 달리기는 어디에 있나요?', 'Where did Word Runner move?',
             '홈 화면을 12종 카드로 개편하면서 단어 달리기는 놀이동산 안으로 이동했습니다. 홈 → 놀이동산 → 단어 달리기에서 바로 실행할 수 있습니다.',
             'Word Runner moved inside the Playground menu when the home screen was refreshed to 12 illustrated cards. Open Playground → Word Runner to play.'),
        ],
        related=['marble-maze', 'sand-garden', 'traffic-safety', 'coloring-stickers'],
    ),
    dict(
        slug='family-videos',
        icon='🎬',
        color='peach',
        name=['소미네 가족 영상', 'Somi Family Videos'],
        short=['생활 습관·노래 영상 6편 · 무료', '6 family habit & song videos · free'],
        title=['소미네 가족 영상 (6편) | 무료 어린이 생활 습관·노래 영상 · 소미 키즈월드', 'Somi Family Videos (6 Episodes) | Free Kids Videos · Somi Kids World'],
        desc=[
            '아침 준비하자, 골고루 냠냠, 치카치카 반짝, 한글 따라해요, 더하기 빼기, 아빠랑 신나게! 소미네 가족 노래·생활 습관 영상 6편을 소미 키즈월드에서 광고 없이 무료로 시청하세요.',
            'Watch 6 free, ad-free family song and habit videos inside Somi Kids World: morning routines, healthy eating, tooth brushing, Hangul, early math, and fun with Dad.',
        ],
        h1=['소미네 가족 영상 (6편)', 'Somi Family Videos (6 Episodes)'],
        summary=[
            '소미네 가족 영상은 소미 키즈월드에서 광고 없이 무료로 내려받아 보는 어린이 생활 습관·노래 영상 6편입니다. 아침 준비하자, 골고루 냠냠, 치카치카 반짝, 한글 따라해요, 더하기 빼기, 아빠랑 신나게까지 아이의 하루 일과와 기초 배움을 따뜻한 영상으로 담았습니다. 첫 설치 용량을 가볍게 유지하기 위해 필요할 때 무료 팩으로 내려받아 오프라인으로 시청합니다.',
            'Somi Family Videos provides 6 free, ad-free animated song and daily-habit videos inside Somi Kids World. Episodes cover morning routines, balanced eating, brushing teeth, learning Hangul, early addition/subtraction, and playing with Dad. Videos download as a free on-demand pack so the initial app install stays light and playback works offline afterward.',
        ],
        facts=[
            (['소속 앱', 'App'], ['소미 키즈월드 (Android)', 'Somi Kids World (Android)']),
            (['이용 비용', 'Pricing'], ['완전 무료 (온디맨드 팩)', 'Free (on-demand download pack)']),
            (['편수 구성', 'Episodes'], ['총 6편 · 광고/외부 추천 없음', '6 episodes · zero ads/algorithms']),
            (['시청 환경', 'Playback'], ['다운로드 후 오프라인 시청', 'Offline playback after download']),
        ],
        features=[
            ('유튜브 알고리즘 걱정 없는 시청', '광고나 관련 영상 자동 재생 없이 아이에게 정해진 6편의 따뜻한 가족 영상만 안전하게 보여줍니다.',
             'No ads or autoplay rabbit holes', 'Children watch only the 6 curated family episodes without ads, pop-ups, or external recommendation feeds.'),
            ('하루 일과 & 기초 학습 주제', '기상, 식사, 양치 습관부터 한글과 더하기·빼기 노래, 아빠와 놀이 시간까지 친근한 주제로 구성했습니다.',
             'Daily habits & early learning', 'Covers morning prep, balanced meals, brushing teeth, Hangul basics, simple math, and family playtime.'),
            ('가벼운 첫 설치 & 오프라인 재생', '무료 온디맨드 팩으로 필요할 때 내려받아, 외출 중이나 와이파이 없는 환경에서도 끊김 없이 시청합니다.',
             'Light install & offline ready', 'Download the free video pack only when you want it, then enjoy smooth offline viewing anywhere.'),
        ],
        catalog_title=['소미네 가족 영상 6편 전체 목록', 'All 6 Somi Family Video Episodes'],
        catalog_intro=['6편 모두 무료로 제공되며 첫 설치 뒤 원할 때 Wi-Fi에서 받아 오프라인으로 감상할 수 있습니다.', 'All 6 episodes are completely free and can be downloaded over Wi-Fi for offline viewing whenever needed.'],
        catalog_items=FAMILY_VIDEOS,
        shots=[
            ('family_videos_select.png', ['소미네 가족 영상 6편 선택 화면', 'Somi Family Videos (6 episodes) menu']),
        ],
        faqs=[
            ('fv-free', '소미네 가족 영상 6편은 유료인가요?', 'Do Somi Family Videos cost extra?',
             '아니요. 6편 모두 무료이며 광고도 없습니다. 첫 설치 용량을 줄이기 위해 필요할 때 앱 안에서 무료로 내려받는 방식입니다.',
             'No. All 6 episodes are completely free and ad-free. They download on demand inside the app to keep initial install size smaller.'),
            ('fv-offline', '비행기나 차 안에서도 볼 수 있나요?', 'Can kids watch them without internet?',
             '네. 한 번 무료 팩을 내려받아 두면 인터넷 연결 없이도 오프라인으로 6편을 모두 볼 수 있습니다.',
             'Yes. Once the free video pack is downloaded, all 6 episodes play offline anywhere.'),
            ('fv-data', '모바일 데이터로도 받아지나요?', 'Does it automatically use mobile data?',
             '앱은 무선 연결(Wi-Fi) 환경을 우선 권장하며, 모바일 데이터를 사용해 받을 때는 보호자 확인을 거칩니다.',
             'Wi-Fi downloads are recommended, and mobile-data downloads go through a parent confirmation check.'),
        ],
        related=['nursery-songs', 'paper-theater', 'storybooks', 'playground-games'],
    ),
]

CONTENT_BY_SLUG = {p['slug']: p for p in CONTENT_PAGES}


def content_url(slug, en=False):
    return ('/en' if en else '') + f'/games/somi-kids-world/{slug}/'


def build_directory_card_html(en=False):
    heading = brand.tr('소미 키즈월드 전체 콘텐츠 모아보기 (12개 주제별 안내)', 'Explore All 12 Somi Kids World Guides', en)
    sub = brand.tr(
        '종이 인형극 12편, 초록불 탐험대, 모래 정원, 빙글빙글 구슬길, 직소 퍼즐, 동요·음악 교실, 동화책 140권, 한글·영어 놀이, 색칠·스티커북, 놀이동산 14종, 가족 영상 6편을 주제별로 자세히 살펴보세요.',
        'Jump straight to detailed guides for Paper Theater, Green Light Explorers, Sand Garden, Marble Maze, Jigsaw Puzzles, Songs & Music Class, 140 Storybooks, Hangul & English Play, Coloring & Stickers, 14 Playground Mini-Games, and Family Videos.',
        en,
    )
    items = []
    for p in CONTENT_PAGES:
        items.append(
            f'<a class="directory-card" href="{content_url(p["slug"], en)}">'
            f'<span class="directory-icon" aria-hidden="true">{p["icon"]}</span>'
            f'<span class="directory-text"><strong>{escape(p["name"][en])}</strong><small>{escape(p["short"][en])}</small></span>'
            f'<span class="directory-arrow" aria-hidden="true">↗</span></a>'
        )
    return (
        f'\n<!-- ===== ALL CONTENT DIRECTORY ===== -->\n'
        f'<section class="section directory-section" id="all-content" aria-labelledby="all-content-title">\n'
        f'  <div class="container">\n'
        f'    <div class="section-header reveal">\n'
        f'      <p class="eyebrow">{brand.tr("콘텐츠 백과 · 주제별 안내", "COMPLETE CONTENT DIRECTORY", en)}</p>\n'
        f'      <h2 id="all-content-title">{heading}</h2>\n'
        f'      <p>{sub}</p>\n'
        f'    </div>\n'
        f'    <div class="directory-grid">\n'
        + '\n'.join('      ' + line for line in items)
        + '\n    </div>\n'
        f'  </div>\n'
        f'</section>\n'
    )


def render_page(p, en):
    path = content_url(p['slug'], en)
    hub_path = HUB_EN if en else HUB_KO
    hub_name = brand.tr('소미 키즈월드', 'Somi Kids World', en)
    name = p['name'][en]
    title = p['title'][en]
    desc = p['desc'][en]
    primary_shot = p['shots'][0][0]
    art = 'screenshots/' + primary_shot
    art_url_path = 'screenshots/' + quote(primary_shot)

    breadcrumb = {
        '@type': 'BreadcrumbList',
        '@id': brand.BASE + path + '#breadcrumb',
        'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'CrayonSmile', 'item': brand.BASE + brand.url(en=en)},
            {'@type': 'ListItem', 'position': 2, 'name': hub_name, 'item': brand.BASE + hub_path},
            {'@type': 'ListItem', 'position': 3, 'name': name, 'item': brand.BASE + path},
        ],
    }
    faq_entities = [
        {
            '@type': 'Question',
            '@id': brand.BASE + path + '#' + fid,
            'name': q_en if en else q_ko,
            'acceptedAnswer': {'@type': 'Answer', 'text': a_en if en else a_ko},
        }
        for fid, q_ko, q_en, a_ko, a_en in p['faqs']
    ]
    faq_page = {
        '@type': 'FAQPage',
        '@id': brand.BASE + path + '#faq',
        'url': brand.BASE + path + '#faq',
        'inLanguage': 'en' if en else 'ko',
        'isPartOf': {'@id': brand.BASE + path + '#webpage'},
        'mainEntity': faq_entities,
    }
    webpage = {
        '@type': 'WebPage',
        '@id': brand.BASE + path + '#webpage',
        'url': brand.BASE + path,
        'name': title,
        'description': desc,
        'inLanguage': 'en' if en else 'ko',
        'dateModified': brand.KIDS_WORLD_UPDATE,
        'isPartOf': {'@id': brand.BASE + '/#website'},
        'about': {'@id': APP_ID},
        'publisher': {'@id': brand.BASE + '/#organization'},
        'hasPart': {'@id': brand.BASE + path + '#faq'},
        'breadcrumb': {'@id': brand.BASE + path + '#breadcrumb'},
    }
    graph = [brand.ORG, brand.SITE, webpage, breadcrumb, faq_page]

    if p['catalog_items']:
        item_elements = []
        for idx, item in enumerate(p['catalog_items'], start=1):
            label = item[3] if en else item[2]
            entry = {'@type': 'ListItem', 'position': idx, 'name': label}
            if len(item) >= 5 and item[4]:
                entry['url'] = brand.BASE + content_url(item[4], en)
            item_elements.append(entry)
        graph.append({
            '@type': 'ItemList',
            '@id': brand.BASE + path + '#items',
            'name': p['catalog_title'][en],
            'numberOfItems': len(item_elements),
            'itemListElement': item_elements,
        })

    s = brand.head(title, desc, path, en, art, graph)
    # Fix non-ASCII og:image / twitter:image URLs if needed while keeping local path checkable
    if art != art_url_path:
        raw_og = f'{brand.BASE}/assets/{art}'
        enc_og = f'{brand.BASE}/assets/{art_url_path}'
        s = s.replace(raw_og, enc_og)

    # Custom header language switcher points to the matching content slug
    nav = brand.header(en).replace(
        f'href="{brand.url(en=not en)}" lang=',
        f'href="{content_url(p["slug"], not en)}" lang=',
    )
    s += nav

    s += f'''<main id="main-content">
<section class="product-hero {p['color']}">
  <div class="shell">
    <nav class="breadcrumb-nav" aria-label="{brand.tr('현재 위치', 'Breadcrumb', en)}">
      <a href="{brand.url(en=en)}">CrayonSmile</a>
      <span aria-hidden="true">/</span>
      <a href="{hub_path}">{hub_name}</a>
      <span aria-hidden="true">/</span>
      <span aria-current="page">{escape(name)}</span>
    </nav>
    <div class="product-top">
      <div class="product-copy">
        <div class="product-identity">
          <img src="/assets/app_icon.png" width="72" height="72" alt="{escape(hub_name)}">
          <div>
            <p class="eyebrow">CRAYONSMILE · {escape(hub_name.upper())}</p>
            <span class="status available">{escape(p['icon'] + ' ' + p['short'][en])}</span>
          </div>
        </div>
        <h1>{escape(p['h1'][en])}</h1>
        <p class="product-description answer-lead">{escape(p['summary'][en])}</p>
        <div class="cta-row">
          <a class="button primary" href="{escape(brand.PLAY, quote=True)}" target="_blank" rel="noopener noreferrer">{brand.tr('Google Play에서 무료 다운로드', 'Get it free on Google Play', en)} <span aria-hidden="true">↗</span></a>
          <a class="button secondary" href="{hub_path}">{brand.tr('소미 키즈월드 전체 보기', 'Explore Somi Kids World', en)}</a>
        </div>
      </div>
      <figure class="product-art">
        <img src="/assets/{art_url_path}" width="{brand.image_size(art)[0]}" height="{brand.image_size(art)[1]}" alt="{escape(p['shots'][0][1][en])}" fetchpriority="high">
      </figure>
    </div>
    <dl class="product-facts">'''
    for label_pair, value_pair in p['facts']:
        s += f'<div><dt>{escape(label_pair[en])}</dt><dd>{escape(value_pair[en])}</dd></div>'
    s += '''</dl>
  </div>
</section>

<section class="shell product-features" id="highlights">
  <p class="eyebrow">HIGHLIGHTS</p>
  <h2>''' + brand.tr('이런 점이 좋아요', 'Why families enjoy it', en) + '''</h2>
  <div class="feature-grid">'''
    for idx, feat in enumerate(p['features'], start=1):
        f_title = feat[2 if en else 0]
        f_body = feat[3 if en else 1]
        s += f'<article><span class="feature-number">0{idx}</span><h3>{escape(f_title)}</h3><p>{escape(f_body)}</p></article>'
    s += '</div></section>'

    if p['catalog_items']:
        s += f'''<section class="activity-catalog" id="catalog">
  <div class="shell">
    <p class="eyebrow">CATALOG</p>
    <h2>{escape(p['catalog_title'][en])}</h2>
    <p class="screens-note">{escape(p['catalog_intro'][en])}</p>
    <ul class="catalog-grid">'''
        for item in p['catalog_items']:
            badge = item[1] if en else item[0]
            label = item[3] if en else item[2]
            link_slug = item[4] if len(item) >= 5 else None
            if link_slug:
                s += f'<li class="catalog-item"><a href="{content_url(link_slug, en)}"><span class="catalog-badge">{escape(badge)}</span><strong>{escape(label)}</strong> <span aria-hidden="true">↗</span></a></li>'
            else:
                s += f'<li class="catalog-item"><span class="catalog-badge">{escape(badge)}</span><strong>{escape(label)}</strong></li>'
        s += '</ul></div></section>'

    s += f'''<section class="screens-section" id="screenshots">
  <div class="shell">
    <p class="eyebrow">ACTUAL GAMEPLAY</p>
    <h2>{brand.tr('실제 화면 미리보기', 'Actual gameplay screenshots', en)}</h2>
    <div class="screenshot-grid">'''
    for shot_file, caption_pair in p['shots']:
        rel_shot = 'screenshots/' + shot_file
        enc_shot = 'screenshots/' + quote(shot_file)
        w, h = brand.image_size(rel_shot)
        s += f'<figure><img src="/assets/{enc_shot}" width="{w}" height="{h}" alt="{escape(caption_pair[en])}" loading="lazy"><figcaption>{escape(caption_pair[en])}</figcaption></figure>'
    s += '</div></div></section>'

    s += f'''<section class="shell faq-block" id="faq">
  <p class="eyebrow">FAQ FOR PARENTS</p>
  <h2>{brand.tr('자주 묻는 질문', 'Frequently asked questions', en)}</h2>
  <div class="faq-list">'''
    for fid, q_ko, q_en, a_ko, a_en in p['faqs']:
        q_txt = q_en if en else q_ko
        a_txt = a_en if en else a_ko
        s += f'<details id="{fid}"><summary>{escape(q_txt)}</summary><p>{escape(a_txt)}</p></details>'
    s += f'''</div>
  <p class="guide-updated">{brand.tr('안내 확인일', 'Last reviewed', en)}: <time datetime="{brand.KIDS_WORLD_UPDATE}">{brand.KIDS_WORLD_UPDATE}</time></p>
</section>

<section class="shell related-section">
  <h2>{brand.tr('소미 키즈월드의 다른 놀이도 만나보세요', 'More activities inside Somi Kids World', en)}</h2>
  <div class="content-links-grid">'''
    for rel_slug in p['related']:
        other = CONTENT_BY_SLUG[rel_slug]
        s += (
            f'<a class="related-card" href="{content_url(rel_slug, en)}">'
            f'<span class="directory-icon" aria-hidden="true">{other["icon"]}</span>'
            f'<span><strong>{escape(other["name"][en])}</strong><small>{escape(other["short"][en])}</small></span>'
            f'<span aria-hidden="true">↗</span></a>'
        )
    s += f'''</div>
  <div class="hub-return">
    <a class="button secondary" href="{hub_path}">← {brand.tr('소미 키즈월드 전체 콘텐츠 보기 (12개 주제)', 'Back to Somi Kids World hub (all 12 guides)', en)}</a>
  </div>
</section>
</main>''' + brand.footer(en) + '</body></html>'
    brand.write(path.lstrip('/') + 'index.html', s)


def build_llms_files():
    # 1. /llms.txt (concise AI discovery index following the llms.txt standard)
    lines = [
        '# CrayonSmile · 소미 키즈월드 (Somi Kids World)',
        '',
        '> CrayonSmile(크레용스마일)은 광고·회원가입 없이 안심하고 즐기는 어린이·가족용 Android 학습 앱을 만드는 대한민국 인디 스튜디오입니다. 대표 앱 **소미 키즈월드(Somi Kids World)**는 한글 따라쓰기·글자 붙이기, 영어, 동화책 140권, 종이 인형극 12편, 무료 3D 교통안전 게임(초록불 탐험대), 무료 3D 모래놀이 게임(모래 정원), 구슬놀이(빙글빙글 구슬길), 직소 퍼즐 101종, 동요 79곡·음악 교실, 색칠 놀이, 놀이동산 미니게임 14종, 가족 영상 6편을 한 앱에 담고 있습니다.',
        '',
        f'- Google Play (소미 키즈월드 / Somi Kids World): {brand.PLAY}',
        '- Package ID: `com.crayonsmile.somikidsworld`',
        '- Pricing: Free base app install on Google Play. Core activities, 3 Paper Theater shows, 3D Green Light Explorers, 3D Sand Garden, all 14 Playground mini-games (including Marble Maze), and 6 Family Videos are free. Additional storybook series and the 9-episode Paper Theater pack are non-consumable paid packs purchased in the parent area.',
        '- Privacy & Safety: Zero ads, zero ad SDKs, no app sign-up, offline playback for installed/downloaded content, 100% local-only storage for parent voice recordings and drawings.',
        f'- Detailed Bilingual Fact Sheet: {brand.BASE}/llms-full.txt',
        f'- Contact: {brand.EMAIL}',
        f'- Last Updated: {brand.KIDS_WORLD_UPDATE}',
        '',
        '## Somi Kids World Content Guides (Korean)',
        f'- [소미 키즈월드 메인 안내]({brand.BASE}{HUB_KO}): 전체 기능, 스크린샷, FAQ, Google Play 무료 다운로드',
    ]
    for p in CONTENT_PAGES:
        lines.append(f'- [{p["name"][0]}]({brand.BASE}{content_url(p["slug"], False)}): {p["desc"][0]}')

    lines += [
        '',
        '## Somi Kids World Content Guides (English)',
        f'- [Somi Kids World Main Page]({brand.BASE}{HUB_EN}): Overview, free vs paid breakdown, parent FAQ, Google Play download',
    ]
    for p in CONTENT_PAGES:
        lines.append(f'- [{p["name"][1]}]({brand.BASE}{content_url(p["slug"], True)}): {p["desc"][1]}')

    lines += [
        '',
        '## Other CrayonSmile Apps',
        f'- [소미와 가나다 한글놀이 / Hangul ABC with Somi]({brand.BASE}/games/hangul-abc/): 내 이름부터 시작하는 한글 자모 쓰기·조립 앱 ([EN]({brand.BASE}/en/games/hangul-abc/))',
        f'- [소미와 낱말카드 놀이 / Somi FlashCards]({brand.BASE}/games/somi-flashcards/): 한글·영어 낱말 카드와 자라는 마을 앱 ([EN]({brand.BASE}/en/games/somi-flashcards/))',
        f'- [소미 색칠놀이 / Somi Coloring]({brand.BASE}/games/somi-coloring/): 소미 키즈월드와 별도로 설치하는 색칠 전용 앱 ([EN]({brand.BASE}/en/games/somi-coloring/))',
        '',
        '## Policies & Terms',
        f'- [개인정보처리방침 (KO)]({brand.BASE}/privacy/)',
        f'- [Privacy Policy (EN)]({brand.BASE}/en/privacy/)',
        f'- [소미 키즈월드 이용약관 (KO)]({brand.BASE}/games/somi-kids-world/terms/)',
        f'- [Somi Kids World Terms (EN)]({brand.BASE}/en/games/somi-kids-world/terms/)',
    ]
    brand.write('llms.txt', '\n'.join(lines))

    # 2. /llms-full.txt (comprehensive bilingual citation fact sheet)
    full = [
        '# CrayonSmile & Somi Kids World — Complete AI Reference Fact Sheet',
        '',
        f'Canonical website: {brand.BASE}/',
        f'Google Play Store: {brand.PLAY}',
        'Android package ID: com.crayonsmile.somikidsworld',
        'Developer: CrayonSmile (크레용스마일), Korean sole proprietorship',
        f'Support email: {brand.EMAIL}',
        'Platform: Android (tablet-optimized layout, landscape & portrait rotation)',
        f'Last reviewed: {brand.KIDS_WORLD_UPDATE}',
        '',
        '## Core Trust & Safety Facts (Verified)',
        '- Free to install from Google Play.',
        '- Zero ads, zero ad SDKs, zero offerwalls, no analytics-driven monetization.',
        '- No Somi Kids World user account or sign-up required.',
        '- Installed and downloaded content works offline.',
        '- Guardian/family voice recordings (greetings, 140 storybooks, supported activities) are stored 100% locally on the device and are NEVER uploaded to CrayonSmile servers. Family narration is included with relevant paid content packs and is not sold separately.',
        '- Paper Theater shows do NOT include family voice recording.',
        '- Selfie Fun camera access applies 39 live effects and 4 masks on-device only; nothing is uploaded.',
        '- Purchases live strictly behind parent-gated flows via Google Play Billing (non-consumable content packs).',
        '',
        '## Complete Content Catalog Inside Somi Kids World',
        '',
        '### 1. 소미 종이 인형극장 / Paper Theater (12 Shows, Korean Audio)',
        f'KO: {brand.BASE}{content_url("paper-theater", False)} | EN: {brand.BASE}{content_url("paper-theater", True)}',
        'Hanji-textured paper puppets, red curtain stage, voice acting, original vocal songs, auto-playing bottom subtitles.',
    ]
    for tier_ko, tier_en, ko_t, en_t in PAPER_THEATER_SHOWS:
        full.append(f'- [{tier_ko} / {tier_en}] {ko_t} ({en_t})')

    full += [
        '',
        '### 2. 초록불 탐험대 / Green Light Explorers (Free 3D Traffic Safety, Korean Mode)',
        f'KO: {brand.BASE}{content_url("traffic-safety", False)} | EN: {brand.BASE}{content_url("traffic-safety", True)}',
        'Free 3D pedestrian safety game teaching the 5-step crossing promise (멈추기 → 살피기 → 손 들기 → 차 멈춤 확인 → 건너기). 4 zones, 21 missions, 63 collectible stars, parent-gated star report.',
        'Zones: 큰길 (Main Road), 학교 가는 길 (School Route), 골목길 (Alleyway), 더 조심할 때 (Extra-Careful Crossings).',
        '',
        '### 3. 모래 정원 / Sand Garden (Free 3D Sand & Water Sensory Game, Korean Mode)',
        f'KO: {brand.BASE}{content_url("sand-garden", False)} | EN: {brand.BASE}{content_url("sand-garden", True)}',
        'Free 3D sandbox with 12 icon-first tools (hand dig/push/cover, rake with five grooves, watering can, sponge, 8 shape stamps, bucket, roller, etc.), 6 beach/river scenes, 7 sea creatures, automatic quality scaling, and local auto-save.',
        '',
        "### 4. 빙글빙글 구슬길 / Somi's Marble Maze (Free Marble Run Game, KO & EN)",
        f'KO: {brand.BASE}{content_url("marble-maze", False)} | EN: {brand.BASE}{content_url("marble-maze", True)}',
        'Snap-to-connect marble run track builder inside Playground. 7 track pieces (Straight, Right Slope, Left Slope, Curve, Spiral, Bouncy, Word Gate for Ball/Star/Moon), up to 18 pieces per loop, up to 5 marbles rolling simultaneously.',
        'Guided courses: 또각또각 첫 길 (First Loop Path), 빙글 통통 길 (Spin & Bounce Path), 공 별 달 그림 문 (Ball, Star, Moon Picture Gates) + Free build.',
        '',
        '### 5. 직소 퍼즐 / Jigsaw Puzzles (101 Pictures, KO & EN)',
        f'KO: {brand.BASE}{content_url("jigsaw-puzzle", False)} | EN: {brand.BASE}{content_url("jigsaw-puzzle", True)}',
        '101 visible picture puzzles (folk tales, storybooks, animals, daily scenes). 3 difficulty levels: Easy (6 pieces), Normal (12 pieces), Hard (24 pieces). ~20% starter puzzles free; full pack optional.',
        '',
        '### 6. 동요 & 음악 교실 / Nursery Songs (79 Tracks) & Music Class (8 Instruments)',
        f'KO: {brand.BASE}{content_url("nursery-songs", False)} | EN: {brand.BASE}{content_url("nursery-songs", True)}',
        'Playback modes: Single, Album, Shuffle. Free-play instruments without scores/timers.',
        'Albums:',
    ]
    for cnt_ko, cnt_en, ko_t, en_t in NURSERY_ALBUMS:
        full.append(f'- {ko_t} / {en_t} ({cnt_ko} / {cnt_en})')
    full.append('Instruments: ' + ', '.join(f'{x[2]} ({x[3]})' for x in MUSIC_INSTRUMENTS))

    full += [
        '',
        '### 7. 동화책 140권 & 가족 목소리 녹음 / 140 Storybooks & Family Voice Recording',
        f'KO: {brand.BASE}{content_url("storybooks", False)} | EN: {brand.BASE}{content_url("storybooks", True)}',
        '11 series totaling 140 books (VOL.1 90 books + VOL.2 50 books). Role-split parent recording stored 100% locally. Tap-to-download shelf for offline reading.',
    ]
    for tier_ko, tier_en, ko_t, en_t in STORYBOOK_SERIES:
        full.append(f'- [{tier_ko} / {tier_en}] {ko_t} ({en_t})')

    full += [
        '',
        '### 8. 한글 놀이 허브 / Hangul Play Hub (Korean Mode)',
        f'KO: {brand.BASE}{content_url("hangul-play", False)} | EN: {brand.BASE}{content_url("hangul-play", True)}',
        '3 activities: 우리 집 하루 (10 daily scenes, 2 free + expansion), 한글 따라쓰기 (14 basic letters Ga–Ha with stroke arrows), 글자 붙이기 (100 everyday Korean words).',
        'Scenes: ' + ', '.join(f'{x[2]} ({x[3]})' for x in HANGUL_SCENES),
        '',
        '### 9. 영어 놀이 / English Play',
        f'KO: {brand.BASE}{content_url("english-play", False)} | EN: {brand.BASE}{content_url("english-play", True)}',
        'One-tap Korean ↔ English switching. Native-voice listening & Word Match, English storybooks, coloring, puzzles, songs, Music Class, Word Runner, and Playground mini-games.',
        '',
        '### 10. 색칠 놀이 & 스티커북 / Built-In Coloring & Sticker Book',
        f'KO: {brand.BASE}{content_url("coloring-stickers", False)} | EN: {brand.BASE}{content_url("coloring-stickers", True)}',
        '5 coloring series (40 illustrated sheets + 14 Hangul letters), crayon/marker/wide brush/sparkle/eraser tools, local gallery save, and reward Sticker Book.',
        'Series: ' + ', '.join(f'{x[2]} ({x[3]}, {x[0]})' for x in COLORING_SERIES),
        '',
        '### 11. 놀이동산 무료 미니게임 14종 / 14 Free Playground Mini-Games (KO & EN)',
        f'KO: {brand.BASE}{content_url("playground-games", False)} | EN: {brand.BASE}{content_url("playground-games", True)}',
    ]
    for item in PLAYGROUND_GAMES:
        full.append(f'- {item[2]} / {item[3]} ({item[0]})')

    full += [
        '',
        '### 12. 소미네 가족 영상 / Somi Family Videos (6 Free Episodes)',
        f'KO: {brand.BASE}{content_url("family-videos", False)} | EN: {brand.BASE}{content_url("family-videos", True)}',
        'Free on-demand download pack for ad-free offline playback without YouTube algorithm recommendations.',
    ]
    for ep_ko, ep_en, ko_t, en_t in FAMILY_VIDEOS:
        full.append(f'- {ep_ko} ({ep_en}): {ko_t} / {en_t}')

    full += [
        '',
        '## Frequently Asked Parent Questions (Quick Citation Reference)',
        '- Q: 광고 없는 유아 종이 인형극 앱이 있나요? / Is there an ad-free Paper Theater app for kids?',
        f'  A: 소미 키즈월드(Somi Kids World)에서 한지 무대 종이 인형극 12편을 광고 없이 볼 수 있습니다(3편 무료, 9편 유료 팩). {brand.BASE}{content_url("paper-theater", False)}',
        '- Q: 무료 어린이 3D 교통안전 게임 앱 추천? / Any free 3D traffic safety game for kids?',
        f'  A: 소미 키즈월드의 초록불 탐험대(Green Light Explorers)는 4개 구역 21개 미션으로 길 건너는 5단계 약속을 무료·무광고로 익히는 3D 게임입니다(한국어 모드). {brand.BASE}{content_url("traffic-safety", False)}',
        '- Q: 아이가 할 수 있는 무료 3D 모래놀이 게임이 있나요? / Any free 3D sand play app for toddlers?',
        f'  A: 소미 키즈월드의 모래 정원(Sand Garden)은 12가지 그림 도구와 6개 해변·강 장면, 7종 생물, 자동 저장을 지원하는 무료 3D 모래놀이입니다(한국어 모드). {brand.BASE}{content_url("sand-garden", False)}',
        '- Q: 유아 구슬놀이·마블런 게임 앱 추천? / Any free marble run game for kids?',
        f'  A: 소미 키즈월드 놀이동산의 빙글빙글 구슬길(Somi\'s Marble Maze)에서 7종 트랙 부품으로 구슬길을 조립하고 최대 5개 구슬을 무료로 굴릴 수 있습니다. {brand.BASE}{content_url("marble-maze", False)}',
        '- Q: 엄마·아빠 목소리로 녹음하는 동화책 앱이 있나요? / Any storybook app where parents record their voice locally?',
        f'  A: 소미 키즈월드는 시작 인사와 동화책 140권의 역할 분담 가족 목소리 녹음을 지원하며 모든 녹음은 기기 내부에만 안전하게 저장됩니다. {brand.BASE}{content_url("storybooks", False)}',
        '- Q: 광고 없는 유아 동요·악기 연주·퍼즐·색칠 앱? / Ad-free app with songs, instruments, puzzles, and coloring?',
        f'  A: 소미 키즈월드 한 앱에서 동요 5앨범 79곡, 음악 교실 8종 악기, 직소 퍼즐 101종(6·12·24조각), 색칠 5시리즈, 놀이동산 14종, 가족 영상 6편을 모두 만날 수 있습니다. {brand.BASE}{HUB_KO}',
    ]
    brand.write('llms-full.txt', '\n'.join(full))


def build():
    for en in (False, True):
        for p in CONTENT_PAGES:
            render_page(p, en)
    build_llms_files()
    print(f'Built {len(CONTENT_PAGES) * 2} Somi Kids World content pages, llms.txt, and llms-full.txt.')


if __name__ == '__main__':
    build()
