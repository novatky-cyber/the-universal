# R3 economy-tech-society（戦後の成長・技術・社会）調査報告

- サイクル：0006／教材 L0006「20世紀と現代」
- 担当：R3（主張ID 接頭辞 R3-）
- 調査日：2026-12-06（日本時間）
- 問い：20世紀後半の豊かさと技術は、どんな条件で、誰に、どれほど広がったのか。
- 方針：WebSearch／WebFetch で実際に開いたページだけを出典にした。検索結果の書誌だけを確かめ本文を読めなかったものは「書誌のみ」と書いた。記憶だけによる部分には【未確認】を付けた。既存の資料IDがあるものはそれを使った。引用は英語15語未満・日本語40字未満。
- 支持の程度の目安：**主流**／**有力**（主要な立場の一つ）／**少数**／**判定不能**。

---

## 0. 先に結論（教材の骨組みへの提案）

1. **「黄金時代」は本当にあったが、世界一律ではない**。世界の一人あたりGDPは1950〜73年に年3%近く伸び、その後は半分以下に落ちた（R3-01）。ただし同じ時期でもアフリカ・中南米は工業国より遅く、1973年以降はアジアだけが加速した（R3-02）。
2. **日本の高度成長は「占領改革＋復興＋技術導入＋安いエネルギー」の重なりで説明され、どれか一つに絞れない**。通産省の役割は論争中（R3-10）。戦前からの蓄積を見落とさない（R3-11）。
3. **1970年代は三つの転換が重なった**：通貨（1971・73年）、エネルギー（1973・79年）、経済思想（ケインズ型から新自由主義へ）（R3-16〜R3-20）。
4. **極度の貧困の削減は20世紀後半〜21世紀の最大の変化の一つだが、数字は貧困線の定義で大きく動く**。$2.15（2017年PPP）と $3.00（2021年PPP）を混ぜない（R3-23〜R3-26）。
5. **グローバル化は二度目である**。19世紀末に第一波があり、戦間期に崩れた（R3-27・R3-28）。「勝者と敗者」を示すエレファント・カーブは強い批判を受けている（R3-29・R3-30）。
6. **大加速と人新世**：1950年以降の急変は地球システム科学で強く支持されるが、正式な地質年代としての「人新世」は2024年に否決された（R3-31・R3-32）。
7. **デジタル革命は「1970〜2000年代」より長い**。トランジスタ（1947）からスマートフォン（2007〜）まで60年かけて重なった層であり、いまも約2割強の人がオフラインにいる（R3-35〜R3-40）。

---

## A. 戦後の「黄金時代」（1950〜73年頃）

## 主張 R3-01
- 内容：マディソン（Angus Maddison）は、1950〜73年を「比類のない繁栄の黄金時代（golden age）」と呼んだ。この期間に世界の一人あたりGDPは年3%近く伸びた（25年ごとに倍になる速さ）。1973年以降の一人あたりの伸びは、その半分にも届かなかった。長期では、世界の一人あたりGDPの伸びは0〜1000年がほぼ0%、1000〜1820年が年0.05%、1820〜1998年が年1.21%で、黄金時代は人類史上で最も速い時期だった。
- ラベル：事実（推計値）
- 確信度：high
- 出典：src.maddison2001-oecd｜The World Economy: A Millennial Perspective（Development Centre Studies。2006年の合本版で確認、第1章 表1-2 と第3章）｜Angus Maddison｜OECD｜2001（2006年合本）｜https://www.stat.berkeley.edu/~aldous/157/Papers/world_economy.pdf （本文の写し。OECDの書誌：https://www.oecd.org/development/the-world-economy_9789264104143-en ）
- 関連ノード：新規候補 evt.golden-age（戦後の高度成長「黄金時代」、level: event、親: thm.economy）または evt.japan-postwar の補足。thm.economy
- 補足：数値は1990年国際ドル（ゲアリー＝ケイミス法の購買力平価）による推計で、古い時代ほど不確か。マディソン・プロジェクトの2023年版（src.maddison2023-rug、src.bolt-vanzanden2025、src.owid-maddison2023）では基準と国の数が変わっているため、教材で細かい年率を引用するなら2023年版の数値で計算し直すこと。期間別の表（表3-1a 相当）は本文が長く、今回は該当箇所を読み切れなかった。「3%近く」は本文の文言で確認した。

## 主張 R3-02
- 内容：黄金時代の成長は地域で大きく違った。マディソン（1993）の推計を引くオーストラリア準備銀行の論文によれば、一人あたりGDPの年平均成長率は、1951〜73年に工業国3.5%・アジア3.5%・中南米2.3%・アフリカ2.0%だった。1974〜89年には工業国2.1%・アジア5.2%・中南米0.6%・アフリカ0.0%となり、アジアだけが加速した。
- ラベル：事実（推計値）
- 確信度：medium
- 出典：src.rba-rdp9507｜Macroeconomic Policies and Growth, 2. An Overview of Long-run Growth Trends（RDP 9507, Table 1, Source: Maddison 1993）｜Reserve Bank of Australia｜1995｜https://www.rba.gov.au/publications/rdp/1995/9507/overview-of-long-rim-growth-trends.html
- 関連ノード：evt.golden-age（新規候補）、thm.economy
- 補足：二次引用で、マディソン1993の原典は確認していない。期間の区切り（1914〜50、1951〜73、1974〜89）が通例（1913〜50、1950〜73、1973〜）と少しずれる。「黄金時代」は主に西欧・日本の経験で、中南米の1980年代は「失われた10年」、アフリカは停滞期だった（後者の呼び名は【未確認】）。教材では「誰の黄金時代か」を問いにできる。

## 主張 R3-03
- 内容：黄金時代の原因には複数の説がある。ヴォニョー（Tamás Vonyó 2008）はパネルデータで検証し、西欧の中核国では1950〜60年代の速い成長の大部分を戦後復興（ヤーノシ〔Jánossy〕の復興説）が説明し、復興が終わると黄金時代も終わったと論じた。労働力の拡大も大きく寄与した。一方、周辺のOECD諸国（南欧など）の1950年代末からの追い上げは、復興ではなく構造の近代化（農業から工業への移動など）が主因だった。
- ラベル：理論／論争
- 確信度：medium
- 出典：src.vonyo2008｜Post-war reconstruction and the Golden Age of economic growth｜Tamás Vonyó｜European Review of Economic History 12(2), 221–241｜2008｜https://researchonline.lse.ac.uk/id/eprint/50082 （書誌：https://ideas.repec.org/a/cup/ereveh/v12y2008i02p221-241_00.html ）
- 関連ノード：evt.golden-age（新規候補）
- 補足：要旨のみ確認（本文は未読）。ほかの主要な説として、米国との技術格差を埋める「キャッチアップ」、ブレトンウッズ体制と貿易自由化、労使協調などの制度（アイケングリーン〔Barry Eichengreen〕）がある【未確認：今回は原典を開いていない】。支持の程度：復興説・キャッチアップ説・制度説はいずれも**有力**で、互いに排他的ではない。

---

## B. 日本の占領改革と高度経済成長

## 主張 R3-04
- 内容：米国主導の対日占領（1945〜52年）は、連合国軍最高司令官（SCAP、マッカーサー）が最終権限を持った。前期（1945〜47年）には東京裁判、軍の解体、軍人の公職からの排除、農地改革、財閥解体が進められた。1947年末ごろからは経済危機と共産主義への恐れから、経済の復興を優先する「逆コース（reverse course）」に転じた。1950年の朝鮮戦争で日本は国連軍の主要な補給基地となり、経済の立て直しの機会になった。1951年9月のサンフランシスコ講和会議では52か国が集まり、49か国が署名した（ソ連・ポーランド・チェコスロバキアは反対）。
- ラベル：事実
- 確信度：high
- 出典：src.state-japan-reconstruction｜Occupation and Reconstruction of Japan, 1945–52｜Office of the Historian, U.S. Department of State｜不明（閲覧2026-12-06）｜https://history.state.gov/milestones/1945-1952/japan-reconstruction
- 関連ノード：新規候補 evt.japan-postwar（日本の占領改革と高度経済成長、level: event、親: thm.modernity／thm.economy）
- 補足：米国政府の歴史部局による解説で、占領する側の視点である。朝鮮戦争の「特需」が日本経済を押し上げたことは教材で触れるべきだが、他国の戦争が日本の復興を助けたという構図は、朝鮮半島の側からの見方と並べて書く。ドッジ・ライン（1949年の緊縮）はこのページには記載がない【未確認】。

