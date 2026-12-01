# Make content/{en,ja,zh-tw}/christmas.md from content/ko/christmas.md by exact segment replacement,
# so every link, number cell and tag stays the same as the Korean page. usage: python3 drafts/christmas/translate_christmas.py .
# When the Korean page changes, a segment that no longer matches stops the script (nothing is guessed).
import re, sys, pathlib

ROOT = pathlib.Path(sys.argv[1])
KO = (ROOT / "content/ko/christmas.md").read_text(encoding="utf-8")
L = ["en", "ja", "zh-tw"]

FRONT = {
 "en": dict(title="Seoul Christmas markets, decorations and gifts 2026",
            description="6 Christmas markets in Seoul (Gwanghwamun, Lotte Jamsil, Sejong Center and more) with dates, hours and how to get there; prices of Christmas decorations and gifts (all 76 Daiso items ₩1,000–5,000); cake pre-orders; sale D-days; how to choose a tree and what the words mean.",
            lede="Christmas markets, tree decorations, gifts and cakes: where and how much. See it in numbers, plus what to know before you buy, all in one place.",
            verified_note="official announcements and news reports"),
 "ja": dict(title="ソウルのクリスマスマーケット・飾り・ギフト 2026",
            description="ソウルのクリスマスマーケット6か所(光化門・ロッテ蚕室・世宗文化会館など)の日程・時間・行き方、クリスマスの飾り・ギフトの値段(ダイソー76点はすべて1千〜5千ウォン)、ケーキ予約、セールのD-day、ツリーの選び方と用語。",
            lede="クリスマスマーケット・ツリーの小物・ギフト・ケーキ、どこでいくら。数字で見て、買う前に知ることまでまとめてどうぞ。",
            verified_note="公式発表・報道で"),
 "zh-tw": dict(title="首爾聖誕市集・裝飾・禮物 2026",
            description="首爾聖誕市集 6 處(光化門・樂天蠶室・世宗文化會館等)的日期・時間・怎麼去,聖誕裝飾・禮物價格(大創 76 件全部 1千〜5千韓元),蛋糕預購,特賣倒數,挑聖誕樹的方法與用語。",
            lede="聖誕市集・聖誕樹小物・禮物・蛋糕,在哪裡、多少錢。用數字看,買之前要知道的也一次看懂。",
            verified_note="依官方公告與新聞報導"),
}