## 主張 R3-05
- 内容：農地改革（land reform）。1945年、日本の耕地の約45%は耕作者が所有しない土地（小作地）だった。1946年10月19日に改正農地調整法と自作農創設特別措置法が公布され（第二次農地改革）、国が不在地主の小作地と、在村地主の保有限度（都府県で平均1町歩、北海道で4町歩）を超える小作地を強制的に買い上げ、小作人に売り渡した。自作地の割合は1946年の約60%から1949年の約90%に上がった。戦後のインフレで、買い取りのための借金の実質的な重さも大きく下がった（地主にとっては買収価格が実質的に目減りした）。
- ラベル：事実
- 確信度：high
- 出典：src.archives-nochi-kaikaku｜（国立公文書館 アーカイブ・コレクション 農地改革の解説）｜国立公文書館｜不明（閲覧2026-12-06）｜https://www.archives.go.jp/learning/archive_collection_6/collection_5/ ／ src.pitt-occupation｜Allied Occupation of Japan, 1945–52｜Japan Pitt（University of Pittsburgh）｜不明（著者名の表示なし）｜https://japanpitt.pitt.edu/essays-and-articles/history/allied-occupation-japan-1945-52?page=1
- 関連ノード：evt.japan-postwar（新規候補）
- 補足：「小作地46%→10%」という数字が広く使われるが、今回の出典では「約45%」「自作地60%→90%」までしか確認できなかった。改革の構想は戦時中の農林官僚の政策（食糧増産のための小作料統制など）にも根があり、単純に「占領軍の押しつけ」とは言えない（FAO AGRIS の論文題名「戦時農地政策の結果としての農地改革」で書誌のみ確認：https://agris.fao.org/search/en/records/647244cb2c1d629bc9795c1c ）。世界銀行（1993、R3-10）は、日本を含む東アジアで土地所有が広く行き渡ったことが政治の安定と成長の支持につながったと見ている。

## 主張 R3-06
- 内容：財閥解体と労働改革。占領当局は少数の財閥が競争を妨げているとみなし、三井・三菱・住友・安田などを結ぶ持株会社の解体と、一部の大企業の分割を目指した。1945年12月には米国のワグナー法をモデルにした労働組合法が成立し、団結権と団体交渉権が保障された。1946年末には組合員は約500万人、非農業労働者の約3分の1に達した。その後、逆コースによって改革は後退した。
- ラベル：事実
- 確信度：medium
- 出典：src.pitt-occupation（上記）／src.state-japan-reconstruction（上記）
- 関連ノード：evt.japan-postwar（新規候補）
- 補足：財閥解体がどこまで実行されたか（指定企業数と実際に分割された数）は今回確認できなかった【未確認：325社指定・実際の分割は少数という通説】。財閥はのちに銀行を中心とする「企業集団（系列）」として再編されたとされる【未確認】。改革が戦後の競争と大衆消費を促したのか、それとも限定的だったのかは評価が分かれる。

## 主張 R3-07
- 内容：日本国憲法。GHQ草案は1946年2月13日に日本政府側に手渡された。政府は3月に「憲法改正草案要綱」を発表し、帝国議会の審議を経て1946年11月3日に公布、1947年5月3日に施行された。憲法は天皇を象徴とし、議院内閣制を強め、女性の権利を広げ、戦争を放棄した。極東委員会は施行後1〜2年以内の再検討を決めた（1946年10月17日）が、1949年5月に見直しを求めないまま要求を取り下げた。
- ラベル：事実
- 確信度：high
- 出典：src.ndl-kenpo｜日本国憲法の誕生（第3章 GHQ草案と日本政府の対応／第5章 憲法の施行）｜国立国会図書館｜不明（閲覧2026-12-06）｜https://ndl.go.jp/constitution/shiryo/03shiryo.html ／ https://www.ndl.go.jp/constitution/gaisetsu/05gaisetsu.html ／ src.state-japan-reconstruction（上記）
- 関連ノード：evt.japan-postwar（新規候補）
- 補足：公布日は国立国会図書館の第5章の写真説明（1946年11月3日の公布記念都民大会）で確認した。憲法の成立を「押しつけ」とみるか「日米の合作」とみるかは、日本国内で政治的な論争がある（価値判断を含む）。教材では、成立過程の史料（GHQ草案、議会での修正）を示し、評価は立場ごとに並べる。

## 主張 R3-08
- 内容：日本の実質GDP成長率（年度）は、1956〜73年度に年平均約9.1%だった（内閣府の長期統計から各年度の値を単純平均して算出）。最高は1968年度の12.4%で、10%を超えた年度は1959・60・61・63・66・67・68・69年度。第一次石油危機の翌1974年度は−0.5%となり、戦後初のマイナス成長になった。なお、1990年代は1991年度2.5%、1993年度−0.8%、1998年度−1.0%などと低迷した。1956年の『経済白書』（経済企画庁『年次経済報告』）は「もはや『戦後』ではない」と述べ、敗戦からの回復による成長は終わり、今後の成長は近代化に支えられると論じた。
- ラベル：事実（統計）
- 確信度：high
- 出典：src.cao-sna-longterm｜長期経済統計 国民経済計算（日本経済2022-2023 付録）｜内閣府｜2023｜https://www5.cao.go.jp/keizai3/2023/0213nk/n23_7_data01.html ／ src.cao-wp1956｜昭和31年度 年次経済報告（経済白書）｜経済企画庁（内閣府ウェブサイト）｜1956｜https://www5.cao.go.jp/keizai3/keizaiwp/wp-je56/wp-je56-010501.html
- 関連ノード：evt.japan-postwar（新規候補）
- 補足：1956〜74年度の値は「平成10年度国民経済計算（1990年基準・68SNA）」、1995年度以降は2015年基準・08SNA で、基準が異なる系列をつないでいる。平均値は本調査での計算で、内閣府が公表した値ではない（教材では「約9%」と丸めるのが安全）。マーケット寄りの解説（Powell、R3-10）は1952〜71年の実質GNPを年9.6%としている。「もはや戦後ではない」は、繁栄の宣言ではなく「これから先は楽ではない」という警告の文脈で書かれた点に注意（白書の文脈で確認）。

## 主張 R3-09
- 内容：経済企画庁の1985年の『年次経済報告』は、高度成長期（昭和30年代〜40年代前半）を「投資が投資を呼ぶ」高成長と整理した。要因として、耐久消費財の普及による大量生産・大量消費、年4〜5%に及ぶ資本ストックの寄与、海外からの導入技術と設備の大型化（エチレンプラントが10万t未満から30万t・40万tへ）、安くて豊富な石油を挙げた。1973年の石油危機で資源・エネルギーの高価格時代に入り、資本の寄与は1%前後に落ち、規模の経済の効きも弱まった（白書の推計では生産関数の規模パラメータが危機前0.91から危機後0.31へ）。
- ラベル：理論（政府の分析）／事実（推計値）
- 確信度：medium
- 出典：src.cao-wp1985｜昭和60年度 年次経済報告（経済白書）｜経済企画庁（内閣府ウェブサイト）｜1985｜https://www5.cao.go.jp/keizai3/keizaiwp/wp-je85/wp-je85-00201.html
- 関連ノード：evt.japan-postwar（新規候補）、con.welfare-state（1970年代の転換の日本側の事例として）
- 補足：政府の白書による一つの成長会計で、推計方法に依存する。白書はこの節で労働力の寄与を小さく見ているが、農村から都市への大規模な労働移動（集団就職など）を重視する研究もある【未確認】。高い貯蓄率は R3-10 の Powell が強調する。

## 主張 R3-10
- 内容：日本の高度成長の原因をめぐる論争。(1) 発展指向型国家（developmental state）説：ジョンソン（Chalmers Johnson『通産省と日本の奇跡』1982）は、通産省（MITI）の産業政策を重視した。(2) 市場重視の説：ヘンダーソン（David R. Henderson）やパウエル（Benjamin Powell）は、経済計画の目標を実績が毎回上回ったこと、ソニーのトランジスタ技術や自動車産業が通産省の反対を押し切って成功したことを挙げ、高い貯蓄・投資と低い税、政府の介入の少なさを主因とみる。(3) 中間の立場：世界銀行『東アジアの奇跡』（1993）は、日本を含む8経済の成長を、低インフレ・競争的な為替・教育（初等・中等）・広い土地所有・「輸出の押し上げ」などの基礎条件で説明し、介入は基礎条件と組み合わさったときに役立ったが、他国には介入を絞るよう勧めた。
- ラベル：論争
- 確信度：medium
- 出典：src.econlib-myth-miti｜Japan and the Myth of MITI｜David R. Henderson｜The Concise Encyclopedia of Economics（Econlib）｜不明｜https://www.econlib.org/library/Enc/JapanandtheMythofMITI.html ／ src.econlib-japan｜Japan（Concise Encyclopedia of Economics）｜Benjamin Powell｜Econlib｜不明｜https://www.econlib.org/library/Enc/Japan.html ／ src.wb1993-east-asian-miracle｜News Release No. 93/S17: The East Asian Miracle: Economic Growth and Public Policy｜World Bank｜1993｜https://documents1.worldbank.org/curated/en/495771624970707489/pdf/Announcement-that-East-Asias-Dramatic-Economic-Growth-Could-be-Repeated-in-Other-Countries-on-September-26-1993.pdf
- 関連ノード：evt.japan-postwar（新規候補）、新規候補 con.developmental-state（発展指向型国家、level: concept、親: thm.economy）
- 補足：Econlib の2項目は市場寄りの立場（Hoover 研究所・Independent Institute 系）からの主張で、それ自体が論争の一方。ジョンソンの原典は今回開いていない（書誌は Henderson の記述で確認）。支持の程度：「通産省が成長を主導した」という強い形は**少数**になりつつあり、「基礎条件＋一部の介入」が**主流**に近い【評価は本調査の判断】。世界銀行1993自体も、日本政府の出資を受けた研究で、介入の評価が政治的に調整されたという批判がある（CGD の論考題名で書誌のみ確認：https://www.cgdev.org/sites/default/files/world-bank-s-east-asian-miracle-too-much-a-product-of-its-time.pdf ）。

## 主張 R3-11
- 内容：日本の追い上げは戦後に始まったのではない。ブロードベリー・深尾京司・攝津斉彦（Broadberry, Fukao & Settsu）の歴史的国民経済計算によれば、1874年の日本はマディソンの推計より3分の1以上豊かで、明治の成長は江戸期の発展の上に立っていた。英国への追い上げは1890年以降、米国や多くの欧州諸国への追い上げは第一次世界大戦後に始まった。追い上げを動かしたのは製造業の生産性の伸びで、輸出の成功は実質賃金の伸びを抑えたことにも支えられた。
- ラベル：事実（推計値）／理論
- 確信度：medium
- 出典：src.broadberry-fukao-settsu｜How did Japan catch-up with the West? Some implications of recent revisions to Japan's historical growth record｜Stephen Broadberry, Kyoji Fukao, Nobuhiko Settsu｜University of Oxford, Department of Economics（紹介ページ）｜不明（Asia-Pacific Economic History Review 66(1), 2026 掲載の可能性：書誌のみ）｜https://www.economics.ox.ac.uk/node/4330491
- 関連ノード：evt.japan-postwar（新規候補）、evt.meiji-industrialization（既存）
- 補足：戦後の高度成長は、戦争で約4割の資本ストックを失ったあとの「回復」と、戦前からの人的資本・産業基盤の上での「追い上げ」の両方として読むべき（資本ストック約40%喪失は Powell の Econlib 項目による）。

---

## C. 福祉国家

## 主張 R3-12
- 内容：英国のベヴァリッジ報告（正式名『社会保険および関連サービス（Social Insurance and Allied Services）』）は、1942年11月24日に議会に提出された。報告は、戦後の再建の道をふさぐ「五つの巨悪（five giants）」として、欠乏（Want）・疾病（Disease）・無知（Ignorance）・不潔（Squalor）・無為（Idleness、失業）を挙げ、資力調査なしの年金を20年かけて段階的に導入するなどの社会保障計画を示した。戦後、国民保健サービス（NHS）が1948年に発足した。
- ラベル：事実
- 確信度：high
- 出典：src.tna-beveridge｜Beveridge Report（Attlee's Britain の教材）｜The National Archives（UK）｜不明（閲覧2026-12-06）｜https://www.nationalarchives.gov.uk/education/resources/attlees-britain/beveridge-report/ ／ src.tna-blog-beveridge｜The Beveridge Report and the foundations of the Welfare State｜The National Archives blog｜2017頃（本文から推定）｜https://blog.nationalarchives.gov.uk/beveridge-report-foundations-welfare-state
- 関連ノード：新規候補 con.welfare-state（福祉国家と1970年代の転換、level: concept、親: thm.economy／thm.modernity）
- 補足：福祉国家は英国の発明ではない。ドイツのビスマルクの社会保険（1880年代）、北欧の普遍主義、総力戦が国民の動員と引き換えに社会権を広げたことなど、複数の起源がある【未確認：今回は原典を開いていない】。「総力戦→福祉国家」は L0006 の中心の問い（戦争と制度の作り直し）とつながる論点。

## 主張 R3-13
- 内容：エスピン＝アンデルセン（Gøsta Esping-Andersen）は『福祉資本主義の三つの世界』（1990）で、福祉国家を、脱商品化（decommodification：市場で働けなくても暮らしが成り立つ程度）、社会階層化、国家・市場・家族の役割分担を基準に三つに分けた。①自由主義型（米・英・加・豪など。資力調査付きの控えめな給付）、②保守主義型（独・仏・伊など。職業ごとの社会保険で地位の差を保つ、家族の役割が大きい）、③社会民主主義型（スウェーデン・ノルウェー・デンマーク。普遍的で手厚い給付と完全雇用）。この本は比較福祉国家研究の主要な参照点となり、「古典」の地位を得た（Emmenegger ら 2015）。
- ラベル：理論
- 確信度：high
- 出典：src.eikemo-bambra2008｜The welfare state: a glossary for public health（推定。PMC のページで題名・著者の表示を確認できず）｜Journal of Epidemiology and Community Health（PMC2465657）｜2008頃｜https://pmc.ncbi.nlm.nih.gov/articles/PMC2465657 ／ src.emmenegger2015｜Three Worlds of Welfare Capitalism: The making of a classic｜Patrick Emmenegger, Jon Kvist, Paul Marx, Klaus Petersen｜Journal of European Social Policy 25(1), 3–10｜2015｜https://forskning.ruc.dk/da/publications/three-worlds-of-welfare-capitalism-the-making-of-a-classic/
- 関連ノード：con.welfare-state（新規候補）
- 補足：PMC の記事は本文の内容を確認したが、取得した部分に書誌情報がなかった。Verifier は著者・年を確認すること（Eikemo & Bambra 2008 だと推定【未確認】）。日本は保守主義型に入れられることがあるが、どこに入れるかは研究者で分かれる（R3-14）。

## 主張 R3-14
- 内容：三類型への主な批判。(1) 南欧（地中海）型：スペイン・ポルトガル・ギリシャ（しばしばイタリアも）は、断片的な所得保障と家族・ボランタリー部門への強い依存をもつ第4の型だとする説。(2) ジェンダーの視点：女性の無償労働と家族の役割を見落としているという批判で、女性が家族から経済的に自立できる程度（脱家族化）を測る指標が提案された。(3) 東アジア（儒教）型：韓国・台湾・香港・シンガポール・日本に、国の介入が小さく家族への依存が大きい別の型を見る説。(4) キャッスルズ＝ミッチェルの「ラディカル型」：豪・NZ・英は支出は小さいが再分配の手段で平等を目指す。
- ラベル：論争
- 確信度：medium
- 出典：src.eikemo-bambra2008（上記）
- 関連ノード：con.welfare-state（新規候補）
- 補足：品質基準11（異なる地域・立場の見方）に直結する。「北欧が理想、米国が遅れ」という一本の物差しにせず、それぞれの型がどの価値（自由・地位の保持・平等・家族）を重んじるかとして示す。

---

## D. 1970年代の転換と新自由主義

## 主張 R3-15
- 内容：1971年8月15日、ニクソン大統領は「新経済政策」を発表し、ドルと金の交換を停止した（同時に90日間の賃金・物価の凍結と、輸入品への10%の追加関税）。報道はこれを「ニクソン・ショック」と呼んだ。背景には、対外援助・軍事支出・海外投資で海外にドルがあふれ、1オンス35ドルで金と交換する裏付けが足りなくなったことがある。1971年12月のスミソニアン合意でドルを切り下げた固定相場に戻したが長続きせず、1973年2月の再切り下げのあと、同年3月に欧州共同体の6か国が通貨を連動させてドルに対して共同で変動させる取り決めが承認され、ブレトンウッズの固定相場制は事実上終わった。
- ラベル：事実
- 確信度：high
- 出典：src.state-nixon-shock｜Nixon and the End of the Bretton Woods System, 1971–1973｜Office of the Historian, U.S. Department of State｜不明（閲覧2026-12-06）｜https://history.state.gov/milestones/1969-1976/nixon-shock
- 関連ノード：新規候補 evt.bretton-woods-end（ブレトンウッズ体制の終わり、level: event、親: con.welfare-state または thm.economy）／con.welfare-state（新規候補）
- 補足：ブレトンウッズ体制（1944年合意、IMF・世界銀行）は R1/R2 の国際制度の担当範囲と重なる。教材では「制度を作った（1944）→維持できなくなった（1971〜73）」を一続きに示すとよい。日本では1ドル360円の固定相場の終わりとして影響が大きかった【未確認：今回は日本側の資料を開いていない】。