# (Korean segment, en, ja, zh-tw) — applied in order, each must be found in the Korean text
R = [
 ('aria-label="오늘의 트렌드"', 'aria-label="Today\'s trend"', 'aria-label="今日のトレンド"', 'aria-label="今日趨勢"'),
 ('트렌드 · 2026-12-01 기준</p>',
  'Trend · as of 2026-12-01<span class="src">↗ = opens a Korean-language page</span></p>',
  'トレンド · 2026-12-01時点<span class="src">↗ = 韓国語のページが開きます</span></p>',
  '趨勢 · 截至 2026-12-01<span class="src">↗ = 開啟韓文頁面</span></p>'),
 ('뚜레쥬르 케이크 예약 <b>최대 30%</b> <span class="dday" data-today="오늘 마감">D-21</span></a>',
  'Tous les Jours cake pre-order <b>up to 30%</b> <span class="dday" data-today="Ends today">D-21</span> ↗</a>',
  'トゥレジュール ケーキ予約 <b>最大30%</b> <span class="dday" data-today="今日まで">D-21</span> ↗</a>',
  '多樂之日 蛋糕預購 <b>最高 30%</b> <span class="dday" data-today="今天截止">D-21</span> ↗</a>'),
 ("까사미아 온라인 'HAPPY HOLIDAY' <b>최대 50%</b> <span class=\"dday\" data-today=\"오늘 마감\">D-23</span></a>",
  "Casamia online 'HAPPY HOLIDAY' <b>up to 50%</b> <span class=\"dday\" data-today=\"Ends today\">D-23</span> ↗</a>",
  "カサミア「HAPPY HOLIDAY」オンライン <b>最大50%</b> <span class=\"dday\" data-today=\"今日まで\">D-23</span> ↗</a>",
  "Casamia 線上「HAPPY HOLIDAY」 <b>最高 50%</b> <span class=\"dday\" data-today=\"今天截止\">D-23</span> ↗</a>"),
 ('롯데 잠실 크리스마스 마켓 <span class="dday" data-today="오늘 마감">D-33</span></a>',
  'Lotte Jamsil Christmas Market <span class="dday" data-today="Ends today">D-33</span> ↗</a>',
  'ロッテ蚕室クリスマスマーケット <span class="dday" data-today="今日まで">D-33</span> ↗</a>',
  '樂天蠶室聖誕市集 <span class="dday" data-today="今天截止">D-33</span> ↗</a>'),
 ('광화문 마켓 <span class="dday" data-today="오늘 마감">12/11 시작</span></a>',
  'Gwanghwamun Market <span class="dday" data-today="Ends today">starts Dec 11</span></a>',
  '光化門マーケット <span class="dday" data-today="今日まで">12/11から</span></a>',
  '光化門市集 <span class="dday" data-today="今天截止">12/11 開始</span></a>'),
 ('한강 크리스마스마켓 <span class="dday" data-today="오늘 마감">12/24 시작</span></a>',
  'Hangang Christmas Market <span class="dday" data-today="Ends today">starts Dec 24</span> ↗</a>',
  '漢江クリスマスマーケット <span class="dday" data-today="今日まで">12/24から</span> ↗</a>',
  '漢江聖誕市集 <span class="dday" data-today="今天截止">12/24 開始</span> ↗</a>'),
 ('<strong>3.7배</strong><span>까사미아 온라인몰 크리스마스 상품 매출(11/1~20, 10월 같은 기간보다)</span><span class="src">신세계까사 발표 11/23</span>',
  '<strong>3.7×</strong><span>Casamia online Christmas item sales, Nov 1–20 vs the same days in Oct</span><span class="src">Shinsegae Casa 11/23</span>',
  '<strong>3.7倍</strong><span>カサミア通販のクリスマス商品売上(11/1〜20、10月同期比)</span><span class="src">新世界カサ発表 11/23</span>',
  '<strong>3.7 倍</strong><span>Casamia 線上商城聖誕商品銷售額(11/1〜20,和 10 月同期比)</span><span class="src">新世界 Casa 公布 11/23</span>'),
 ("<span>11번가 '크리스마스 소품' 검색(11/13~22, 직전 열흘보다)</span><span class=\"src\">11번가 발표, 브릿지경제 11/25</span>",
  "<span>11st searches for '크리스마스 소품' (Christmas decor), Nov 13–22 vs the 10 days before</span><span class=\"src\">11st announced · Bridge Econ 11/25</span>",
  "<span>11番街「크리스마스 소품」(クリスマス小物)の検索(11/13〜22、直前10日間比)</span><span class=\"src\">11番街・ブリッジ経済 11/25</span>",
  "<span>11街「크리스마스 소품」(聖誕小物)搜尋量(11/13〜22,和前 10 天比)</span><span class=\"src\">11街公布,Bridge經濟 11/25</span>"),
 ('<strong>1만6천+</strong><span>롯데 잠실 마켓 예약이 열린 11/9 동시 접속자. 11월 주말 빠른 입장권은 30분 만에 매진</span><span class="src">롯데백화점 발표, 헤럴드경제 11/19</span>',
  '<strong>16,000+</strong><span>People online at once when Lotte Jamsil booking opened (11/9). Nov weekend fast-entry sold out in 30 min</span><span class="src">Lotte·Herald Biz 11/19</span>',
  '<strong>1万6千+</strong><span>ロッテ蚕室マーケット予約開始11/9の同時接続者。11月週末の優先入場券は30分で完売</span><span class="src">ロッテ・ヘラルド経済 11/19</span>',
  '<strong>1萬6千+</strong><span>樂天蠶室市集 11/9 開放預約時的同時上線人數。11 月週末快速入場券 30 分鐘就賣完</span><span class="src">樂天百貨公布,Herald經濟 11/19</span>'),
 ("가게가 앞세운 상품과 값<span class=\"src\">가게 발표 · '출처:' 뒤는 출처가 그 상품을 부른 말 · 판매 순위 아님</span>",
  "Store picks, prices<span class=\"src\">store news · 'Source:' = what the source called it · not a ranking</span>",
  "お店が前面に出した商品と値段<span class=\"src\">お店の発表・「出典:」の後は出典での呼び名・売上順位ではない</span>",
  "店家主打的商品與價格<span class=\"src\">店家公布・「出處:」後面是出處對該商品的稱呼・不是銷售排名</span>"),
 ("집모양 어드벤트 캘린더(24칸)</a> <small>출처: '대표 상품' · 품번 있음 · 매장 재고 조회 화면 단계는 확인 못 함</small></span><span class=\"r\">다이소 1081347</span><span class=\"p\">5,000원</span>",
  "House-shaped advent calendar (24 doors)</a><small class=\"ko\" lang=\"ko\">집모양 어드벤트 캘린더(24칸)</small> <small>Source: 'flagship item' · item no. given · store stock-check steps not checked</small></span><span class=\"r\">Daiso 1081347</span><span class=\"p\">₩5,000</span>",
  "家の形のアドベントカレンダー(24マス)</a><small class=\"ko\" lang=\"ko\">집모양 어드벤트 캘린더(24칸)</small> <small>出典:「代表商品」・品番あり・店舗の在庫照会画面の手順は未確認</small></span><span class=\"r\">ダイソー 1081347</span><span class=\"p\">₩5,000</span>",
  "房子造型降臨曆(24 格)</a><small class=\"ko\" lang=\"ko\">집모양 어드벤트 캘린더(24칸)</small> <small>出處:「代表商品」・有商品編號・門市庫存查詢畫面的步驟未確認</small></span><span class=\"r\">大創 1081347</span><span class=\"p\">₩5,000</span>"),
 ('워터볼 미니</a></span><span class="r">다이소 1081499</span><span class="p">1,000원</span>',
  'Mini water globe</a> <span lang="ko">워터볼 미니</span></span><span class="r">Daiso 1081499</span><span class="p">₩1,000</span>',
  'ミニ ウォーターボール</a> <span lang="ko">워터볼 미니</span></span><span class="r">ダイソー 1081499</span><span class="p">₩1,000</span>',
  '迷你水晶球</a> <span lang="ko">워터볼 미니</span></span><span class="r">大創 1081499</span><span class="p">₩1,000</span>'),
 ("케이크 '딸무크'(딸기·초콜릿)</a> <small>출처: '대표 상품' · 11/26부터 · 지난해 크리스마스 직전 10일 하루 평균 약 1000개</small></span><span class=\"r\">이마트 베이커리</span><span class=\"p\">27,980원</span>",
  "'Ttalmuk' cake (strawberry, chocolate)</a> <span lang=\"ko\">딸무크</span> <small>Source: 'flagship item' · from Nov 26 · last year ~1000 a day, 10 days pre-Christmas</small></span><span class=\"r\">E-mart bakery</span><span class=\"p\">₩27,980</span>",
  "ケーキ「<span lang=\"ko\">딸무크</span>」(タルムク、いちご・チョコ)</a> <small>出典:「代表商品」・11/26から・昨年は直前10日間に1日平均約1000個</small></span><span class=\"r\">イーマート ベーカリー</span><span class=\"p\">₩27,980</span>",
  "蛋糕「<span lang=\"ko\">딸무크</span>」(草莓・巧克力)</a> <small>出處:「代表商品」・11/26 起・去年聖誕節前 10 天平均一天約 1000 個</small></span><span class=\"r\">E-mart 烘焙坊</span><span class=\"p\">₩27,980</span>"),
 ("11번가에서 검색이 늘어난 말(앞에 '크리스마스')<span class=\"src\">11/13~22, 직전 열흘보다 · 11번가 발표(브릿지경제 11/25) · 판매량 아님</span>",
  "Searches that grew on 11st (each starts with '크리스마스', Christmas)<span class=\"src\">Nov 13–22, vs the 10 days before · 11st (Bridge Economy Nov 25) · not sales</span>",
  "11番街の検索増(「크리스마스」+)<span class=\"src\">11/13〜22・直前10日比・ブリッジ経済 11/25・販売数でない</span>",
  "11街搜尋增加的詞(前面加「크리스마스」=聖誕)<span class=\"src\">11/13〜22,和前 10 天比・11街公布(Bridge經濟 11/25)・不是銷售量</span>"),
 ('<b title="크리스마스 소품">소품</b>', '<b title="크리스마스 소품">Decor items</b>', '<b title="크리스마스 소품">小物</b>', '<b title="크리스마스 소품">小物</b>'),
 ('<b title="크리스마스 리스">리스</b>', '<b title="크리스마스 리스">Wreath</b>', '<b title="크리스마스 리스">リース</b>', '<b title="크리스마스 리스">花圈</b>'),
 ('<b title="크리스마스 장식">장식</b>', '<b title="크리스마스 장식">Decorations</b>', '<b title="크리스마스 장식">飾り</b>', '<b title="크리스마스 장식">裝飾</b>'),
 ('<b title="크리스마스 트리">트리</b>', '<b title="크리스마스 트리">Tree</b>', '<b title="크리스마스 트리">ツリー</b>', '<b title="크리스마스 트리">聖誕樹</b>'),
 ('Nadri 읽기: 트리보다 소품·리스 검색이 더 많이 늘었어요. 다이소 크리스마스 소품 76개는 값이 1,000~5,000원',
  "Nadri's reading: decor and wreaths grew more than trees. Daiso's 76 items: ₩1,000–5,000",
  'Nadriの読み: ツリーより小物・リースの検索が増えました。ダイソーの小物76点は1,000〜5,000ウォン',
  'Nadri 解讀:小物・花圈的搜尋比聖誕樹增加得更多。大創 76 件聖誕小物價格是 1,000〜5,000 韓元'),
 ('다이소몰 크리스마스 마켓(공식 온라인몰) →</a>', 'Daiso Mall Christmas Market (official online store) ↗</a>',
  'ダイソーモール「クリスマスマーケット」(公式通販) ↗</a>', '大創商城「聖誕市集」(官方網路商店) ↗</a>'),
 ('다이소 76개 전체(공식) →</a>', 'All 76 Daiso items (official) ↗</a>', 'ダイソー76点すべて(公式) ↗</a>', '大創 76 件全部(官方) ↗</a>'),
 ('구경하며 사는 마켓 6곳: 언제·몇 시·가는 길 <span class="src">서울시·서울문화포털·VISIT SEOUL·신세계그룹 뉴스룸·코리아타임스·헤럴드경제·서울경제·테크M · 12/1 다시 확인</span>',
  '6 markets: when, hours, getting there <span class="src">Seoul city · Culture Portal · VISIT SEOUL · Shinsegae · Korea Times · Herald Biz. · Seoul Econ. · TechM · rechecked Dec 1</span>',
  '見て買えるマーケット6か所: いつ・何時・行き方 <span class="src">ソウル市・ソウル文化ポータル・VISIT SEOUL・新世界グループ ニュースルーム・コリアタイムズ・ヘラルド経済・ソウル経済・テックM・12/1に再確認</span>',
  '邊逛邊買的市集 6 處:何時・幾點・怎麼去 <span class="src">首爾市・首爾文化入口網・VISIT SEOUL・新世界集團新聞室・韓國時報・Herald經濟・首爾經濟・TechM・12/1 再次確認</span>'),
 ('<th>어디</th><th>언제</th><th>몇 시</th><th>파는 것</th><th>가는 길</th>',
  "<th>Where</th><th>When</th><th>Hours</th><th>What's sold</th><th>Getting there</th>",
  '<th>どこ</th><th>いつ</th><th>何時</th><th>売っているもの</th><th>行き方</th>',
  '<th>哪裡</th><th>何時</th><th>幾點</th><th>賣什麼</th><th>怎麼去</th>'),
 ('광화문 마켓 →</a></td><td class="n">12/11~1/10</td><td>일~목 17:30~22:00<br>금·토 ~22:30</td><td>크리스마스 소품·먹거리 부스, 입장 무료</td><td>5호선 광화문역 9번 출구 181m</td>',
  'Gwanghwamun Market →</a><br><small lang="ko">광화문 마켓</small></td><td class="n">Dec 11 – Jan 10</td><td>Sun–Thu 17:30–22:00<br>Fri–Sat to 22:30</td><td>Booths with Christmas decor and food, free entry</td><td>Gwanghwamun Station (Line 5), Exit 9, 181 m</td>',
  '光化門マーケット →</a><br><small lang="ko">광화문 마켓</small></td><td class="n">12/11〜1/10</td><td>日〜木 17:30〜22:00<br>金・土 〜22:30</td><td>クリスマス小物・食べ物のブース、入場無料</td><td>5号線 光化門駅 9番出口 181m</td>',
  '光化門市集 →</a><br><small lang="ko">광화문 마켓</small></td><td class="n">12/11〜1/10</td><td>週日〜週四 17:30〜22:00<br>週五・週六 〜22:30</td><td>聖誕小物・美食攤位,免費入場</td><td>5 號線光化門站 9 號出口 181 公尺</td>'),
 ('세종문화회관 겨울 마켓 →</a></td><td class="n">~1/3</td><td>매일 11:00~21:00</td><td>주마다 10~20팀: 장식·뜨개·도자기·액세서리. 1만 원 이상 사면 추첨</td><td>5호선 광화문역 1·8번 출구 270m(세종문화회관)</td>',
  'Sejong Center winter market →</a><br><small lang="ko">세종문화회관 겨울 마켓</small></td><td class="n">to Jan 3</td><td>Daily 11:00–21:00</td><td>10–20 sellers each week: decorations, knitting, pottery, accessories. Spend ₩10,000 or more to enter a prize draw</td><td>Gwanghwamun Station (Line 5), Exits 1 and 8, 270 m (Sejong Center)</td>',
  '世宗文化会館 冬のマーケット →</a><br><small lang="ko">세종문화회관 겨울 마켓</small></td><td class="n">〜1/3</td><td>毎日 11:00〜21:00</td><td>週ごとに10〜20組: 飾り・編み物・陶器・アクセサリー。1万ウォン以上買うと抽選</td><td>5号線 光化門駅 1・8番出口 270m(世宗文化会館)</td>',
  '世宗文化會館冬季市集 →</a><br><small lang="ko">세종문화회관 겨울 마켓</small></td><td class="n">〜1/3</td><td>每天 11:00〜21:00</td><td>每週 10〜20 組:裝飾・編織・陶瓷・飾品。消費滿 1 萬韓元可抽獎</td><td>5 號線光化門站 1・8 號出口 270 公尺(世宗文化會館)</td>'),
 ("롯데 잠실 크리스마스 마켓 →</a></td><td class=\"n\">11/19~1/3</td><td>매일 11:30~22:00<br>2층 회전목마 ~21:30</td><td>상점 40여 곳(절반이 먹거리), 17m 시계탑. 빠른 입장권은 예약: 11월 주말분은 30분 만에 매진, 12월분 예약 일정은 연 출처에 없음. 예약 받은 곳: 롯데백화점몰 등, 해외 방문객은 클룩 등(기사 기준, 예약 화면은 확인 못 함)</td><td>잠실 롯데월드타워 '월드파크' 야외 잔디광장. 2·8호선 잠실역 11번 출구 84m는 롯데월드몰 기준(VISIT SEOUL) — 잔디광장 쪽 출구는 출처에 없음</td>",
  "Lotte Jamsil Christmas Market →</a><br><small lang=\"ko\">롯데 잠실 크리스마스 마켓</small></td><td class=\"n\">Nov 19 – Jan 3</td><td>Daily 11:30–22:00<br>Carousel to 21:30 (article: '2층 회전목마' — on the 2nd floor or two-tier, not clear)</td><td>About 40 shops (half are food), a 17 m clock tower. Fast-entry tickets need booking: November weekend tickets sold out in 30 minutes; December booking dates are not in the sources we opened. Bookings were taken on the Lotte Department Store online mall and others, and for visitors from abroad on Klook and others (per the articles; we did not check the booking screens)</td><td>Outdoor lawn of 'World Park' at Lotte World Tower, Jamsil. Jamsil Station (Lines 2 and 8), Exit 11, 84 m is measured to Lotte World Mall (VISIT SEOUL) — the exit on the lawn side is not in the sources</td>",
  "ロッテ蚕室クリスマスマーケット →</a><br><small lang=\"ko\">롯데 잠실 크리스마스 마켓</small></td><td class=\"n\">11/19〜1/3</td><td>毎日 11:30〜22:00<br>回転木馬〜21:30(記事の表記「2층 회전목마」:2階か2段式かは不明)</td><td>店舗40か所ほど(半分が食べ物)、高さ17mの時計塔。優先入場券は予約制: 11月の週末分は30分で売り切れ、12月分の予約日程は確認できた出典にありません。予約の受付先: ロッテ百貨店モールなど、海外からの訪問者はKlookなど(記事による。予約画面は未確認)</td><td>蚕室 ロッテワールドタワー「ワールドパーク」の屋外芝生広場。2・8号線 蚕室駅 11番出口 84mはロッテワールドモール基準(VISIT SEOUL) — 芝生広場側の出口は出典にありません</td>",
  "樂天蠶室聖誕市集 →</a><br><small lang=\"ko\">롯데 잠실 크리스마스 마켓</small></td><td class=\"n\">11/19〜1/3</td><td>每天 11:30〜22:00<br>旋轉木馬〜21:30(報導寫「2층 회전목마」:在 2 樓還是雙層不明)</td><td>約 40 家店(一半是美食)、17 公尺鐘塔。快速入場券要預約:11 月週末場 30 分鐘賣完,12 月場的預約時間在我們查到的出處中沒有。受理預約的地方:樂天百貨商城等,海外旅客是 Klook 等(依報導,預約畫面未確認)</td><td>蠶室樂天世界塔「World Park」戶外草坪廣場。2・8 號線蠶室站 11 號出口 84 公尺是以樂天世界購物城為準(VISIT SEOUL)——靠草坪廣場那側的出口出處中沒有</td>"),
 ('신세계 홀리데이 마켓 →</a></td><td class="n">본점 11/24~12/31<br>강남점 10/30~12/28</td><td>출처에 없음</td><td>크리스마스 소품·선물, 타로·캐리커처 체험</td><td>신세계백화점 본점(명동)·강남점 안. 층은 출처에 없음</td>',
  'Shinsegae Holiday Market →</a><br><small lang="ko">신세계 홀리데이 마켓</small></td><td class="n">Main store Nov 24 – Dec 31<br>Gangnam store Oct 30 – Dec 28</td><td>Not in the sources</td><td>Christmas decor and gifts, tarot and caricature drawing</td><td>Inside Shinsegae Department Store, main store (Myeongdong) and Gangnam store. The floor is not in the sources</td>',
  '新世界ホリデーマーケット →</a><br><small lang="ko">신세계 홀리데이 마켓</small></td><td class="n">本店 11/24〜12/31<br>江南店 10/30〜12/28</td><td>出典にありません</td><td>クリスマス小物・ギフト、タロット・似顔絵の体験</td><td>新世界百貨店 本店(明洞)・江南店の中。階は出典にありません</td>',
  '新世界 Holiday Market →</a><br><small lang="ko">신세계 홀리데이 마켓</small></td><td class="n">總店 11/24〜12/31<br>江南店 10/30〜12/28</td><td>出處中沒有</td><td>聖誕小物・禮物,塔羅・漫畫肖像體驗</td><td>新世界百貨總店(明洞)・江南店內。樓層出處中沒有</td>'),
 ('남대문시장 조화 상가 →</a></td><td class="n">월~토<br>일요일 쉼</td><td>가게마다 다름</td><td>트리 장식·인형·반짝이 전구</td><td>4호선 회현역 7번 출구 17m(시장 입구). 조화 상가는 꽃시장(E동 3층)에서 몇 블록 거리 — 정확한 동·층은 출처에 없음</td>',
  'Namdaemun Market, artificial flower shops →</a><br><small lang="ko">남대문시장 조화 상가</small></td><td class="n">Mon–Sat<br>closed Sunday</td><td>Differs by shop</td><td>Tree ornaments, dolls, twinkling lights</td><td>Hoehyeon Station (Line 4), Exit 7, 17 m (market entrance). The artificial flower shops are a few blocks from the flower market (Building E, 3F) — the exact building and floor are not in the sources</td>',
  '南大門市場 造花の商店街 →</a><br><small lang="ko">남대문시장 조화 상가</small></td><td class="n">月〜土<br>日曜休み</td><td>店ごとに違う</td><td>ツリーの飾り・人形・きらきらのライト</td><td>4号線 会賢駅 7番出口 17m(市場の入口)。造花の商店街は花市場(E棟3階)から数ブロック — 正確な棟・階は出典にありません</td>',
  '南大門市場人造花商街 →</a><br><small lang="ko">남대문시장 조화 상가</small></td><td class="n">週一〜週六<br>週日公休</td><td>每家店不同</td><td>聖誕樹裝飾・玩偶・閃爍燈串</td><td>4 號線會賢站 7 號出口 17 公尺(市場入口)。人造花商街離花市(E 棟 3 樓)幾個街區——確切的棟・樓層出處中沒有</td>'),
 ("로맨틱 한강 크리스마스마켓 →</a></td><td class=\"n\">12/24~12/27</td><td>발표 전(12/1 확인)</td><td>출처에 없음. 같은 곳 12/24~31 '한강 나이트 사우나'는 이 마켓과 연계해 먹거리·체험을 운영할 계획(서울시 11/25)</td><td>뚝섬한강공원 청담대교 아래·'한강플플' 1층(서울문화포털). 공원까지 7호선 자양역 2번 출구 438m(VISIT SEOUL, 공원 기준)</td>",
  "Romantic Hangang Christmas Market →</a><br><small lang=\"ko\">로맨틱 한강 크리스마스마켓</small></td><td class=\"n\">Dec 24 – Dec 27</td><td>Not announced yet (checked Dec 1)</td><td>Not in the sources. Seoul city plans food and activities for the 'Hangang Night Sauna' (same place, Dec 24–31) linked with this market (Seoul city Nov 25)</td><td>Ttukseom Hangang Park, under Cheongdam Bridge and 1F of '한강플플' (Seoul Culture Portal). To the park: Jayang Station (Line 7), Exit 2, 438 m (VISIT SEOUL, measured to the park)</td>",
  "ロマンチック漢江クリスマスマーケット →</a><br><small lang=\"ko\">로맨틱 한강 크리스마스마켓</small></td><td class=\"n\">12/24〜12/27</td><td>発表前(12/1確認)</td><td>出典にありません。同じ場所の12/24〜31「漢江ナイトサウナ」は、このマーケットと連携して食べ物・体験を行う計画(ソウル市 11/25)</td><td>トゥクソム漢江公園 清潭大橋の下・「한강플플」1階(ソウル文化ポータル)。公園まで7号線 紫陽駅 2番出口 438m(VISIT SEOUL、公園基準)</td>",
  "浪漫漢江聖誕市集 →</a><br><small lang=\"ko\">로맨틱 한강 크리스마스마켓</small></td><td class=\"n\">12/24〜12/27</td><td>尚未公布(12/1 確認)</td><td>出處中沒有。同一地點 12/24〜31 的「漢江夜間三溫暖」計畫和這個市集合作,提供美食・體驗(首爾市 11/25)</td><td>纛島漢江公園清潭大橋下方・「한강플플」1 樓(首爾文化入口網)。到公園:7 號線紫陽站 2 號出口 438 公尺(VISIT SEOUL,以公園為準)</td>"),
 # core block
 ('aria-label="사기 전에 볼 기본 정보"', 'aria-label="Basics to check before you buy"', 'aria-label="買う前に見る基本情報"', 'aria-label="買之前要看的基本資訊"'),
 ('사기 전에 · 기본 정보</p>', 'Before you buy · the basics</p>', '買う前に · 基本情報</p>', '買之前 · 基本資訊</p>'),
 ('alt="천장까지 크리스마스 장식이 가득 걸린 서울의 장식 가게."',
  'alt="A decoration shop in Seoul with Christmas ornaments hanging all the way to the ceiling."',
  'alt="天井までクリスマスの飾りがぎっしり下がったソウルの飾りの店。"',
  'alt="首爾一家從天花板一路掛滿聖誕裝飾的裝飾品店。"'),
 ('<figcaption>예시 사진: 서울 거리의 크리스마스 장식 가게(2011년). <span class="tr-credit">사진: Daderot, <a href="https://creativecommons.org/publicdomain/zero/1.0/deed.ko"',
  '<figcaption>Example photo: a Christmas decoration shop on a Seoul street (2011). <span class="tr-credit">Photo: Daderot, <a href="https://creativecommons.org/publicdomain/zero/1.0/"',
  '<figcaption>例の写真: ソウルの通りのクリスマス飾りの店(2011年)。 <span class="tr-credit">写真:Daderot、<a href="https://creativecommons.org/publicdomain/zero/1.0/deed.ja"',
  '<figcaption>示意照片:首爾街頭的聖誕裝飾店(2011 年)。 <span class="tr-credit">照片:Daderot,<a href="https://creativecommons.org/publicdomain/zero/1.0/deed.zh_TW"'),
 ('CC0</a>, <a href="https://commons.wikimedia.org/wiki/File:Christmas_ornaments', 'CC0</a>, <a href="https://commons.wikimedia.org/wiki/File:Christmas_ornaments',
  'CC0</a>、<a href="https://commons.wikimedia.org/wiki/File:Christmas_ornaments', 'CC0</a>,<a href="https://commons.wikimedia.org/wiki/File:Christmas_ornaments'),
 ('위키미디어 공용</a>(잘라 씀)', 'Wikimedia Commons</a> (cropped)', 'ウィキメディア・コモンズ</a>(切り抜き)', '維基共享資源</a>(裁切)'),
 ("어드벤트 캘린더 = 12월 1일부터 하루 한 칸<span class=\"src\">위키백과 'Advent calendar' · 다이소</span>",
  "Advent calendar = one door a day from December 1<span class=\"src\">Wikipedia 'Advent calendar' · Daiso</span>",
  "アドベントカレンダー = 12月1日から1日1マス<span class=\"src\">ウィキペディア「Advent calendar」・ダイソー</span>",
  "降臨曆 = 從 12 月 1 日起每天一格<span class=\"src\">維基百科「Advent calendar」・大創</span>"),
 ('aria-label="12월 1일부터 24일까지 하루에 한 칸"', 'aria-label="One door a day, December 1 to 24"', 'aria-label="12月1日から24日まで1日1マス"', 'aria-label="從 12 月 1 日到 24 日,每天一格"'),
 ('서랍형은 초콜릿·쪽지를 내가 채워서 선물 · 퍼즐형은 매일 조각을 맞춰 24일에 완성 · 책모양은 14칸',
  'Drawer type: fill it with chocolates or notes yourself and give it as a gift · Puzzle type: add a piece every day, finished on the 24th · Book type: 14 doors',
  '引き出し型はチョコやメモを自分で入れて贈る・パズル型は毎日ピースをはめて24日に完成・本の形は14マス',
  '抽屜型:自己放巧克力・小紙條再送人・拼圖型:每天拼一片,24 日完成・書本造型是 14 格'),
 ('얼마면 되나요<span class="src">다이소 공식 · CJ푸드빌 11/11 · 코리아헤럴드 11/21</span>',
  'How much?<span class="src">Daiso official · CJ Foodville Nov 11 · Korea Herald Nov 21</span>',
  'いくらくらい?<span class="src">ダイソー公式・CJフードビル 11/11・コリアヘラルド 11/21</span>',
  '大概多少錢<span class="src">大創官方・CJ Foodville 11/11・韓國先驅報 11/21</span>'),
 ('<b>1천~5천원</b><span>다이소 크리스마스 소품 76개</span>', '<b>₩1,000–5,000</b><span>76 Daiso Christmas items</span>',
  '<b>1千〜5千ウォン</b><span>ダイソーのクリスマス小物76点</span>', '<b>1千〜5千韓元</b><span>大創聖誕小物 76 件</span>'),
 ('<b>최대 30%↓</b><span>뚜레쥬르 케이크, 앱에서 사전예약하면(~12/22)</span>', '<b>Up to 30%↓</b><span>Tous les Jours cakes, when you pre-order in the app (to Dec 22)</span>',
  '<b>最大30%↓</b><span>トゥレジュールのケーキ、アプリで事前予約すると(〜12/22)</span>', '<b>最高 30%↓</b><span>多樂之日蛋糕,用 App 預購(〜12/22)</span>'),
 ('<b>2.5만~20만원</b><span>기사에 나온 호텔 크리스마스 케이크</span>', '<b>₩25,000–200,000</b><span>Hotel Christmas cakes in the news</span>',
  '<b>2.5万〜20万ウォン</b><span>記事に出たホテルのクリスマスケーキ</span>', '<b>2.5萬〜20萬韓元</b><span>報導中的飯店聖誕蛋糕</span>'),
 ('트리 고르기: 4가지<span class="src">11번가·이마트 발표(뉴스투데이 11/26 · 신세계그룹 뉴스룸 11/26)</span>',
  'Choosing a tree: 4 kinds<span class="src">11st · E-mart (News2Day Nov 26 · Shinsegae Group newsroom Nov 26)</span>',
  'ツリーの選び方: 4種類<span class="src">11番街・イーマート発表(ニューストゥデイ 11/26・新世界グループ ニュースルーム 11/26)</span>',
  '挑聖誕樹:4 種<span class="src">11街・E-mart 公布(News2Day 11/26・新世界集團新聞室 11/26)</span>'),
 ('<b>장식 없는 트리</b><span>내가 고른 장식을 달아요</span>', '<b>Plain tree</b><span>You hang the decorations you choose</span>',
  '<b>飾りなしのツリー</b><span>自分で選んだ飾りを付けます</span>', '<b>沒有裝飾的樹</b><span>掛上自己挑的裝飾</span>'),
 ('<b>풀세트</b><span>장식·LED 전구 등이 함께 들어 있어요</span>', '<b>Full set</b><span>Comes with decorations, LED lights and more</span>',
  '<b>フルセット</b><span>飾り・LEDライトなどが一緒に入っています</span>', '<b>全套</b><span>附裝飾・LED 燈串等</span>'),
 ('<b>원터치</b><span>펼치면 서요. 이마트 150cm는 5초, 장식·조명·리본 포함</span>', "<b>One-touch</b><span>Stands up when you open it. E-mart's 150 cm one takes 5 seconds; decorations, lights and ribbon included</span>",
  '<b>ワンタッチ</b><span>広げると立ちます。イーマートの150cmは5秒、飾り・ライト・リボン付き</span>', '<b>一拉即開</b><span>展開就能立起來。E-mart 150cm 款 5 秒,含裝飾・燈・緞帶</span>'),
 ('<b>벽에 거는 트리</b><span>바닥 자리가 좁을 때</span>', '<b>Wall tree</b><span>When floor space is tight</span>',
  '<b>壁に掛けるツリー</b><span>床の場所が狭いとき</span>', '<b>掛牆聖誕樹</b><span>地板空間小的時候</span>'),
 ('이름 뜻<span class="src">위키백과</span>', 'What the words mean<span class="src">Wikipedia</span>', '言葉の意味<span class="src">ウィキペディア</span>', '名稱的意思<span class="src">維基百科</span>'),
 ('<b>어드벤트 캘린더</b><span>크리스마스까지 날을 세는 달력. 칸을 하루 하나씩 열어요</span>', '<b>Advent calendar</b><span>A calendar that counts the days to Christmas. Open one door a day</span>',
  '<b>アドベントカレンダー</b><span>クリスマスまでの日を数えるカレンダー。1日1マスずつ開けます</span>', '<b>降臨曆</b><span>倒數到聖誕節的日曆。每天打開一格</span>'),
 ('<b>크리스마스 마켓</b><span>크리스마스 전 4주 동안 여는 거리 시장. 독일에서 시작</span>', '<b>Christmas market</b><span>A street market held in the 4 weeks before Christmas. Started in Germany</span>',
  '<b>クリスマスマーケット</b><span>クリスマス前の4週間に開く通りの市場。ドイツで始まった</span>', '<b>聖誕市集</b><span>聖誕節前 4 週舉辦的街頭市集。起源於德國</span>'),
 ('<b>가랜드</b><span>꽃·잎·종이 등을 엮어 걸어 두는 장식</span>', '<b>Garland</b><span>Flowers, leaves, paper and such strung together and hung up</span>',
  '<b>ガーランド</b><span>花・葉・紙などをつないで掛けておく飾り</span>', '<b>垂掛花環(Garland)</b><span>把花・葉・紙等串起來掛著的裝飾</span>'),
 ('<b>오르골</b><span>도는 원통의 핀이 쇠빗을 튕겨 노래가 나오는 상자</span>', '<b>Music box</b><span>A box where pins on a turning drum pluck a metal comb to play a tune</span>',
  '<b>オルゴール</b><span>回る筒のピンが金属の櫛をはじいて曲が鳴る箱</span>', '<b>音樂盒</b><span>轉動的圓筒上的針撥動金屬梳片,發出曲子的盒子</span>'),
 ('<b>워터볼(스노볼)</b><span>물이 든 투명한 공. 흔들면 눈가루가 천천히 내려요</span>', '<b>Water globe (snow globe)</b><span>A clear ball filled with water. Shake it and the snow falls slowly</span>',
  '<b>ウォーターボール(スノードーム)</b><span>水が入った透明な球。振ると雪がゆっくり降ります</span>', '<b>水晶球(雪花球)</b><span>裝了水的透明球。搖一搖,雪花會慢慢落下</span>'),
 ('<b>리스</b><span>꽃·잎·가지 등을 동그란 고리로 엮은 장식</span>', '<b>Wreath</b><span>Flowers, leaves, twigs and such woven into a ring</span>',
  '<b>リース</b><span>花・葉・枝などを丸い輪に編んだ飾り</span>', '<b>花圈(Wreath)</b><span>把花・葉・樹枝等編成圓環的裝飾</span>'),
 ('<span>매장에 있나? 다이소 공식 홈에 <a', "<span>In stock at a store? Daiso's official site has a <a",
  '<span>お店にある? ダイソー公式サイトに<a', '<span>門市有貨嗎?大創官網有<a'),
 ("'재고 조회'</a> 버튼이 있어요. 품번(7자리)을 넣는지 등 화면 단계는 Nadri가 열어 보지 못해 확인 못 했어요",
  "'재고 조회' (stock check)</a> button. We could not open it, so we have not checked the steps on that screen, such as whether you type the 7-digit item number",
  "「재고 조회」(在庫照会)</a>ボタンがあります。品番(7桁)を入れるのかなど画面の手順は、Nadriが開けなかったので確認できていません",
  "「재고 조회」(庫存查詢)</a>按鈕。要不要輸入商品編號(7 位數)等畫面步驟,Nadri 打不開,所以沒有確認"),
 ('비행기 탈 거면 워터볼은 부치는 짐에. 기내 액체는 용기 하나 100ml까지, 부치는 짐은 가능(인천공항, 워터볼이 따로 적혀 있진 않음)',
  'Flying? Put water globes in your checked bag. Liquids in the cabin: up to 100 ml per container; allowed in checked bags (Incheon Airport; water globes are not listed by name)',
  '飛行機に乗るならウォーターボールは預け荷物に。機内の液体は容器1つ100mlまで、預け荷物は可(仁川空港。ウォーターボールは個別に書かれていません)',
  '要搭飛機的話,水晶球放託運行李。機內液體每個容器 100ml 以內,託運行李可以(仁川機場,沒有特別寫到水晶球)'),
 ('남대문시장은 일요일 쉼. 꽃시장 손님 조언: 현금이나 계좌이체 준비. 꽃시장 가게들은 오후 3~4시부터 문을 닫기 시작해요',
  'Namdaemun Market is closed on Sundays. A flower-market shopper\'s tip: have cash or a bank transfer ready. Flower-market shops start closing around 3–4 p.m.',
  '南大門市場は日曜休み。花市場の客のアドバイス: 現金か口座振込の用意を。花市場の店は午後3〜4時ごろから閉まり始めます',
  '南大門市場週日公休。花市顧客的建議:準備現金或銀行轉帳。花市的店家下午 3〜4 點左右開始關門'),
 ("할인에는 조건이 있어요: 뚜레쥬르 최대 30%는 뚜레쥬르 앱 사전예약(~12/22), 까사미아 최대 50%는 온라인 기획전(~12/24). 크리스마스 할인 '코드'는 공식 발표에서 못 찾았어요",
  "Discounts have conditions: Tous les Jours up to 30% is for pre-orders in the Tous les Jours app (to Dec 22); Casamia up to 50% is in its online sale (to Dec 24). We found no Christmas discount 'codes' in official announcements",
  "割引には条件があります: トゥレジュールの最大30%はトゥレジュールアプリでの事前予約(〜12/22)、カサミアの最大50%はオンライン企画展(〜12/24)。クリスマスの割引「コード」は公式発表で見つかりませんでした",
  "折扣有條件:多樂之日最高 30% 限多樂之日 App 預購(〜12/22),Casamia 最高 50% 限線上企劃展(〜12/24)。官方公告中沒找到聖誕折扣「代碼」"),
 ('한 영수증 1만 5천 원 이상이면 <a href="/ko/tax-refund/">택스리펀드 대상인지 보기</a>',
  '₩15,000 or more on one receipt? <a href="/tax-refund/">See if you can get a tax refund</a>',
  '1枚のレシートで1万5千ウォン以上なら<a href="/ja/tax-refund/">免税(タックスリファンド)の対象か確認</a>',
  '單張收據 1 萬 5 千韓元以上,<a href="/zh-tw/tax-refund/">看看能不能退稅</a>'),
 # more
 ('왜 뜨나요? 더 보기</summary>', 'Why is it big? More</summary>', 'なぜ人気? もっと見る</summary>', '為什麼紅?看更多</summary>'),
 ("- **약 50일 전부터:** 서울 백화점들이 크리스마스 약 50일 전부터 입구를 장식했어요(코리아헤럴드 2026-11-08). 롯데백화점 본점(명동)은 외벽에 전구 2만 개, 2호선 을지로입구역 근처 100m는 '빛의 거리'.",
  "- **About 50 days ahead:** Seoul department stores decorated their entrances about 50 days before Christmas (Korea Herald 2026-11-08). Lotte Department Store's main store (Myeongdong) has 20,000 light bulbs on its outer wall, and 100 m near Euljiro 1-ga Station (Line 2) is a 'street of light'.",
  "- **約50日前から:** ソウルの百貨店はクリスマスの約50日前から入口を飾りました(コリアヘラルド 2026-11-08)。ロッテ百貨店本店(明洞)は外壁に電球2万個、2号線 乙支路入口駅近くの100mは「光の通り」。",
  "- **大約 50 天前起:** 首爾各百貨公司從聖誕節前約 50 天就開始布置入口(韓國先驅報 2026-11-08)。樂天百貨總店(明洞)外牆有 2 萬顆燈泡,2 號線乙支路入口站附近 100 公尺是「光之街」。"),
 ("- **집 꾸미기 숫자:** 까사미아 온라인몰 크리스마스 상품 매출 11/1~20에 10월 같은 기간의 3.7배. 까사미아는 크리스마스 장식 소품을 12/31까지 매장·온라인 30% 할인, 온라인 기획전 'HAPPY HOLIDAY'(11/23~12/24)는 최대 50%(신세계까사 2026-11-23). 11번가 검색(11/13~22, 직전 열흘보다): '크리스마스 소품' +102%, 리스 +49%, 장식 +48%, 트리 +32%(11번가, 브릿지경제 2026-11-25).",
  "- **Home decorating numbers:** Casamia online store sales of Christmas items on Nov 1–20 were 3.7 times the same days in October. Casamia has Christmas decor items 30% off in stores and online until Dec 31, and its online sale 'HAPPY HOLIDAY' (Nov 23 – Dec 24) is up to 50% off (Shinsegae Casa 2026-11-23). 11st searches (Nov 13–22, vs the 10 days before): '크리스마스 소품' (Christmas decor items) +102%, wreath +49%, decorations +48%, tree +32% (11st, Bridge Economy 2026-11-25).",
  "- **家の飾りつけの数字:** カサミア オンラインストアのクリスマス商品の売上は11/1〜20に10月の同じ期間の3.7倍。カサミアはクリスマスの飾り小物を12/31まで店舗・オンラインで30%引き、オンライン企画展「HAPPY HOLIDAY」(11/23〜12/24)は最大50%(新世界カサ 2026-11-23)。11番街の検索(11/13〜22、直前の10日間と比べて): 「크리스마스 소품」(クリスマス小物)+102%、リース+49%、飾り+48%、ツリー+32%(11番街、ブリッジ経済 2026-11-25)。",
  "- **居家布置的數字:** Casamia 線上商城聖誕商品銷售額 11/1〜20 是 10 月同期的 3.7 倍。Casamia 聖誕裝飾小物到 12/31 門市・線上折扣 30%,線上企劃展「HAPPY HOLIDAY」(11/23〜12/24)最高 50%(新世界 Casa 2026-11-23)。11街搜尋(11/13〜22,和前 10 天比):「크리스마스 소품」(聖誕小物)+102%,花圈 +49%,裝飾 +48%,聖誕樹 +32%(11街,Bridge經濟 2026-11-25)。"),
 ("- **마켓에 사람이 몰려요:** 롯데 잠실 크리스마스 마켓은 올해 4회째, 2023년부터 지난해까지 누적 110만 명(브릿지경제 2026-11-18). 올해 예약이 열린 11/9 동시 접속 1만 6천 명 넘음, 11월 주말 빠른 입장권 30분 만에 매진, 롯데백화점은 첫 주말(11/22까지) 방문객이 4만 명을 넘을 것으로 추산했어요(헤럴드경제 2026-11-19, 실제 방문객 수는 연 출처에 없음). 클룩을 통한 해외 사전 예약 약 1만 건, 전체 사전 예약의 약 20%(서울경제 2026-11-19). 더현대 서울 H빌리지는 2022년부터 지난해까지 누적 150만 명 넘음(서울경제 2026-11-07).",
  "- **Markets draw crowds:** this is the 4th year of the Lotte Jamsil Christmas Market, with 1.1 million visitors in total from 2023 to last year (Bridge Economy 2026-11-18). This year, more than 16,000 people were online at the same time when booking opened on Nov 9, November weekend fast-entry tickets sold out in 30 minutes, and Lotte Department Store estimated more than 40,000 visitors for the first weekend (to Nov 22) (Herald Business 2026-11-19; the actual number of visitors is not in the sources we opened). About 10,000 advance bookings from abroad through Klook, about 20% of all advance bookings (Seoul Economic Daily 2026-11-19). The Hyundai Seoul's H Village had more than 1.5 million visitors in total from 2022 to last year (Seoul Economic Daily 2026-11-07).",
  "- **マーケットに人が集まる:** ロッテ蚕室クリスマスマーケットは今年で4回目、2023年から昨年までの累計110万人(ブリッジ経済 2026-11-18)。今年は予約が始まった11/9に同時接続1万6千人超、11月の週末の優先入場券は30分で売り切れ、ロッテ百貨店は最初の週末(11/22まで)の来場者が4万人を超えると推計しました(ヘラルド経済 2026-11-19。実際の来場者数は確認できた出典にありません)。Klookを通じた海外からの事前予約は約1万件、事前予約全体の約20%(ソウル経済 2026-11-19)。ザ・現代ソウルのHヴィレッジは2022年から昨年までの累計150万人超(ソウル経済 2026-11-07)。",
  "- **市集人潮多:** 樂天蠶室聖誕市集今年是第 4 屆,2023 年到去年累計 110 萬人次(Bridge經濟 2026-11-18)。今年 11/9 開放預約時同時上線超過 1 萬 6 千人,11 月週末快速入場券 30 分鐘賣完,樂天百貨推估第一個週末(到 11/22)訪客會超過 4 萬人(Herald經濟 2026-11-19,實際訪客數在我們查到的出處中沒有)。透過 Klook 的海外預約約 1 萬筆,約占全部預約的 20%(首爾經濟 2026-11-19)。The Hyundai 首爾 H Village 從 2022 年到去年累計超過 150 萬人次(首爾經濟 2026-11-07)。"),
 ("- **다이소 '2026 크리스마스 마켓':** 다이소 공식 시즌 상품 페이지에 상품 카드 47장, 품번 76개, 값은 1,000·2,000·3,000·5,000원 네 가지뿐(2026-11-27 확인). 가격이 적힌 62개를 값으로 세면 1,000원 21개 · 2,000원 18개 · 3,000원 8개 · 5,000원 15개(색·모양만 다른 건 1개로 셈). 다이소몰은 11/16~20에 '다이소 득템 대전 크리스마스 마켓'으로 시즌 신상 500여 종을 모아 팔았어요(아성다이소 2026-11-16, 행사는 끝남).",
  "- **Daiso '2026 Christmas Market':** Daiso's official seasonal items page has 47 product cards and 76 item numbers, and only four prices: ₩1,000, ₩2,000, ₩3,000 and ₩5,000 (checked 2026-11-27). Counting by price the 62 that show one: ₩1,000 × 21 · ₩2,000 × 18 · ₩3,000 × 8 · ₩5,000 × 15 (items that differ only in color or shape counted once). Daiso Mall sold about 500 new seasonal items together as '다이소 득템 대전 크리스마스 마켓' (Daiso bargain fest Christmas Market) on Nov 16–20 (Asung Daiso 2026-11-16; this sale has ended).",
  "- **ダイソー「2026 クリスマスマーケット」:** ダイソー公式のシーズン商品ページに商品カード47枚、品番76個、値段は1,000・2,000・3,000・5,000ウォンの4つだけ(2026-11-27確認)。値段が書かれた62個を値段で数えると1,000ウォン21個・2,000ウォン18個・3,000ウォン8個・5,000ウォン15個(色・形だけ違うものは1個と数えた)。ダイソーモールは11/16〜20に「다이소 득템 대전 크리스마스 마켓」(ダイソーお得大会 クリスマスマーケット)としてシーズン新商品500種ほどを集めて売りました(アソンダイソー 2026-11-16、催しは終了)。",
  "- **大創「2026 聖誕市集」:** 大創官方季節商品頁有商品卡 47 張、商品編號 76 個,價格只有 1,000・2,000・3,000・5,000 韓元四種(2026-11-27 確認)。有標價的 62 個按價格算:1,000 韓元 21 個・2,000 韓元 18 個・3,000 韓元 8 個・5,000 韓元 15 個(只差顏色・造型的算 1 個)。大創商城 11/16〜20 以「다이소 득템 대전 크리스마스 마켓」(大創撿便宜大戰 聖誕市集)集合約 500 種季節新品販售(亞城大創 2026-11-16,活動已結束)。"),
 ("- **서울 굿즈가 선물로:** DDP 디자인스토어 2026년 1~10월 매출 27억 3,400만 원, 1년 전보다 41.2% 늘었어요. 방문 65만 4,797명(+4.7%), 194개 브랜드 2,806개 상품. 많이 팔린 것(순위 없이 발표): 서울 스티커 모음, 사대문·4대궁 엽서, 복 물고기 자석, 대한제국 트럼프 카드(서울디자인재단 발표, 코리아타임스 2026-11-16).",
  "- **Seoul goods as gifts:** DDP Design Store sales in Jan–Oct 2026 were ₩2,734,000,000, up 41.2% from a year before. 654,797 visitors (+4.7%), 2,806 items from 194 brands. Big sellers (announced without a ranking): Seoul sticker sets, postcards of the four main gates and four palaces, lucky fish magnets, Korean Empire playing cards (Seoul Design Foundation, Korea Times 2026-11-16).",
  "- **ソウルのグッズを贈り物に:** DDPデザインストアの2026年1〜10月の売上は27億3,400万ウォン、1年前より41.2%増えました。来場65万4,797人(+4.7%)、194ブランド2,806商品。よく売れたもの(順位なしで発表): ソウルのステッカーセット、四大門・四大宮のはがき、福の魚のマグネット、大韓帝国のトランプ(ソウルデザイン財団発表、コリアタイムズ 2026-11-16)。",
  "- **首爾周邊當禮物:** DDP 設計商店 2026 年 1〜10 月銷售額 27 億 3,400 萬韓元,比去年增加 41.2%。來客 65 萬 4,797 人(+4.7%),194 個品牌 2,806 項商品。賣得多的(公布時沒有排名):首爾貼紙組、四大門・四大宮明信片、福魚磁鐵、大韓帝國撲克牌(首爾設計財團公布,韓國時報 2026-11-16)。"),
 ("- **광화문 마켓 5년째:** 올해 주제 '시간이 멈춘 산타마을'. 광화문광장 남쪽에서 감사의 정원·세종로공원까지 넓혀요(서울시 2026-11-25; '5년째'는 VISIT SEOUL).",
  "- **Gwanghwamun Market, 5th year:** this year's theme is 'Santa village where time stopped'. It spreads from the south side of Gwanghwamun Square to the Garden of Gratitude and Sejongno Park (Seoul city 2026-11-25; '5th year' is from VISIT SEOUL).",
  "- **光化門マーケット5年目:** 今年のテーマは「時が止まったサンタ村」。光化門広場の南側から感謝の庭園・世宗路公園まで広げます(ソウル市 2026-11-25。「5年目」はVISIT SEOUL)。",
  "- **光化門市集第 5 年:** 今年主題「時間停止的聖誕老人村」。從光化門廣場南側擴大到感謝庭園・世宗路公園(首爾市 2026-11-25;「第 5 年」出自 VISIT SEOUL)。"),
 ("- **지난해 참고:** 이마트 장식·소품 매출 2025-12-01~22에 1년 전보다 +9%(서울경제 2025-12-23).",
  "- **Last year, for reference:** E-mart sales of decorations and decor items on 2025-12-01 to 22 were +9% from a year before (Seoul Economic Daily 2025-12-23).",
  "- **昨年の参考:** イーマートの飾り・小物の売上は2025-12-01〜22に1年前より+9%(ソウル経済 2025-12-23)。",
  "- **去年參考:** E-mart 裝飾・小物銷售額 2025-12-01〜22 比前一年 +9%(首爾經濟 2025-12-23)。"),
 ("- **아직 못 찾은 숫자:** 올해 크리스마스 상품 '판매 순위'(몇 위). 그래서 위 목록은 가게가 직접 앞세운 상품이고, 순위가 아니에요.",
  "- **Numbers we have not found yet:** a 'sales ranking' (No. 1, No. 2 …) of Christmas items this year. So the list above is items the stores themselves put forward, not a ranking.",
  "- **まだ見つかっていない数字:** 今年のクリスマス商品の「売上順位」(何位か)。なので上のリストはお店が自ら前面に出した商品で、順位ではありません。",
  "- **還沒找到的數字:** 今年聖誕商品的「銷售排名」(第幾名)。所以上面的清單是店家自己主打的商品,不是排名。"),
 ('다이소 7개: 품번·값</summary>', '7 Daiso items: item numbers and prices</summary>', 'ダイソー7点: 品番・値段</summary>', '大創 7 件:商品編號・價格</summary>'),
 ("다이소 공식 시즌 상품 페이지(2026-11-27 확인)에서 Nadri가 고른 7개예요. 순위가 아니에요. 품번(7자리)은 다이소 공식 페이지에 적힌 번호예요(매장 재고 조회에 쓰는 방법은 확인 못 함).",
  "7 items Nadri picked from Daiso's official seasonal items page (checked 2026-11-27). Not a ranking. The item number (7 digits) is the number on Daiso's official page (we have not checked how to use it for a store stock check).",
  "ダイソー公式のシーズン商品ページ(2026-11-27確認)からNadriが選んだ7点です。順位ではありません。品番(7桁)はダイソー公式ページに書かれた番号です(店舗の在庫照会での使い方は未確認)。",
  "這是 Nadri 從大創官方季節商品頁(2026-11-27 確認)挑的 7 件,不是排名。商品編號(7 位數)是大創官方頁面上寫的號碼(用來查門市庫存的方法未確認)。"),
 ("온라인으로 사려면: [다이소몰 크리스마스 마켓(공식 온라인몰)](https://www.daisomall.co.kr/ds/diy/C109). 이 7개가 거기 있는지, 값이 같은지는 확인 못 했어요.",
  "To buy online: [Daiso Mall Christmas Market (official online store, in Korean)](https://www.daisomall.co.kr/ds/diy/C109). We have not checked whether these 7 are there or whether the prices are the same.",
  "オンラインで買うなら: [ダイソーモール「クリスマスマーケット」(公式オンラインストア、韓国語)](https://www.daisomall.co.kr/ds/diy/C109)。この7点がそこにあるか、値段が同じかは確認していません。",
  "想在網路上買:[大創商城「聖誕市集」(官方網路商店,韓文)](https://www.daisomall.co.kr/ds/diy/C109)。這 7 件有沒有在上面、價格是否一樣,未確認。"),
 ("""| 상품 | 품번 | 값 |
|---|---|---|
| 집모양 어드벤트 캘린더(24칸) | 1081347 | 5,000원 |
| 퍼즐 어드벤트 캘린더(24칸) | 1081501 | 5,000원 |
| LED 트리 | 1081011 | 5,000원 |
| 트리 오르골 | 1081487 | 5,000원 |
| 낙하산 타는 산타 장식 | 1081836 | 5,000원 |
| 별장식 리스 | 1084209 | 2,000원 |
| 워터볼 미니 | 1081499 | 1,000원 |""",
 """| Item | Korean name (Daiso page) | Item no. | Price |
|---|---|---|---|
| House-shaped advent calendar (24 doors) | 집모양 어드벤트 캘린더(24칸) | 1081347 | ₩5,000 |
| Puzzle advent calendar (24 doors) | 퍼즐 어드벤트 캘린더(24칸) | 1081501 | ₩5,000 |
| LED tree | LED 트리 | 1081011 | ₩5,000 |
| Tree music box | 트리 오르골 | 1081487 | ₩5,000 |
| Parachuting Santa decoration | 낙하산 타는 산타 장식 | 1081836 | ₩5,000 |
| Wreath with stars | 별장식 리스 | 1084209 | ₩2,000 |
| Mini water globe | 워터볼 미니 | 1081499 | ₩1,000 |""",
 """| 商品 | 韓国語名(ダイソーのページ) | 品番 | 値段 |
|---|---|---|---|
| 家の形のアドベントカレンダー(24マス) | 집모양 어드벤트 캘린더(24칸) | 1081347 | 5,000ウォン |
| パズルのアドベントカレンダー(24マス) | 퍼즐 어드벤트 캘린더(24칸) | 1081501 | 5,000ウォン |
| LEDツリー | LED 트리 | 1081011 | 5,000ウォン |
| ツリーのオルゴール | 트리 오르골 | 1081487 | 5,000ウォン |
| パラシュートのサンタの飾り | 낙하산 타는 산타 장식 | 1081836 | 5,000ウォン |
| 星飾りのリース | 별장식 리스 | 1084209 | 2,000ウォン |
| ミニ ウォーターボール | 워터볼 미니 | 1081499 | 1,000ウォン |""",
 """| 商品 | 韓文名稱(大創頁面) | 商品編號 | 價格 |
|---|---|---|---|
| 房子造型降臨曆(24 格) | 집모양 어드벤트 캘린더(24칸) | 1081347 | 5,000 韓元 |
| 拼圖降臨曆(24 格) | 퍼즐 어드벤트 캘린더(24칸) | 1081501 | 5,000 韓元 |
| LED 聖誕樹 | LED 트리 | 1081011 | 5,000 韓元 |
| 聖誕樹音樂盒 | 트리 오르골 | 1081487 | 5,000 韓元 |
| 跳傘聖誕老人裝飾 | 낙하산 타는 산타 장식 | 1081836 | 5,000 韓元 |
| 星星裝飾花圈 | 별장식 리스 | 1084209 | 2,000 韓元 |
| 迷你水晶球 | 워터볼 미니 | 1081499 | 1,000 韓元 |"""),
 ('케이크 예약 더 보기</summary>', 'More on cake pre-orders</summary>', 'ケーキ予約をもっと見る</summary>', '蛋糕預購看更多</summary>'),
 ("""| 어디 | 값 | 예약·판매 |
|---|---|---|
| 뚜레쥬르(앱 사전예약) | 홀리데이 제품 35종 최대 30% 할인 | ~12/22 예약, 12/18~25 매장에서 찾기 |
| 이마트 안 베이커리(신세계푸드) '딸무크' | 27,980원 | 11/26부터 매장 판매 |
| 콘래드 서울 | 25,000~135,000원 | 기사에 없음 |
| 포시즌스 서울 | 78,000 · 99,000 · 150,000원 | 기사에 없음 |
| 반얀트리 클럽 앤 스파 서울 | 80,000~85,000원 | 12/1부터 예약 |
| 풀만 앰배서더 서울 이스트폴 | 89,000~120,000원 | 11/30까지였던 예약 혜택은 끝남. 판매 기간은 기사에 없음 |
| 안다즈 서울 강남 | 200,000원 | 12/27까지 |
| 르메르디앙 서울 명동 | 기사에 없음 | 12/28까지 |
| 스타벅스 홀케이크(사이렌 오더 사전예약) | 보도자료에 없음 | ~12/11 예약, 12/19~27 예약 때 고른 매장에서 찾기 |""",
 """| Where | Price | Booking / sales |
|---|---|---|
| Tous les Jours (pre-order in the app) | Up to 30% off 35 holiday items | Book by Dec 22, pick up at the store Dec 18–25 |
| Bakery inside E-mart (Shinsegae Food), 'Ttalmuk' (딸무크) | ₩27,980 | Sold in stores from Nov 26 |
| Conrad Seoul | ₩25,000–135,000 | Not in the article |
| Four Seasons Seoul | ₩78,000 · 99,000 · 150,000 | Not in the article |
| Banyan Tree Club & Spa Seoul | ₩80,000–85,000 | Booking from Dec 1 |
| Pullman Ambassador Seoul Eastpole | ₩89,000–120,000 | The booking perk that ran to Nov 30 has ended. Sales period not in the article |
| Andaz Seoul Gangnam | ₩200,000 | To Dec 27 |
| Le Méridien Seoul Myeongdong | Not in the article | To Dec 28 |
| Starbucks whole cake (pre-order with Siren Order) | Not in the press release | Book by Dec 11, pick up Dec 19–27 at the store you chose when booking |""",
 """| どこ | 値段 | 予約・販売 |
|---|---|---|
| トゥレジュール(アプリで事前予約) | ホリデー商品35種が最大30%引き | 〜12/22予約、12/18〜25に店舗で受け取り |
| イーマート内のベーカリー(新世界フード)「딸무크」(タルムク) | 27,980ウォン | 11/26から店舗で販売 |
| コンラッド・ソウル | 25,000〜135,000ウォン | 記事になし |
| フォーシーズンズ・ソウル | 78,000・99,000・150,000ウォン | 記事になし |
| バンヤンツリー・クラブ&スパ・ソウル | 80,000〜85,000ウォン | 12/1から予約 |
| プルマン・アンバサダー・ソウル・イーストポール | 89,000〜120,000ウォン | 11/30までだった予約特典は終了。販売期間は記事になし |
| アンダーズ・ソウル江南 | 200,000ウォン | 12/27まで |
| ル・メリディアン・ソウル明洞 | 記事になし | 12/28まで |
| スターバックスのホールケーキ(サイレンオーダーで事前予約) | 報道資料になし | 〜12/11予約、12/19〜27に予約時に選んだ店舗で受け取り |""",
 """| 哪裡 | 價格 | 預約・販售 |
|---|---|---|
| 多樂之日(App 預購) | 35 款節日商品最高 30% 折扣 | 〜12/22 預約,12/18〜25 到門市取 |
| E-mart 內的烘焙坊(新世界 Food)「딸무크」 | 27,980 韓元 | 11/26 起門市販售 |
| 首爾康萊德 | 25,000〜135,000 韓元 | 報導中沒有 |
| 首爾四季 | 78,000・99,000・150,000 韓元 | 報導中沒有 |
| 首爾悅榕莊俱樂部 | 80,000〜85,000 韓元 | 12/1 起預約 |
| 首爾東極鉑爾曼大使酒店 | 89,000〜120,000 韓元 | 到 11/30 為止的預約優惠已結束。販售期間報導中沒有 |
| 首爾江南安達仕 | 200,000 韓元 | 到 12/27 |
| 首爾明洞艾美 | 報導中沒有 | 到 12/28 |
| 星巴克整模蛋糕(用 Siren Order 預購) | 新聞稿中沒有 | 〜12/11 預約,12/19〜27 到預約時選的門市取 |"""),
 ("출처: 호텔은 코리아헤럴드 2026-11-21(가격은 기사에 적힌 그대로), 뚜레쥬르는 CJ푸드빌 보도자료 2026-11-11, 딸무크는 뉴스투데이 2026-11-26(지난해 크리스마스 직전 10일 하루 평균 약 1000개 팔림). 뚜레쥬르는 뚜레쥬르 앱에서 사전예약(CJ푸드빌 보도자료). 스타벅스는 사이렌 오더로 사전예약(스타벅스 보도자료 2026-11-16, 신세계그룹 뉴스룸). 호텔 케이크를 어디서·어떻게 예약하는지는 기사에 없어 확인 못 했어요.",
  "Sources: hotels from Korea Herald 2026-11-21 (prices as written in the article); Tous les Jours from a CJ Foodville press release 2026-11-11; Ttalmuk from News2Day 2026-11-26 (last year, about 1000 sold a day on average in the 10 days before Christmas). Tous les Jours pre-orders are made in the Tous les Jours app (CJ Foodville press release). Starbucks pre-orders are made with Siren Order (Starbucks press release 2026-11-16, Shinsegae Group newsroom). Where and how to book the hotel cakes is not in the article, so we have not checked it.",
  "出典: ホテルはコリアヘラルド 2026-11-21(値段は記事の表記どおり)、トゥレジュールはCJフードビルの報道資料 2026-11-11、タルムクはニューストゥデイ 2026-11-26(昨年はクリスマス直前の10日間に1日平均約1000個売れた)。トゥレジュールはトゥレジュールアプリで事前予約(CJフードビルの報道資料)。スターバックスはサイレンオーダーで事前予約(スターバックスの報道資料 2026-11-16、新世界グループ ニュースルーム)。ホテルのケーキをどこで・どう予約するかは記事になく、確認できていません。",
  "出處:飯店來自韓國先驅報 2026-11-21(價格照報導寫的),多樂之日來自 CJ Foodville 新聞稿 2026-11-11,딸무크來自 News2Day 2026-11-26(去年聖誕節前 10 天平均一天約賣 1000 個)。多樂之日在多樂之日 App 預購(CJ Foodville 新聞稿)。星巴克用 Siren Order 預購(星巴克新聞稿 2026-11-16,新世界集團新聞室)。飯店蛋糕在哪裡・怎麼預約,報導中沒有,所以未確認。"),
 ("**지난해 많이 보낸 선물:** 2025년 크리스마스 이브~당일, 기업용 모바일 상품권 서비스 '기프티쇼 비즈'에서 가장 많이 팔린 건 파리바게뜨 크리스마스 케이크. 판매금액의 약 20%, 평소 1위 스타벅스보다 발송량 20% 이상 많았어요(KT알파 발표, 이데일리 2026-01-14).",
  "**Last year's most-sent gift:** from Christmas Eve to Christmas Day 2025, the best seller on 'Giftishow Biz', a mobile gift voucher service for companies, was the Paris Baguette Christmas cake: about 20% of sales, and more than 20% more sent than Starbucks, usually No. 1 (KT Alpha, Edaily 2026-01-14).",
  "**昨年いちばん贈られたギフト:** 2025年のクリスマスイブ〜当日、企業向けモバイルギフト券サービス「ギフティショー・ビズ」でいちばん売れたのはパリバゲットのクリスマスケーキ。販売金額の約20%、ふだん1位のスターバックスより送られた数が20%以上多かった(KTアルファ発表、イーデイリー 2026-01-14)。",
  "**去年送最多的禮物:** 2025 年聖誕夜到聖誕節當天,企業用行動禮券服務「Giftishow Biz」賣最多的是巴黎貝甜聖誕蛋糕。約占銷售額 20%,寄送量比平常第 1 名的星巴克多 20% 以上(KT Alpha 公布,Edaily 2026-01-14)。"),
 ('선물: 서울 굿즈·캐릭터·과자 더 보기</summary>', 'Gifts: Seoul goods, characters, snacks — more</summary>', 'ギフト: ソウルのグッズ・キャラクター・お菓子をもっと見る</summary>', '禮物:首爾周邊・角色・零食看更多</summary>'),
 ("**DDP 디자인스토어 크리스마스 선물 기획전 ~12/25:** 서울 테마 굿즈, 서울역사박물관과 만든 신상 약 30종, 수제 슈톨렌 2종(코리아타임스 2026-11-16).",
  "**DDP Design Store Christmas gift sale, to Dec 25:** Seoul-themed goods, about 30 new items made with the Seoul Museum of History, 2 kinds of handmade stollen (Korea Times 2026-11-16).",
  "**DDPデザインストア クリスマスギフト企画展 〜12/25:** ソウルがテーマのグッズ、ソウル歴史博物館と作った新商品約30種、手作りシュトーレン2種(コリアタイムズ 2026-11-16)。",
  "**DDP 設計商店聖誕禮物企劃展 〜12/25:** 首爾主題周邊、和首爾歷史博物館合作的新品約 30 種、手工史多倫 2 種(韓國時報 2026-11-16)。"),
 ("**어디서:** DDP 안 매장 3곳. 온라인은 네이버 스마트스토어·카카오톡 선물하기·오늘의집(같은 기사, 상품마다 올라가 있는지는 확인 못 함).",
  "**Where:** 3 shops inside DDP. Online: Naver Smart Store, KakaoTalk Gifts and Ohouse (오늘의집) (same article; we have not checked whether each item is listed there).",
  "**どこで:** DDP内の売り場3か所。オンラインはネイバー スマートストア・カカオトーク ギフト・オヌレチプ(오늘의집)(同じ記事。商品ごとに載っているかは未確認)。",
  "**在哪裡:** DDP 內 3 家門市。網路是 Naver Smart Store・KakaoTalk 送禮・今日之家(오늘의집)(同一篇報導,每項商品是否都有上架未確認)。"),
 ("**캐릭터 굿즈:** 롯데홈쇼핑 벨리곰 크리스마스 굿즈 20종(인형·아크릴 키링·파우치)을 11/13부터 다이소 직영 매장에서. 스타벅스는 11/19~12/31 헬로키티 협업 굿즈 22종(머그·텀블러·토트백 등)을 두 번에 나눠 내놓아요(세계일보 2026-11-23): 11/19에 10종, 12/2에 12종(머그·토트백 등). 전국 매장·스타벅스 앱·온라인 스토어에서(스타벅스 보도자료 2026-11-16).",
  "**Character goods:** 20 Lotte Home Shopping Bellygom Christmas goods (plush dolls, acrylic key rings, pouches) at Daiso's company-run stores from Nov 13. Starbucks brings out 22 Hello Kitty collaboration goods (mugs, tumblers, tote bags and more) in two drops, Nov 19 – Dec 31 (Segye Ilbo 2026-11-23): 10 items on Nov 19 and 12 on Dec 2 (mugs, tote bags and more). In stores nationwide, the Starbucks app and the online store (Starbucks press release 2026-11-16).",
  "**キャラクターグッズ:** ロッテホームショッピングのベリーゴム クリスマスグッズ20種(ぬいぐるみ・アクリルキーホルダー・ポーチ)を11/13からダイソー直営店で。スターバックスは11/19〜12/31にハローキティとのコラボグッズ22種(マグ・タンブラー・トートバッグなど)を2回に分けて出します(世界日報 2026-11-23): 11/19に10種、12/2に12種(マグ・トートバッグなど)。全国の店舗・スターバックスアプリ・オンラインストアで(スターバックスの報道資料 2026-11-16)。",
  "**角色周邊:** 樂天購物台 Bellygom 聖誕周邊 20 種(玩偶・壓克力鑰匙圈・小包)11/13 起在大創直營門市販售。星巴克 11/19〜12/31 分兩次推出 Hello Kitty 聯名周邊 22 種(馬克杯・隨行杯・托特包等)(世界日報 2026-11-23):11/19 推出 10 種,12/2 推出 12 種(馬克杯・托特包等)。在全國門市・星巴克 App・線上商店販售(星巴克新聞稿 2026-11-16)。"),
 ("**먹는 어드벤트 캘린더:** 해태제과는 12/10~24 하루 한 칸(15칸)에 과자를 담은 캘린더(세계일보 2026-11-16). 오리온은 어드벤트 캘린더를 포함한 크리스마스 한정 과자 세트 8종, 그중 '산타마을 어드벤트 캘린더'는 14일 동안 하나씩(아시아경제 2026-11-24).",
  "**Advent calendars you can eat:** Haitai's calendar holds snacks, one door a day Dec 10–24 (15 doors) (Segye Ilbo 2026-11-16). Orion has 8 limited Christmas snack sets including an advent calendar; its 'Santa Village Advent Calendar' is one a day for 14 days (Asia Business Daily 2026-11-24).",
  "**食べるアドベントカレンダー:** ヘテ製菓は12/10〜24に1日1マス(15マス)にお菓子を入れたカレンダー(世界日報 2026-11-16)。オリオンはアドベントカレンダーを含むクリスマス限定のお菓子セット8種、そのうち「サンタ村アドベントカレンダー」は14日間1つずつ(アジア経済 2026-11-24)。",
  "**能吃的降臨曆:** 海太製果 12/10〜24 每天一格(15 格)裝零食的日曆(世界日報 2026-11-16)。好麗友有含降臨曆在內的聖誕限定零食組 8 種,其中「聖誕老人村降臨曆」是 14 天每天一個(亞洲經濟 2026-11-24)。"),
 ("**구경만 해도:** 코엑스 별마당도서관은 조선 '일월오봉도'를 본뜬 트리를 1/31까지 세워 두고, 12/30까지 매주 수요일 민화 오너먼트 만들기, 12/31까지 책갈피·키링 한정 굿즈를 팔아요(코리아타임스 2026-11-16).",
  "**Just to look:** COEX Starfield Library has a tree modeled on the Joseon painting 'Irworobongdo' (Sun, Moon and Five Peaks) until Jan 31, folk-painting (minhwa) ornament making every Wednesday until Dec 30, and sells limited bookmarks and key rings until Dec 31 (Korea Times 2026-11-16).",
  "**見るだけでも:** COEXのピョルマダン図書館は朝鮮の「日月五峰図」をかたどったツリーを1/31まで置き、12/30まで毎週水曜日に民画のオーナメントづくり、12/31までしおり・キーホルダーの限定グッズを売ります(コリアタイムズ 2026-11-16)。",
  "**光是逛逛也好:** COEX 星空圖書館到 1/31 擺放仿朝鮮「日月五峰圖」的聖誕樹,到 12/30 每週三有民畫吊飾製作,到 12/31 販售書籤・鑰匙圈限定周邊(韓國時報 2026-11-16)。"),
 ('사지 않아도 볼 것</summary>', 'Things to see without buying</summary>', '買わなくても見られるもの</summary>', '不買也能看的</summary>'),
 ("- **신세계백화점 명동 미디어 파사드:** 1/31까지 매일 17:00~24:00(코리아헤럴드 2026-11-08).",
  "- **Shinsegae Department Store Myeongdong media facade:** every day 17:00–24:00 until Jan 31 (Korea Herald 2026-11-08).",
  "- **新世界百貨店 明洞のメディアファサード:** 1/31まで毎日17:00〜24:00(コリアヘラルド 2026-11-08)。",
  "- **新世界百貨明洞媒體立面:** 到 1/31 每天 17:00〜24:00(韓國先驅報 2026-11-08)。"),
 ("- **갤러리아 압구정:** 로로피아나와 만든 트리 12/31까지(같은 기사).",
  "- **Galleria Apgujeong:** a tree made with Loro Piana, until Dec 31 (same article).",
  "- **ギャラリア狎鴎亭:** ロロ・ピアーナと作ったツリー、12/31まで(同じ記事)。",
  "- **Galleria 狎鷗亭:** 和 Loro Piana 合作的聖誕樹,到 12/31(同一篇報導)。"),
 ("- **더현대 서울 H빌리지:** 11/10~12/31, 5층 사운즈 포레스트. 1980~90년대 뉴욕 거리 모양, 최대 10m 건물 13동(세계일보 2026-11-09, 서울경제 2026-11-07). 예약제(네이버 예약) + 현장 대기(테크M 2026-11-19). 해외 방문객은 예약 없이 입장 가능(코리아헤럴드 2026-11-08), 해외 방문객용 예약·현장 대기 창구가 따로 있어요(서울경제 2026-11-07).",
  "- **The Hyundai Seoul H Village:** Nov 10 – Dec 31, Sounds Forest on 5F. Shaped like a New York street of the 1980s–90s, 13 buildings up to 10 m tall (Segye Ilbo 2026-11-09, Seoul Economic Daily 2026-11-07). Booking (Naver booking) plus an on-site waiting list (TechM 2026-11-19). Visitors from abroad can enter without booking (Korea Herald 2026-11-08), and there are separate booking and on-site waiting desks for visitors from abroad (Seoul Economic Daily 2026-11-07).",
  "- **ザ・現代ソウル Hヴィレッジ:** 11/10〜12/31、5階サウンズフォレスト。1980〜90年代のニューヨークの通りの形、最大10mの建物13棟(世界日報 2026-11-09、ソウル経済 2026-11-07)。予約制(ネイバー予約)+現地での順番待ち(テックM 2026-11-19)。海外からの訪問者は予約なしで入場可(コリアヘラルド 2026-11-08)、海外からの訪問者用の予約・現地順番待ちの窓口が別にあります(ソウル経済 2026-11-07)。",
  "- **The Hyundai 首爾 H Village:** 11/10〜12/31,5 樓 Sounds Forest。1980〜90 年代紐約街道的樣子,最高 10 公尺的建築 13 棟(世界日報 2026-11-09,首爾經濟 2026-11-07)。預約制(Naver 預約)+現場候位(TechM 2026-11-19)。海外旅客不用預約也能入場(韓國先驅報 2026-11-08),另有海外旅客專用的預約・現場候位窗口(首爾經濟 2026-11-07)。"),
 ("- **서울광장 대형 트리(대한민국 성탄축제):** 11/16~12/31, 서울광장·덕수궁·정동길 일대. 해가 진 뒤 불이 켜진 트리를 보라고 안내해요. 1·2호선 시청역 5번 출구 89m(VISIT SEOUL).",
  "- **Big tree at Seoul Plaza (Korea Christmas Festival):** Nov 16 – Dec 31, around Seoul Plaza, Deoksugung Palace and Jeongdong-gil. The guide suggests seeing the tree after sunset, when it is lit. City Hall Station (Lines 1 and 2), Exit 5, 89 m (VISIT SEOUL).",
  "- **ソウル広場の大きなツリー(大韓民国クリスマス祭り):** 11/16〜12/31、ソウル広場・徳寿宮・貞洞キル一帯。日が暮れて明かりがついたツリーを見るよう案内しています。1・2号線 市庁駅 5番出口 89m(VISIT SEOUL)。",
  "- **首爾廣場大型聖誕樹(大韓民國聖誕慶典):** 11/16〜12/31,首爾廣場・德壽宮・貞洞路一帶。官方建議天黑後來看點燈的聖誕樹。1・2 號線市廳站 5 號出口 89 公尺(VISIT SEOUL)。"),
 ("- **강남 미디어 윈터 페스타:** 12/3~12/27 매일 12:00~22:00, 삼성역 무역센터(World Trade Center Seoul) 주변 광장. 대형 미디어아트 하루 14회, 입장 무료(푸드트럭은 따로 계산). 2호선 삼성역 5번 출구(VISIT SEOUL).",
  "- **Gangnam Media Winter Festa:** Dec 3 – Dec 27, every day 12:00–22:00, on the plaza around World Trade Center Seoul at Samseong Station. Large media art shows 14 times a day, free entry (food trucks paid separately). Samseong Station (Line 2), Exit 5 (VISIT SEOUL).",
  "- **江南メディア ウィンターフェスタ:** 12/3〜12/27 毎日12:00〜22:00、三成駅の貿易センター(World Trade Center Seoul)周辺の広場。大型メディアアートを1日14回、入場無料(フードトラックは別料金)。2号線 三成駅 5番出口(VISIT SEOUL)。",
  "- **江南媒體冬季慶典:** 12/3〜12/27 每天 12:00〜22:00,三成站貿易中心(World Trade Center Seoul)周邊廣場。大型媒體藝術一天 14 場,免費入場(餐車另外付費)。2 號線三成站 5 號出口(VISIT SEOUL)。"),
 ("- **서울윈터페스티벌 12/11~1/31:** 광화문 마켓·서울라이트 광화문·서울빛초롱축제·서울광장 스케이트장·서울라이트 DDP 5곳 중 3곳에서 스탬프를 모으면 근처 가게에서 쓰는 바우처. 종로구·중구 밤(17~24시) 서울사랑상품권 5% 페이백은 '계획'(서울시 2026-11-25).",
  "- **Seoul Winter Festival, Dec 11 – Jan 31:** collect stamps at 3 of 5 places (Gwanghwamun Market, Seoul Light Gwanghwamun, Seoul Lantern Festival, Seoul Plaza skating rink, Seoul Light DDP) to get a voucher to use at nearby shops. A 5% cashback in Seoul Love Gift Certificates at night (17:00–24:00) in Jongno-gu and Jung-gu is a 'plan' (Seoul city 2026-11-25).",
  "- **ソウルウィンターフェスティバル 12/11〜1/31:** 光化門マーケット・ソウルライト光化門・ソウル提灯祭り・ソウル広場スケート場・ソウルライトDDPの5か所のうち3か所でスタンプを集めると、近くのお店で使えるバウチャー(利用券)。鍾路区・中区の夜(17〜24時)のソウル愛商品券5%キャッシュバックは「計画」(ソウル市 2026-11-25)。",
  "- **首爾冬季慶典 12/11〜1/31:** 在光化門市集・首爾之光光化門・首爾燈籠節・首爾廣場溜冰場・首爾之光 DDP 這 5 處中的 3 處集章,可拿到在附近店家使用的消費券。鍾路區・中區夜間(17〜24 點)首爾愛商品券 5% 回饋是「計畫」(首爾市 2026-11-25)。"),
 ('<i class="ic ic-info" aria-hidden="true"></i>출처</summary>', '<i class="ic ic-info" aria-hidden="true"></i>Sources</summary>',
  '<i class="ic ic-info" aria-hidden="true"></i>出典</summary>', '<i class="ic ic-info" aria-hidden="true"></i>出處</summary>'),
 ("매장에서 찾는 법(층·가격표·계산): [한국 다이소 쓰는 법](/ko/daiso/).",
  "Finding things in the store (floors, price tags, paying): [Using Daiso in Korea](/daiso/).",
  "店での探し方(階・値札・会計): [韓国ダイソーの使い方](/ja/daiso/)。",
  "在門市怎麼找(樓層・價格標・結帳):[韓國大創怎麼逛](/zh-tw/daiso/)。"),
 ("- **서울의 겨울:** 옷차림·눈·연말연시는 [서울의 겨울](/ko/winter/), 올겨울 옷 트렌드는 [올겨울 경량 패딩](/ko/winter-light-puffer/).",
  "- **Seoul in winter:** what to wear, snow and New Year's Eve: [Seoul in winter](/winter/); this winter's clothing trend: [Lightweight puffers this winter](/winter-light-puffer/).",
  "- **冬のソウル:** 服装・雪・年末年始は[冬のソウル旅行](/ja/winter/)、この冬の服のトレンドは[この冬の軽量ダウン](/ja/winter-light-puffer/)。",
  "- **首爾的冬天:** 穿著・下雪・跨年看[首爾的冬天](/zh-tw/winter/),今年冬天的服裝趨勢看[今年冬天的輕羽絨](/zh-tw/winter-light-puffer/)。"),
]