## 主張 R3-16
- 内容：石油危機。第四次中東戦争（1973年）で米国がイスラエルに補給を行ったことへの対抗として、OPECのアラブ加盟国が米国（のち蘭・葡・南アフリカにも）への石油輸出を禁じ、減産した。原油価格はまず2倍、ついで4倍になった。禁輸は1974年3月に解除された。石油輸入国では高インフレと停滞が起き、米国は戦略石油備蓄や燃費基準を作り、国際エネルギー機関（IEA）が設立された。1979年にはイラン革命で第二次石油危機が起き、石油の費用はおよそ3倍になった。
- ラベル：事実
- 確信度：high
- 出典：src.state-oil-embargo｜Oil Embargo, 1973–1974｜Office of the Historian, U.S. Department of State｜不明（閲覧2026-12-06）｜https://history.state.gov/milestones/1969-1976/oil-embargo ／ src.frb-great-inflation｜The Great Inflation｜Federal Reserve History（Federal Reserve Bank）｜不明（閲覧2026-12-06）｜https://www.federalreservehistory.org/essays/great-inflation
- 関連ノード：con.welfare-state（新規候補：1970年代の転換）、evt.japan-postwar（新規候補：高度成長の終わり、R3-09）
- 補足：石油危機は「中東の産油国が国際価格の決定権を握った」という脱植民地化後の資源ナショナリズムの文脈でも読める（R1/R2 の脱植民地化と接続）【解釈は本調査の判断】。日本では1974年度のマイナス成長（R3-08）と高度成長の終わりに直結した。

## 主張 R3-17
- 内容：米国の「大インフレ（Great Inflation）」（1965〜82年）とスタグフレーション。消費者物価は1980年3月に前年比15%近くに達し、失業率は1964年の約5%から1980年夏に7.5%超、1981〜82年の不況で約11%に上った。政策当局は、失業を下げる代わりに多少のインフレを受け入れるという安定した交換関係（フィリップス曲線）を前提にしたが、フェルプスとフリードマンが警告したとおり期待インフレが上がって関係が崩れ、高インフレと高失業が同時に起きた（スタグフレーション）。1979年8月に連邦準備制度理事会議長となったボルカーは、同年10月に準備預金の量を目標とする引き締めに転じ、1980年と1981〜82年の不況を経て、1982年末までにインフレ率を5%未満に下げた。
- ラベル：事実／理論（原因の解釈）
- 確信度：high
- 出典：src.frb-great-inflation（上記）
- 関連ノード：con.welfare-state（新規候補）
- 補足：連邦準備制度の公式の歴史解説は、原因を主に過剰な通貨供給（金融政策）に置き、石油ショックは「コストの押し上げ」として補助的に扱う。供給ショックをより重視する見方もある【未確認】。この経験は、ケインズ型の需要管理への信頼を弱め、マネタリズムと新自由主義の台頭の背景になった（R3-18）。

## 主張 R3-18
- 内容：新自由主義（neoliberalism）。自由市場・政府介入の縮小・民営化・規制緩和・自由貿易を重んじる考え方で、ハイエク（『隷属への道』1944）が1947年にモンペルラン協会を作り、フリードマンらが広めた。1970年代の経済危機でケインズ経済学への信頼が揺らぐと主流に入り、英国のサッチャー（1979年〜）は規制緩和・労働組合改革・民営化を、米国のレーガン（1980年選出）は減税と労組への対抗を進めた。支持者は数百万人を貧困から救ったと主張し、批判者は富の格差を広げたと論じる。この呼び名は、設計者自身より批判者が多く使う。
- ラベル：事実（経緯）／論争（評価）
- 確信度：medium
- 出典：src.canenc-neoliberalism｜Neoliberalism｜SophiaJean Broekaert｜The Canadian Encyclopedia｜2026｜https://thecanadianencyclopedia.ca/en/article/neoliberalism ／ src.imf-ostry2016｜Neoliberalism: Oversold?｜Jonathan D. Ostry, Prakash Loungani, Davide Furceri｜IMF, Finance & Development 53(2)｜2016｜https://www.imf.org/external/pubs/ft/fandd/2016/06/ostry.htm
- 関連ノード：新規候補 con.neoliberalism（新自由主義、level: concept、親: con.welfare-state または thm.economy）
- 補足：カナダ百科事典の項目は「ハイエクが1936年に構想」と書くが、典拠は示されていない（教材では使わない）。レーガンの就任は1981年1月【未確認：今回のページは「1980」とのみ記載】。チリ（1970年代）が先行例とされる。ワシントン・コンセンサス（ウィリアムソン1989）は今回ページを開けなかった（PIIE のページが許可待ちで取得不可）。

## 主張 R3-19
- 内容：IMF の研究者（Ostry, Loungani & Furceri 2016）は、新自由主義の政策を二つの柱（規制緩和と市場開放／民営化と財政赤字・債務の抑制）にまとめたうえで、利点と代価を区別した。貿易の拡大は数百万人を極度の貧困から救い、海外直接投資は技術と知識を移し、民営化は多くの場合効率を上げた。一方、資本移動の自由化（とくに短期の資金）は成長への効果がはっきりせず、1980年以降の新興国への資本流入の急増150回余りのうち約20%が金融危機で終わった。財政緊縮は平均して生産の減少を伴い、GDP比1%の緊縮は5年以内に長期失業を約0.6ポイント、ジニ係数を約1.5%押し上げた。
- ラベル：論争（実証研究による評価）
- 確信度：medium
- 出典：src.imf-ostry2016（上記）
- 関連ノード：con.neoliberalism（新規候補）
- 補足：IMF の公式見解ではなく、所属研究者の論考。「新自由主義は失敗だった」と断定する材料ではなく、「どの政策が、どの条件で、誰に効いたか」を分けて考える見本として使える。逆の立場（市場改革が中国・インドなどの成長を可能にした）は R3-21・R3-26 と並べる。

---

## E. 中国の改革開放と極度の貧困の削減

## 主張 R3-20
- 内容：中国の改革開放（1978年〜）は、農村から始まった。農家生産請負制（household responsibility system）と郷鎮企業、1980年の最初の4つの経済特区、計画価格を残しつつ市場の部分を育てる「二重価格制（dual-track pricing）」、一部の地域で試してから広げる漸進主義（「石を探りながら川を渡る」）、地方に成長の誘因を与える財政の分権化が柱だった。1993年に市場経済化の方針が示され、2001年に WTO に加盟した。
- ラベル：事実
- 確信度：high
- 出典：src.wb-hofman2018｜Reflections on forty years of China's reforms｜Bert Hofman｜World Bank, East Asia & Pacific on the Rise（blog）｜2018｜https://blogs.worldbank.org/en/eastasiapacific/reflections-on-forty-years-of-china-reforms
- 関連ノード：新規候補 evt.china-reform（中国の改革開放、level: event、親: evt.globalization）
- 補足：世界銀行の中国担当局長（当時）による回顧で、1980年代は成長の変動が大きく、地方政府による投資と信用の緩みがインフレを招いたことにも触れている。1978年12月の中国共産党第11期3中全会を出発点とするのが通例【未確認：今回のページでは確認していない】。

## 主張 R3-21
- 内容：世界銀行によれば、中国の GDP 成長率は改革開放以後、年平均9%を超え、約8億人が極度の貧困から抜け出した。世界銀行と中国政府の共同報告（2022）では、過去40年で極度の貧困から抜けた人は国際貧困線（1日1.90ドル、2011年PPP）で約8億人、中国の国内貧困線では7.7億人で、世界全体の極度の貧困の削減の約4分の3にあたる。要因として、平均所得を上げた幅広い経済転換と、地域から世帯へと絞り込んだ貧困対策が挙げられた。中国は2020年に（国内基準で）極度の貧困を解消したとしている一方、2024年でも人口の15.2%が1日8.30ドル（2021年PPP、上位中所得国の貧困線）未満で暮らしている。
- ラベル：事実（推計値）
- 確信度：high
- 出典：src.wb-china-poverty2022｜Lifting 800 Million People Out of Poverty – New Report Looks at Lessons from China's Experience（press release, Four Decades of Poverty Reduction in China）｜World Bank｜2022｜https://www.worldbank.org/en/news/press-release/2022/04/01/lifting-800-million-people-out-of-poverty-new-report-looks-at-lessons-from-china-s-experience ／ src.wb-china-overview｜The World Bank in China: Overview｜World Bank｜閲覧2026-12-06｜https://worldbank.org/en/country/china/overview
- 関連ノード：evt.china-reform（新規候補）
- 補足：**貧困線の定義に注意**。「8億人」は1.90ドル（2011年PPP）の旧い国際貧困線による。現在の国際貧困線は3.00ドル（2021年PPP）で（R3-23）、同じ「8億人」を新しい線で語らないこと。プレスリリース本文は「4分の3近く」、ページ情報は「75%超」と書いており、少し食い違う。共同報告の現地調査は寧夏と浙江の2地域に限られる。

## 主張 R3-22
- 内容：改革開放の前提として、大躍進（1958〜62年）期の飢饉（1959〜61年）がある。Our World in Data が使う世界平和財団（World Peace Foundation）のデータは、死者を最も可能性の高い値で3600万人とし、ディケーター（Frank Dikötter）は4500万人と推計する。人口統計が乏しいため幅は大きい。20世紀の飢饉の死者は合計で19世紀（約1億人）と同程度だったが、20世紀後半に飢饉の死亡は大きく減った。1990年以降の大きな飢饉は主にアフリカに集中し、紛争との結びつきが強まっている。
- ラベル：事実（推計値、幅あり）
- 確信度：medium
- 出典：src.owid-famine-mortality｜Famine mortality over the long run｜Our World in Data｜不明（閲覧2026-12-06）｜https://ourworldindata.org/famine-mortality-over-the-long-run
- 関連ノード：evt.china-reform（新規候補）、con.demographic-transition（新規候補：飢饉と人口）
- 補足：「改革開放の成功」を語るときに、それ以前の計画経済期の破局（大躍進）と、改革期の代価（環境破壊、都市と農村の格差、出稼ぎ労働者の社会保障の不足：R3-21の世界銀行の課題の記述）を並べる。品質基準3（単線的な進歩物語にしない）に関わる。

## 主張 R3-23
- 内容：世界銀行は2025年6月に国際貧困線を改定した。極度の貧困の線は1日2.15ドル（2017年PPP）から3.00ドル（2021年PPP）に、低位中所得国の線は3.65ドルから4.20ドルに、上位中所得国の線は6.85ドルから8.30ドルに上がった。これにより2022年の極度の貧困人口の推計は7.13億人から約8.38億人へ、約1.25億人上方修正された。Our World in Data の解説によれば、線の上昇は米国のインフレ（約11%）を大きく超える約40%で、低所得国の国内貧困線の中央値（3.04ドル）に合わせたためである。インフレ分だけ上げた場合（約2.38ドル）なら、2024年の推計は約5.4億人になる。
- ラベル：事実（定義と推計）
- 確信度：high
- 出典：src.wb-povlines2025｜June 2025 Update to Global Poverty Lines（Factsheet）｜World Bank｜2025｜https://www.worldbank.org/en/news/factsheet/2025/06/05/june-2025-update-to-global-poverty-lines ／ src.owid-ipl3｜From $2.15 to $3 a day: the updated International Poverty Line（ページ題名は要確認）｜Joe Hasell, Bertha Rohenkohl, Pablo Arriagada｜Our World in Data｜2025｜https://ourworldindata.org/new-international-poverty-line-3-dollars-per-day
- 関連ノード：新規候補 con.poverty-measurement（貧困の測り方、level: concept、親: thm.economy）または evt.china-reform の補足
- 補足：貧困が増えたのではなく、物差しが高くなった。各国の調査方法の変更（とくにインドの家計調査）や、消費と所得の混在、貧困線の分布が二峰性であることなど、推計は前提に敏感。教材では「数字の前に定義」を練習問題にできる。

## 主張 R3-24
- 内容：最新の推計（世界銀行、2026年9月更新）では、1日3.00ドル（2021年PPP）未満で暮らす人は2024年に世界人口の10.1%、約8.24億人で、2026年の推計値（ナウキャスト）は9.8%。極度の貧困率は、中東・北アフリカ／アフガニスタン・パキスタン／サハラ以南アフリカを除くすべての地域で5%未満になった。世界銀行の長期の整理（2026年10月）では、極度の貧困の割合は1950年の約60%から2025年の約10%に下がった。中国の極度の貧困人口は1990年の約10億人から2015年までにほぼゼロになり、中国とインドを除くと世界の進歩は「はるかに控えめ」だった。サハラ以南アフリカでは過去10年で進歩が止まっている。
- ラベル：事実（推計値）
- 確信度：high
- 出典：src.wb-pov-update-2026-09｜September 2026 global poverty update from the World Bank｜Laura Moreno Herrera, R. Andres Castaneda Aguilar, Christoph Lakner, Gabriel Lara Ibarra, Minh Cong Nguyen｜World Bank Data Blog｜2026｜https://blogs.worldbank.org/en/opendata/september-2026-global-poverty-update-from-the-world-bank--one-in ／ src.wb-lakner-baah2026｜A century of extreme poverty: five facts from 1950 to 2050｜Christoph Lakner, Samuel Kofi Tetteh Baah｜World Bank Data Blog｜2026｜https://blogs.worldbank.org/en/opendata/five-facts-about-extreme-poverty-in-the-world-in-long-time-horiz
- 関連ノード：con.poverty-measurement（新規候補）、evt.china-reform（新規候補）
- 補足：**時事の数値**のため、教材の発行時に再確認すること（2026年3月版では10.4%・8.468億人で、9月版で2250万人下方修正された）。1950年の約60%は、家計調査のない時代の推計を含む長期系列で、2024年の値ほどの精度はない。1990年の世界の値は今回のページの本文からは取れなかった。

---

## F. グローバル化の歴史と格差の論争

## 主張 R3-25
- 内容：オルーク＝ウィリアムソン（Kevin O'Rourke & Jeffrey Williamson, NBER 2000）は、グローバル化を「市場の統合」、つまり取引される商品の価格が地域間で収束すること（一物一価への接近）で測るべきだとし、その基準では1492・1498年以前に世界経済が統合された証拠はなく、19世紀に「非常に大きなグローバル化の爆発」が起きたと論じた。
- ラベル：理論／事実（実証）
- 確信度：high
- 出典：src.orourke-williamson2000｜When Did Globalization Begin?｜Kevin H. O'Rourke, Jeffrey G. Williamson｜NBER Working Paper 7632（European Review of Economic History, 2002）｜2000｜https://www.nber.org/papers/w7632
- 関連ノード：evt.globalization（既存）、新規候補 evt.first-globalization（19世紀末の第一次グローバル化、level: event、親: evt.globalization）
- 補足：大航海時代や銀の流れ（16世紀〜）を「グローバル化の始まり」とする歴史家（フリンとヒラルデスなど）との論争がある【未確認：今回は原典を開いていない】。どちらも「何をもってグローバル化とするか」の定義の違いで、教材では定義を並べて示す。

## 主張 R3-26
- 内容：グローバル化は一直線ではなく二つの大きな波で進んだ。世界の貿易開放度（輸出＋輸入の世界GDP比）は1800年以前には10%を超えなかったが、19世紀に第一の波が起き、第一次世界大戦の始まりとともにナショナリズムの高まりと自由主義の後退で終わり、戦間期に大きく落ちた。第二の波は第二次世界大戦後に始まり、いまは世界の生産の50%を超える。欧州内の輸出は1830〜1900年にGDPの約1%から10%に増え、戦間期に崩れた。
- ラベル：事実（推計値）
- 確信度：high
- 出典：src.owid-trade｜Trade and Globalization｜Esteban Ortiz-Ospina, Bertha Rohenkohl, Veronika Samborska, Simon Van Teutem, Diana Beltekian, Max Roser｜Our World in Data｜2018（2025年12月に大幅改訂）｜https://ourworldindata.org/trade-and-globalization
- 関連ノード：evt.globalization（既存）、evt.first-globalization（新規候補）
- 補足：開放度の長期系列は Klasing & Milionis（2014）などに基づく推計で、19世紀の値は不確か。**既存ノード evt.globalization は「1991年以降」と書いているが、第二の波は1945年以降、第一の波は19世紀**で、冷戦後は「第二の波の加速（中国・旧ソ連圏の参加）」と位置づけ直すべき（下の「誤りの疑い」参照）。「第一次グローバル化」が戦争と保護主義で崩れたことは、L0006 の中心の問い（19世紀から何が続き、何が壊れたか）に直結する。