SEG = {  # text between links in the sources paragraph
 "2026-12-01 다시 확인(15:14~ KST): VISIT SEOUL ": ("Rechecked 2026-12-01 (from 15:14 KST): VISIT SEOUL ", "2026-12-01再確認(15:14〜 KST): VISIT SEOUL ", "2026-12-01 再次確認(15:14〜 KST):VISIT SEOUL "),
 "; 서울문화포털 ": ("; Seoul Culture Portal ", "、ソウル文化ポータル ", ";首爾文化入口網 "),
 "; 신세계그룹 뉴스룸 ": ("; Shinsegae Group newsroom ", "、新世界グループ ニュースルーム ", ";新世界集團新聞室 "),
 ". 2026-11-27 확인(00:00~01:40 KST): 아성다이소 ": (". Checked 2026-11-27 (00:00–01:40 KST): Asung Daiso ", "。2026-11-27確認(00:00〜01:40 KST): アソンダイソー ", "。2026-11-27 確認(00:00〜01:40 KST):亞城大創 "),
 "; ": ("; ", "、", ";"),
 "(공식 온라인몰 메뉴 이름만 확인, 2026-12-01. 그 안의 상품·값·순위는 확인 못 해 싣지 않음); 코리아헤럴드 ":
   (" (official online store; only the menu name was checked, 2026-12-01. We could not check the items, prices or rankings in it, so none are shown here); Korea Herald ",
    "(公式オンラインストア。メニュー名だけ確認、2026-12-01。中の商品・値段・順位は確認できず載せていません)、コリアヘラルド ",
    "(官方網路商店,只確認了選單名稱,2026-12-01。裡面的商品・價格・排名未能確認,所以沒有刊登);韓國先驅報 "),
 "; 코리아타임스 ": ("; Korea Times ", "、コリアタイムズ ", ";韓國時報 "),
 "; 서울시 ": ("; Seoul city ", "、ソウル市 ", ";首爾市 "),
 "; VISIT SEOUL ": ("; VISIT SEOUL ", "、VISIT SEOUL ", ";VISIT SEOUL "),
 "; CJ푸드빌 ": ("; CJ Foodville ", "、CJフードビル ", ";CJ Foodville "),
 "; 브릿지경제 ": ("; Bridge Economy ", "、ブリッジ経済 ", ";Bridge經濟 "),
 "; 뉴스투데이 ": ("; News2Day ", "、ニューストゥデイ ", ";News2Day "),
 "; 테크M ": ("; TechM ", "、テックM ", ";TechM "),
 "; 헤럴드경제 ": ("; Herald Business ", "、ヘラルド経済 ", ";Herald經濟 "),
 "; 서울경제 ": ("; Seoul Economic Daily ", "、ソウル経済 ", ";首爾經濟 "),
 "; 세계일보 ": ("; Segye Ilbo ", "、世界日報 ", ";世界日報 "),
 "; 아시아경제 ": ("; Asia Business Daily ", "、アジア経済 ", ";亞洲經濟 "),
 "; 아주경제 ": ("; Aju Business Daily ", "、亜州経済 ", ";亞洲日報 "),
 "; 이데일리 ": ("; Edaily ", "、イーデイリー ", ";Edaily "),
 "; 인천국제공항 ": ("; Incheon Airport ", "、仁川国際空港 ", ";仁川國際機場 "),
 "; 위키백과 ": ("; Wikipedia ", "、ウィキペディア ", ";維基百科 "),
 "·": (" · ", "・", "・"),
 ". 제휴 링크 없음.": (". No affiliate links.", "。アフィリエイトリンクなし。", "。沒有聯盟行銷連結。"),
}
ANC = {
 "대한민국 성탄축제": ("Korea Christmas Festival", "大韓民国クリスマス祭り", "大韓民國聖誕慶典"),
 "강남 미디어 윈터 페스타": ("Gangnam Media Winter Festa", "江南メディア ウィンターフェスタ", "江南媒體冬季慶典"),
 "롯데월드몰": ("Lotte World Mall", "ロッテワールドモール", "樂天世界購物城"),
 "뚝섬한강공원": ("Ttukseom Hangang Park", "トゥクソム漢江公園", "纛島漢江公園"),
 "2026 로맨틱한강 크리스마스 마켓": ("2026 Romantic Hangang Christmas Market", "2026 ロマンチック漢江クリスマスマーケット", "2026 浪漫漢江聖誕市集"),
 "신세계 홀리데이 마켓 2026-11-05": ("Shinsegae Holiday Market 2026-11-05", "新世界ホリデーマーケット 2026-11-05", "新世界 Holiday Market 2026-11-05"),
 "스타벅스 헬로키티 2026-11-16": ("Starbucks Hello Kitty 2026-11-16", "スターバックス ハローキティ 2026-11-16", "星巴克 Hello Kitty 2026-11-16"),
 "스타벅스 홀케이크 2026-11-16": ("Starbucks whole cakes 2026-11-16", "スターバックス ホールケーキ 2026-11-16", "星巴克整模蛋糕 2026-11-16"),
 "2026 크리스마스 마켓(시즌 상품)": ("2026 Christmas Market (seasonal items)", "2026 クリスマスマーケット(シーズン商品)", "2026 聖誕市集(季節商品)"),
 "다이소소식 2026-11-16": ("Daiso News 2026-11-16", "ダイソーニュース 2026-11-16", "大創消息 2026-11-16"),
 "다이소몰 크리스마스 마켓": ("Daiso Mall Christmas Market", "ダイソーモール「クリスマスマーケット」", "大創商城「聖誕市集」"),
 "2026-11-08": ("2026-11-08",) * 3, "2026-11-21": ("2026-11-21",) * 3,
 "DDP 2026-11-16": ("DDP 2026-11-16",) * 3,
 "별마당도서관 2026-11-16": ("Starfield Library 2026-11-16", "ピョルマダン図書館 2026-11-16", "星空圖書館 2026-11-16"),
 "세종문화회관 2026-11-17": ("Sejong Center 2026-11-17", "世宗文化会館 2026-11-17", "世宗文化會館 2026-11-17"),
 "남대문 2026-11-18": ("Namdaemun 2026-11-18", "南大門 2026-11-18", "南大門 2026-11-18"),
 "서울윈터페스티벌 2026-11-25": ("Seoul Winter Festival 2026-11-25", "ソウルウィンターフェスティバル 2026-11-25", "首爾冬季慶典 2026-11-25"),
 "2026 광화문 마켓": ("2026 Gwanghwamun Market", "2026 光化門マーケット", "2026 光化門市集"),
 "남대문시장": ("Namdaemun Market", "南大門市場", "南大門市場"),
 "세종문화회관": ("Sejong Center", "世宗文化会館", "世宗文化會館"),
 "뚜레쥬르 2026-11-11": ("Tous les Jours 2026-11-11", "トゥレジュール 2026-11-11", "多樂之日 2026-11-11"),
 "이마트 2026-11-26": ("E-mart 2026-11-26", "イーマート 2026-11-26", "E-mart 2026-11-26"),
 "까사미아 2026-11-23": ("Casamia 2026-11-23", "カサミア 2026-11-23", "Casamia 2026-11-23"),
 "11번가 2026-11-25": ("11st 2026-11-25", "11番街 2026-11-25", "11街 2026-11-25"),
 "유통가 크리스마스 2026-11-18": ("Retailers' Christmas 2026-11-18", "流通業界のクリスマス 2026-11-18", "零售業聖誕 2026-11-18"),
 "이마트·11번가·신세계푸드 2026-11-26": ("E-mart, 11st, Shinsegae Food 2026-11-26", "イーマート・11番街・新世界フード 2026-11-26", "E-mart・11街・新世界 Food 2026-11-26"),
 "다이소몰 2026-11-16": ("Daiso Mall 2026-11-16", "ダイソーモール 2026-11-16", "大創商城 2026-11-16"),
 "유통가 기획전 2026-11-26": ("Retail sales 2026-11-26", "流通業界の企画展 2026-11-26", "零售業企劃展 2026-11-26"),
 "백화점 3사 2026-11-19": ("3 department stores 2026-11-19", "百貨店3社 2026-11-19", "3 家百貨公司 2026-11-19"),
 "롯데 잠실 2026-11-19": ("Lotte Jamsil 2026-11-19", "ロッテ蚕室 2026-11-19", "樂天蠶室 2026-11-19"),
 "백화점 3사 2026-11-07": ("3 department stores 2026-11-07", "百貨店3社 2026-11-07", "3 家百貨公司 2026-11-07"),
 "지난해 케이크 2025-12-23": ("Last year's cakes 2025-12-23", "昨年のケーキ 2025-12-23", "去年的蛋糕 2025-12-23"),
 "더현대 2026-11-09": ("The Hyundai 2026-11-09", "ザ・現代 2026-11-09", "The Hyundai 2026-11-09"),
 "다이소·해태 2026-11-16": ("Daiso, Haitai 2026-11-16", "ダイソー・ヘテ 2026-11-16", "大創・海太 2026-11-16"),
 "캐릭터 2026-11-23": ("Characters 2026-11-23", "キャラクター 2026-11-23", "角色 2026-11-23"),
 "과자 2026-11-24": ("Snacks 2026-11-24", "お菓子 2026-11-24", "零食 2026-11-24"),
 "기프티쇼 2026-01-14": ("Giftishow 2026-01-14", "ギフティショー 2026-01-14", "Giftishow 2026-01-14"),
 "제한물품": ("Restricted items", "制限物品", "限制物品"),
}
for w in ["Advent calendar", "Christmas market", "Garland", "Music box", "Snow globe", "Wreath"]:
    ANC[w] = (w,) * 3