## 主張 R3-27
- 内容：ラクナー＝ミラノヴィッチ（Christoph Lakner & Branko Milanovic）は、1988〜2008年の世界の所得分布を分析し、分位ごとの実質所得の伸びが「象（elephant）」の形になることを示した。伸びが最も大きかったのは世界の中央値付近（実質所得がほぼ倍）と最上位1%で、中央値付近の勝者の10人に9人は「再興するアジア」の人々だった（中国都市部の中位がほぼ3倍、インドネシア・タイが約2倍、インドが約1.4倍）。伸びが最も小さかったのは世界の85〜90パーセンタイル付近で、主に成熟経済国の国内分布の下半分の人々だった（独の中央値は実質7%、米は26%増、日本は減少）。最上位5%が世界の所得増加の44%を得た。世界のジニ係数は72.2から70.5へ約2ポイント下がった。
- ラベル：事実（推計値）／理論（解釈）
- 確信度：high
- 出典：src.lakner-milanovic2016｜Global Income Distribution: From the Fall of the Berlin Wall to the Great Recession｜Christoph Lakner, Branko Milanovic｜World Bank Economic Review 30(2), 203–232（2016）／World Bank Policy Research WP 6719（2013）｜2016｜https://blogs.worldbank.org/en/developmenttalk/global-income-distribution-fall-berlin-wall-great-recession （書誌：https://econpapers.repec.org/RePEc:oup:wbecrv:v:30:y:2016:i:2:p:203-232. ）
- 関連ノード：evt.globalization（既存）、新規候補 con.global-inequality（世界の所得格差とエレファント・カーブ、level: concept、親: evt.globalization）
- 補足：同一の人や世帯を追ったものではなく、1988年と2008年の「同じ順位」の比較（匿名の成長発生曲線）。

## 主張 R3-28
- 内容：エレファント・カーブへの批判。(1) コーレット（Adam Corlett, Resolution Foundation 2016）は、二つの年でデータのある国が違うこと、貧しい国の人口が速く増えたこと、日本（所得の大きな減少はおそらく誤り）と旧共産圏の落ち込み、中国の影響が形を作っていると指摘した。国の構成を1988年に固定し、日本・旧共産圏を除くと「象の鼻の付け根」の伸びは約40%となり、さらに中国を除くと分布全体でほぼ40〜50%の均等な伸びになる。富裕国の中間層が停滞したと言うのは誤りで、米国が例外的に上位に偏っていたと論じた。(2) カラス＝サイデル（Homi Kharas & Brina Seidel, Brookings 2018）は、2011年PPP、対象人口97.5%（元は約80%）、2013年までの延長などで再計算し、主な物語は収束（貧しい国と低所得層の速い伸び）であって、最貧層が取り残された、あるいは最富裕層がすべてを得たという見方はデータで支持されないとした。ただし家計調査は上位と下位を捉えにくく、税データ（世界不平等データベース）は上位について別の姿を示す。
- ラベル：論争
- 確信度：high
- 出典：src.corlett2016｜Blind men and the elephant: what does the elephant curve really tell us about rich countries?（報告書 Examining an elephant）｜Adam Corlett｜Resolution Foundation｜2016｜https://www.resolutionfoundation.org/comment/blind-men-and-the-elephant-what-does-the-elephant-curve-really-tell-us-about-rich-countries/ ／ src.kharas-seidel2018｜What's happening to the world income distribution? The elephant chart revisited｜Homi Kharas, Brina Seidel｜Brookings Institution（Global Economy & Development WP 114）｜2018｜https://www.brookings.edu/articles/whats-happening-to-the-world-income-distribution-the-elephant-chart-revisited/
- 関連ノード：con.global-inequality（新規候補）
- 補足：ミラノヴィッチ本人の再反論がある（世界銀行ブログ「Rebuttal of the elephant graph discussion」：https://blogs.worldbank.org/developmenttalk/rebuttal-elephant-graph-discussion-or-elephants-are-tough-animals 、題名のみ確認）。支持の程度：「アジアの中間層が大きく伸びた」は**主流**。「グローバル化が富裕国の中間層を停滞させた」は**論争中**で、国内政策（税・社会保障・労働市場）の違いを重視する見方が**有力**。

---

## G. 大加速と人新世

## 主張 R3-29
- 内容：ステフェンら（Will Steffen et al. 2015）は、1750〜2010年の社会経済の12指標（人口、実質GDP、一次エネルギー使用、肥料使用、大ダム、水使用、紙生産、輸送、通信、国際観光など）と地球システムの12指標（CO₂・N₂O・メタン濃度、成層圏オゾン、地表温度、海洋酸性化、漁獲、エビ養殖、沿岸の窒素、熱帯林の減少、土地利用、生物圏の劣化）を更新し、1950年以降に人間活動の規模と速さが急変したこと（大加速：Great Acceleration）を示した。2010年に OECD 諸国は世界人口の18%にすぎないが、世界GDPの74%を占めており、地球への影響の多くは豊かな国の消費による。著者らは、人新世の始まりとして1950年頃が地球システム科学の観点から「群を抜いて最も説得力がある」とした。
- ラベル：事実（データ）／理論（年代区分の提案）
- 確信度：high
- 出典：src.steffen2015｜The trajectory of the Anthropocene: The Great Acceleration｜Will Steffen, Wendy Broadgate, Lisa Deutsch, Owen Gaffney, Cornelia Ludwig｜The Anthropocene Review 2(1), 81–98｜2015｜https://openresearch-repository.anu.edu.au/bitstream/1885/66463/8/01_Steffen_GREAT%20ACCELERATION_2015.pdf （DOI: https://journals.sagepub.com/doi/10.1177/2053019614564785 ）
- 関連ノード：新規候補 con.great-acceleration（大加速と人新世、level: concept、親: thm.modernity／con.organic-mineral-economy の下流）
- 補足：指標の列挙は【一部未確認：本文の図の一覧を読み上げたものではなく、要旨と本文からの要約】。メタン濃度やオゾン破壊など、最近10年で伸びが鈍化・安定した指標もある。L0005 の「有機経済から鉱物エネルギー経済へ」（con.organic-mineral-economy）の続きとして、「化石燃料の利用が20世紀後半に桁違いに広がった」という接続を示せる。著者らは、より早い起点（産業革命）を採ると大加速が示す公平性の差が見えにくくなるとも論じている。

## 主張 R3-30
- 内容：国際地質科学連合（IUGS）の第四紀層序小委員会（SQS）は、2024年3月、人新世作業部会（AWG）の提案を否決した（賛成4・反対12・棄権2）。提案は、人新世を正式な地質年代（完新世に続く「世」）とし、その始まりを水爆実験の放射性降下物が初めて測定された1952年、模式地（GSSP）をカナダ・オンタリオ州のクロフォード湖の湖底堆積物（マイクロプラスチック、化石燃料燃焼の痕跡、核実験のプルトニウムを含む）とするものだった。反対した委員の一部は、人間の影響は1952年よりずっと前に始まっており、定義が狭すぎると論じた。
- ラベル：事実
- 確信度：high
- 出典：src.smithsonian-anthropocene2024｜Scientists Reject Proposal to Define the Anthropocene｜Smithsonian Magazine｜2024｜https://www.smithsonianmag.com/smart-news/scientists-reject-proposal-to-define-anthropocene-180983905/ ／ src.iugs2024-anthropocene（既存。今回は再取得できず：許可待ちで取得不可）
- 関連ノード：con.great-acceleration（新規候補）
- 補足：IUGS の声明（既存 src.iugs2024-anthropocene、サイクル0005で確認済み）では、正式な区分としては否決されたが、「人新世」は人間の影響を表す用語として科学者や社会で使われ続ける、という趣旨だった【今回再確認できず】。「地質年代として否決」と「大加速という現象の否定」は別物であることを教材で明記する。Smithsonian は報道（4位）なので、投票数は IUGS の声明で照合すること。

---

## H. 人口転換・緑の革命・寿命

## 主張 R3-31
- 内容：人口転換（demographic transition）は、①多産多死で人口がほぼ横ばい、②死亡率が下がり出生率は高いままで人口が急増、③死亡率が低く出生率が下がり始めて増加が鈍る、④少産少死で人口がほぼ安定、⑤その先は出生率しだい（出生率が2を下回り続けると長期的に人口は減る）、という段階として説明される。出生率が下がる理由として、子どもの生存率の改善、子どもの経済的な価値の低下、社会や家庭での女性の力の強まりが挙げられる。世界の合計特殊出生率（女性1人あたりの子どもの数）は1965年ごろまで約5だったが、国連の世界人口推計2024年版では2024年に2.25（1990年は3.31）に下がった。
- ラベル：理論（段階モデル）／事実（統計）
- 確信度：high
- 出典：src.owid-demographic-transition｜Demographic transition: Why is rapid population growth a temporary phenomenon?｜Max Roser｜Our World in Data｜2019（2023年更新）｜https://ourworldindata.org/demographic-transition ／ src.owid-fertility-halved｜The global fertility rate has halved…（ページ題名は要確認）｜Max Roser｜Our World in Data｜2019｜https://ourworldindata.org/global-fertility-has-halved ／ src.un-wpp（既存）＋ https://www.un.org/development/desa/pd/node/4354
- 関連ノード：新規候補 con.demographic-transition（人口転換と緑の革命、level: concept、親: thm.economy／thm.modernity）
- 補足：段階モデルは欧州の経験（英国・スウェーデン）から作られた記述モデルで、すべての国が同じ順に同じ速さで進むわけではない（東アジアの急速な低下、サハラ以南アフリカの緩やかな低下）。人口の頂点（国連2024年推計で2080年代半ばに約103億人）は【未確認：国連のプレスリリースのページが取得エラー】。

## 主張 R3-32
- 内容：ボーローグ（Norman Borlaug）は1970年のノーベル平和賞を「緑の革命という確かな根拠のある希望を与えた」として受けた。1940〜50年代のメキシコで、現地の条件に合う丈夫な短稈（背の低い）小麦を開発し、メキシコは1956年に小麦を自給できるようになった。1960年代半ばにはインドとパキスタンに短稈小麦を導入し、生産が大きく伸びた。ボーローグ自身は、自分はチームの一員にすぎないと強調していた。
- ラベル：事実
- 確信度：high
- 出典：src.nobel-borlaug1970｜Norman Borlaug – Facts｜Nobel Prize Outreach｜閲覧2026-12-06｜https://www.nobelprize.org/prizes/peace/1970/borlaug/facts/
- 関連ノード：con.demographic-transition（新規候補）、thm.tech-history
- 補足：「緑の革命」は冷戦期の米国の対外政策（農業援助と共産化の防止）とも結びついていた【未確認】。L0005 のハーバー＝ボッシュ法（evt.second-industrial-revolution、src.nobel-haber1918）による窒素肥料が、高収量品種の前提条件だった点を接続できる。

## 主張 R3-33
- 内容：ピンガリ（Prabhu Pingali 2012, PNAS）の総説によれば、途上国の穀物生産は50年でおよそ3倍になったが、耕地面積の増加は約30%にとどまった。1960〜2000年の収量の伸びは小麦208%、トウモロコシ157%、コメ109%、ジャガイモ78%、キャッサバ36%。高収量品種は1998年に途上国の耕地の63%（アジア82%、アフリカ27%）を占めた。国際農業研究（CGIAR）と各国の育種がなかった場合、食料生産は約20%少なく、2000〜2500万ヘクタールの追加の耕地が要り、世界の食料・飼料価格は35〜65%高く、カロリー供給は11〜13%少なかったと推計される（Evenson & Gollin 2003 などによる）。一方で、水の過剰使用、土壌の劣化、化学物質の流出、肥料・農薬・灌漑への補助金による過剰投入、単作化による生物多様性と食事の多様性の低下、天水農業や乾燥地・アフリカでの普及の遅れ、女性農業者が得た利益の小ささなどの限界が指摘されている。
- ラベル：事実（推計値）／論争（評価）
- 確信度：high
- 出典：src.pingali2012｜Green Revolution: Impacts, limits, and the path ahead｜Prabhu L. Pingali｜PNAS 109(31), 12302–12308｜2012｜https://pmc.ncbi.nlm.nih.gov/articles/PMC3411969/
- 関連ノード：con.demographic-transition（新規候補）
- 補足：反事実（なかった場合）の推計はモデル依存。支持の程度：「緑の革命が飢饉の回避と食料価格の低下に大きく寄与した」は**主流**。環境と公平性の代価の大きさ、小農の負債や地域格差（インドのパンジャーブの地下水など）の評価は**論争中**【パンジャーブの事例は未確認】。

## 主張 R3-34
- 内容：世界の平均寿命（出生時平均余命、期間生命表による）は、1900年の約32歳から2023年の約73歳に延びた。1950年以前は Riley（2005）や Zijdeman ら（2015）の推計、国別の値は人類死亡データベース（HMD）、1950年以降は国連の世界人口推計（WPP 2024）に基づく。
- ラベル：事実（推計値）
- 確信度：high
- 出典：src.owid-life-expectancy｜Life expectancy（グラフとデータ）｜Our World in Data（Riley 2005; Zijdeman et al. 2015; HMD 2025; UN WPP 2024）｜閲覧2026-12-06｜https://ourworldindata.org/grapher/life-expectancy?tab=table
- 関連ノード：con.demographic-transition（新規候補）、thm.modernity
- 補足：平均寿命の延びの大部分は乳幼児死亡の減少による。「1900年の人は32歳で死んだ」という意味ではない。1950年・1973年の値はこのページの本文からは取れなかった（CSV で要確認）。世界平均の陰で、20世紀には戦争・飢饉（大躍進：R3-22）・パンデミックによる大きな落ち込みがあった。

---

## I. デジタル革命

## 主張 R3-35
- 内容：1947年12月、ベル研究所のバーディーンとブラッテンがゲルマニウムの点接触型トランジスタで増幅を実現した。1948年にショックレーが接合型トランジスタを考案し、1954年にベル研究所で最初のシリコン・トランジスタが作られ、テキサス・インスツルメンツが最初の商用品を出した。1958年にキルビー（TI）が半導体材料だけで部品を作る「固体回路」を実演し、1959年にヘルニの「プレーナ・プロセス」を基にノイス（フェアチャイルド）が大量生産に向いた一体型（モノリシック）集積回路の特許を出願した。1971年には CPU を1チップに載せたマイクロプロセッサが登場した。
- ラベル：事実
- 確信度：high
- 出典：src.chm-silicon-engine｜The Silicon Engine: Timeline｜Computer History Museum｜閲覧2026-12-06｜https://www.computerhistory.org/siliconengine/timeline
- 関連ノード：新規候補 evt.integrated-circuit（トランジスタ・集積回路とムーアの法則、level: event、親: evt.digital-revolution）
- 補足：集積回路の「発明者」はキルビーとノイスの二人とされる（キルビーは2000年ノーベル物理学賞【未確認：今回は Nobel のページを開いていない】）。発明は軍事・宇宙計画の需要（ミサイル・アポロ）に支えられた【未確認】。国家と軍の資金が基礎を作った点は、冷戦（evt.cold-war）との接続として重要。

## 主張 R3-36
- 内容：フェアチャイルドの研究開発責任者だったゴードン・ムーアは、1965年4月19日の『エレクトロニクス』誌の論文「集積回路にもっと部品を詰め込む（Cramming more components onto integrated circuits）」で、1チップあたりの部品数が毎年倍になり、1975年に6万5000個に達すると予測した。1975年、インテルに移ったムーアは IEEE の国際電子デバイス会議で、倍増の間隔を「1年ではなく2年」に改めた。「ムーアの法則」という名はカーヴァー・ミードが付けた。
- ラベル：事実（経緯）／理論（経験則）
- 確信度：high
- 出典：src.chm-moore1965｜1965: "Moore's Law" Predicts the Future of Integrated Circuits｜Computer History Museum｜閲覧2026-12-06｜https://www.computerhistory.org/siliconengine/moores-law-predicts-the-future-of-integrated-circuits/
- 関連ノード：evt.integrated-circuit（新規候補）
- 補足：自然法則ではなく、産業の目標として自己実現的に働いた経験則。「18か月で倍」という言い方はムーア本人のものではないとされる【未確認：今回のページに記載なし】。近年は微細化の物理的・経済的な限界による鈍化の議論がある【未確認】。