HANGUL = re.compile(r"[가-힣]")


def sources(p, i):
    parts = re.split(r"(<a [^>]*>.*?</a>)", p)
    out = []
    for k, x in enumerate(parts):
        if k % 2:
            m = re.match(r"(<a [^>]*>)(.*?)(</a>)", x)
            out.append(m.group(1) + ANC[m.group(2)][i] + m.group(3))
        elif x:
            out.append(SEG[x][i])
    return "".join(out)


for i, lang in enumerate(L):
    s = KO
    f = FRONT[lang]
    s = re.sub(r"^title: .*$", "title: " + f["title"], s, count=1, flags=re.M)
    s = re.sub(r"^description: .*$", "description: " + f["description"], s, count=1, flags=re.M)
    s = re.sub(r"^lede: .*$", "lede: " + f["lede"], s, count=1, flags=re.M)
    s = re.sub(r"^verified_note: .*$", "verified_note: " + f["verified_note"], s, count=1, flags=re.M)
    for row in R:
        ko, tr = row[0], row[1 + i]
        n = s.count(ko)
        if n != 1:
            raise SystemExit(f"[{lang}] found {n}x: {ko[:70]}")
        s = s.replace(ko, tr)
    m = re.search(r'<p class="sources">(.*?)</p>', s)
    s = s[:m.start(1)] + sources(m.group(1), i) + s[m.end(1):]
    # Hangul left only inside lang="ko" spans, title attributes, quoted search terms / names kept on purpose
    chk = re.sub(r'<small[^>]*lang="ko"[^>]*>.*?</small>', "", s)
    chk = re.sub(r'title="[^"]*"', "", chk)
    left = sorted(set(re.findall(r"[^\s|<>]*[가-힣][^\s|<>]*", chk)))
    (ROOT / f"content/{lang}/christmas.md").write_text(s, encoding="utf-8")
    print(lang, "Hangul kept:", " ".join(left))