## 主張 R3-37
- 内容：インターネットの起源。パケット交換の理論は、クラインロック（MIT、1961年の論文、1964年の本）、バラン（RAND、1964年、軍の通信の生存性）、英国 NPL のデイヴィスとスキャントルベリー（「パケット」の語の由来）がそれぞれ独立に考えた。1969年9月、米国防総省の高等研究計画局（ARPA）の ARPANET の最初の交換機（IMP）が UCLA に置かれ、約1か月後に UCLA から SRI へ最初のホスト間メッセージが送られた。1969年末には4拠点になった。1983年1月1日、ARPANET は通信規約を NCP から TCP/IP へ一斉に切り替えた。1985年に全米科学財団（NSF）が NSFNET を始め、1995年4月に NSFNET のバックボーンへの資金提供が終わって商用網に移った。
- ラベル：事実
- 確信度：high
- 出典：src.isoc-brief-history｜Brief History of the Internet｜Barry M. Leiner, Vinton G. Cerf, David D. Clark, Robert E. Kahn, Leonard Kleinrock, Daniel C. Lynch, Jon Postel, Larry G. Roberts, Stephen Wolff｜Internet Society｜1997｜https://www.internetsociety.org/internet/history-internet/brief-history-internet/
- 関連ノード：新規候補 evt.internet（インターネットとウェブ、level: event、親: evt.digital-revolution）
- 補足：著者はインターネットを作った当事者たちで、当事者の回顧という性格がある。「核戦争に耐えるために作られた」という通説は、バランの研究の動機としては当たるが、ARPANET 自体の目的（研究者による計算資源の共有）とは区別すべきだとされる【未確認：今回のページでは明示的な否定を確認していない】。

## 主張 R3-38
- 内容：ワールド・ワイド・ウェブ（WWW）。1989年3月、CERN のティム・バーナーズ＝リーが最初の提案を書き、1990年11月にロベール・カイユとともに正式な提案にまとめた。1990年末には最初のウェブサーバーとブラウザが CERN で動いた。1991年3月に CERN 内の同僚に公開され、同年8月にインターネットのニュースグループで告知された。1993年初めに NCSA（イリノイ大学）がブラウザ「モザイク」を出し、1993年4月30日に CERN はウェブのソフトウェアを使用料なしで公開した。
- ラベル：事実
- 確信度：high
- 出典：src.cern-short-history-web｜A short history of the Web｜CERN｜閲覧2026-12-06｜https://home.cern/science/computing/the-birth-of-the-web/short-history-web/
- 関連ノード：evt.internet（新規候補）
- 補足：インターネット（ネットワークどうしをつなぐ仕組み、1969〜83年）とウェブ（その上の文書の仕組み、1989〜91年）を混同しないこと。CERN の資料は「パブリックドメイン」ではなく「ロイヤリティ・フリー」と表現している。

## 主張 R3-39
- 内容：2007年1月9日、アップルは Macworld で iPhone を発表した（米国での発売は2007年6月）。電話・タッチ操作の画面の iPod・インターネット端末（HTML メール、Safari ブラウザ、Google マップ）を一体にし、加速度センサーなどを備えていた。
- ラベル：事実
- 確信度：high
- 出典：src.apple-iphone2007｜Apple Reinvents the Phone with iPhone（press release）｜Apple Inc.｜2007｜https://apple.com/newsroom/2007/01/09Apple-Reinvents-the-Phone-with-iPhone/
- 関連ノード：evt.internet（新規候補）、evt.digital-revolution（既存）
- 補足：企業の広報資料なので、機能の事実の確認にのみ使う。「スマートフォンの始まり」は iPhone ではなく、それ以前の BlackBerry や日本の i モード（1999年）などを含めて考えるべきとの見方がある【未確認】。教材では「2007年以降に、ネット接続の主役が携帯端末に移った」という流れとして扱う。

## 主張 R3-40
- 内容：国際電気通信連合（ITU）の推計では、2026年にインターネットを使う人は世界人口の76%、約63億人（2025年の74%・約61億人から増加）で、約20億人がまだオフラインにいる。利用率は高所得国で93%、低所得国で32%。2025年版の推計では、都市部85%・農村部58%、男性77%・女性71%で、5G は世界人口の約55%（高所得国84%、低所得国4%）をカバーし、低・中所得国の約60%ではモバイル通信の料金がまだ手の届かない水準だった。
- ラベル：事実（推計値）
- 確信度：high
- 出典：src.itu-ff2026｜Facts and Figures 2026: More than three-quarters of the world's population are online｜ITU｜2026｜https://www.itu.int/itu-d/reports/statistics/2026/10/13/ff26-internet-use/ ／ src.itu-ff2025-pr｜Facts and Figures 2025（press release, 17 Nov 2025）｜ITU｜2025｜https://www.itu.int/en/mediacentre/Pages/PR-2025-11-17-facts-and-figures.aspx
- 関連ノード：evt.internet（新規候補）、evt.digital-revolution（既存）
- 補足：**時事の数値**。2025年版では高所得国94%・低所得国23%で、2026年版の93%・32%とは改訂（推計方法・データの更新）を含むので、年ごとの差を「伸び」と読まないこと。ITU は利用率95%以上を「普遍的な接続」とみなす。都市・農村、男女の2026年値は今回取得していない。「誰に、どれほど広がったか」の問いに対する最新の答えとして使える。

---

## 担当範囲で見つけた、地図にない重要な概念

1. **戦後の「黄金時代」（evt.golden-age）**：1950〜73年の例外的な成長と、その地域差（R3-01〜R3-03）。evt.japan-postwar と con.welfare-state の共通の親になりうる。
2. **ブレトンウッズ体制とその終わり（evt.bretton-woods-end）**：1944年の制度設計→1971〜73年の崩壊（R3-15）。R1/R2 の国際制度の担当と重なるので、調整が必要。
3. **新自由主義（con.neoliberalism）**：ハイエク・フリードマン、サッチャー・レーガン、IMF 研究者による再評価（R3-18・R3-19）。
4. **発展指向型国家（con.developmental-state）**：日本・韓国・台湾の成長をめぐる国家と市場の論争（R3-10）。
5. **貧困の測り方（con.poverty-measurement）**：国際貧困線、PPP、改定の影響（R3-23・R3-24）。数値リテラシーの教材として重要。
6. **第一次グローバル化（evt.first-globalization）**：19世紀の市場統合とその崩壊（R3-25・R3-26）。
7. **世界の所得格差とエレファント・カーブ（con.global-inequality）**（R3-27・R3-28）。
8. **パケット交換（packet switching）**：インターネットの基礎概念（R3-37）。evt.internet の中に含めてもよい。
9. **逆コース（reverse course）**：占領政策の転換と冷戦の関係（R3-04）。evt.japan-postwar の中で扱う。
10. **スタグフレーションとフィリップス曲線の崩れ**（R3-17）：con.welfare-state の「1970年代の転換」の中で扱う。

## 既存ノードの誤りの疑い

1. **evt.globalization（冷戦後の秩序と経済のグローバル化、「1991年以降」）**：グローバル化は19世紀の第一の波と1945年以降の第二の波からなり（R3-25・R3-26）、「1991年以降」に限ると誤解を招く。冷戦後は「第二の波の加速と地理的な拡大（中国・旧ソ連圏の参加、2001年の中国の WTO 加盟：R3-20）」と書き直すのがよい。出典もない。
2. **evt.digital-revolution（「1970〜2000年代」）**：基礎となる発明はトランジスタ（1947）、集積回路（1958〜59）、ARPANET（1969）にさかのぼり、スマートフォン（2007〜）とインターネット利用の世界的な広がり（2026年に76%）は2000年代以降も続いている（R3-35〜R3-40）。期間を「1947年〜現在」とし、「普及は不均等で、約20億人がオフライン」を加えるべき。出典もない。
3. **evt.cold-war（「冷戦・核兵器・国際機関・脱植民地化」）**：内容の誤りではないが、ブレトンウッズ体制（1944）と国際機関の形成は冷戦（1947年頃〜）より前に始まっており、一つのノードに束ねると因果の順序が見えにくい。経済面の国際制度は別ノード（evt.bretton-woods-end など）に分けることを提案する。
4. **thm.tech-history（「道具・農耕・印刷・産業革命・電化・コンピューターまで」）**：誤りではないが、20世紀の農業技術（緑の革命、R3-32・R3-33）が抜けている。

## 確認できなかった・開けなかったもの（参考）

- IUGS の人新世に関する声明 PDF（既存 src.iugs2024-anthropocene）：許可待ちで取得できず（https://www.iugs.org/_files/ugd/f1fc07_40d1a7ed58de458c9f8f24de5e739663.pdf ）。
- OWID の社会支出の長期データ CSV（Lindert 2004＋OECD SOCX）：許可待ちで取得できず。福祉国家の規模（公的社会支出の対GDP比の推移）の数値は今回入れていない。
- PIIE「What is the Washington Consensus?」：許可待ちで取得できず。
- Britannica「neoliberalism」、国連 WPP2024 のプレスリリース：サイト側のエラーで取得できず。
- マディソン（2001）の期間別成長率の表（表3-1a 相当）：文書が長く、該当箇所まで読めなかった。
- 財閥解体の指定・分割企業数、ドッジ・ライン、1ドル360円、キルビーのノーベル賞、レーガン就任年：今回の出典では未確認。
