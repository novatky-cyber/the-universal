# L0005 教材（前編 lesson_a.md／後編 lesson_b.md）の独立検証

- 検証日：2026-11-29（CLAUDE.md 規則6により §10 の時事は本日時点で再確認）
- 検証者：Verifier（教材の作成に関与していない。成果物・出典・自己申告リストのみを参照）
- 方法：`agents/verifier.md` に従い、出典を実際に開いて照合した（WebSearch で所在を確認し、WebFetch で本文を読んだ）。
- 取得できなかった資料：SEP の Galileo・Kepler の項目、Kant 1784（GHI）、Gordon（IMF F&D 2016 および著者 PDF）、Roy 2000、Nederman、Halperin。いずれも取得の許可が得られなかった。これらに依拠する主張は「未照合」とし、判定と集計からは除いた（末尾の一覧を参照）。

---

## 1. 自己申告リスト（_new_claims_a.md：9件）

| ID | 判定 | 理由 | 修正案（本文にそのまま当てはめる文） | 確認したURL |
|---|---|---|---|---|
| A1（4.6 ジェファーソンの削除） | 修正要 | 内容は原典で確認した（奴隷貿易を非難する条項は、輸入を抑えたことのないサウスカロライナとジョージアに配慮して削られた。北部の代表も奴隷の運び手だったので気まずく感じていた、とも書かれている）。ただし出典タグがなく、sources.json にも登録されていない。 | sources.json に `src.founders-jefferson-notes-1776`（Thomas Jefferson, "Notes of Proceedings in the Continental Congress", Founders Online, https://founders.archives.gov/documents/Jefferson/01-01-02-0160）を登録する。本文は次の文にする。「ジェファーソンの草稿にあった奴隷貿易を非難する一節は大陸会議で削られました。彼の議事の記録は、奴隷の輸入を抑えたことのないサウスカロライナとジョージアに配慮したためで、奴隷を運んで利益を得ていた北部の代表も気まずく感じていたと記しています[[src:founders-jefferson-notes-1776]]。{事実}」 | https://founders.archives.gov/documents/Jefferson/01-01-02-0160 |
| A2（4.6 ラテンアメリカ） | 修正要 | Britannica は「キューバとプエルトリコのスペイン植民地を除くラテンアメリカのすべてが、イベリアの列強の手を離れた」（1808〜1826年）と書いており、内容を支える。出典タグがないので付ける。 | 「1808〜1826年に、キューバとプエルトリコを除くスペイン・ポルトガル領アメリカのすべてがイベリア半島の支配を離れました[[src:britannica-latin-america-independence]]。{事実}」 | https://www.britannica.com/place/Latin-America/The-independence-of-Latin-America |
| A3（独立は奴隷制の廃止を意味しなかった） | 確認済み | つなぎの文。ブラジルは1822年に独立し、廃止は1888年（4.14節、src.brown-brazil-abolition）。本文の他の出典付きの主張から導ける。 | なし | （本文4.14節の出典） |
| A4（4.9 表「初期の機械は職人の改良」） | 根拠不足 | src.allen2011 の要旨には、初期の機械の性格（科学か職人か）について記述がない。アレンの Keynes Lecture（2010）には「産業革命は主に科学ではなく工学の課題だった」「技術者・所有者・運転者が機械を改良した」とある。ただしこの講演は sources.json に未登録で、「職人」という語も原文とずれる。 | 表の反論欄を「初期の発明の多くは科学より技術者の試行錯誤と改良によった（アレン）」とし、出典に Allen, "The British Industrial Revolution in Global Perspective"（Keynes Lecture, Proceedings of the British Academy 167, 2010, https://www.thebritishacademy.ac.uk/documents/2079/pba167p199_0.pdf）を登録して付ける。登録しない場合は「（反論の典拠は今回未確認）」と明記する。 | https://ehs.org.uk/article/why-the-industrial-revolution-was-british-commerce-induced-invention-and-the-scientific-revolution1/ ／ https://www.thebritishacademy.ac.uk/documents/2079/pba167p199_0.pdf |
| A5（4.11 子どもの労働のピーク） | 確認済み | ハンフリーズ序章：家族と地域の条件をそろえると、就労率のピークと就労開始年齢の最低は1800〜1830年代。初期の工場が新しい頂点か、家内工業の延長かは論争中。要約として妥当。 | 可能なら文末に [[src:humphries2010]] を付ける。 | https://assets.cambridge.org/97805218/47568/excerpt/9780521847568_excerpt.htm |
| A6（4.15 1911年・約40年） | 修正要 | 1911年は src.mofa-shiryo-1911 で確認した（1911年2月21日に新日米通商航海条約に調印し、続く欧州諸国との新条約で関税自主権の回復に成功）。しかしタグは mofa-treaty-revision-1894 だけで、1911年の典拠が付いていない。また「約40年」は、1858年の締結から数えると53年で合わない（交渉の開始から数えた年数とも読める）。 | 「1858年の条約から1911年の関税自主権の回復まで、改正には半世紀以上かかりました[[src:mofa-treaty-revision-1894]][[src:mofa-shiryo-1911]]。{事実}」 | https://www.mofa.go.jp/mofaj/ms/da/page25_001749.html |
| A7（課す側にも／南京条約と同じ「型」） | 確認済み | 解釈のつなぎ。片務的な領事裁判権と協定関税（bunka-ansei-treaty）、南京条約と追加条約の領事裁判権・最恵国待遇（britannica-treaty-nanjing）、下関条約の翌年に日本が領事裁判権を得たこと（naj-shimonoseki）から導ける。 | なし | （本文の出典） |
| A8（マラーガ学派の人名を2人に省略） | 確認済み | SEP は4人（トゥースィー、ウルディー、シーラーズィー、イブン・シャーティル）を挙げる。「ら」を付けており省略は許容できる。伝わった経路を説明していない点も SEP と一致する。 | なし | https://plato.stanford.edu/archives/win2022/entries/copernicus/ |
| A9（§2 年表SVG） | 修正要 | 41点の年代と帯の位置を目盛り（1年＝0.333）で照合し、本文・出典と矛盾はなかった。ただし次の3点を直す。①「1701 英国がキャラコ輸入を禁止」は本文に記述がなく（主張 I23 にのみある）、図の注記「年代は本文の出典による」と合わない。また禁止されたのは捺染キャラコなどで、白綿布は1721年まで輸入できた（Broadberry & Gupta）。②「1750 世界の工業生産の24.5%」は粗い推計なのに、留保が図で落ちている。③「エンゲルスの休止」の帯は1800〜1840年だが、本文4.11節の数値は1780〜1840年で、時期の表記が節によって違う（4.11節「19世紀前半」、6.4節「およそ1800〜40」）。 | ①ラベルを「1701 捺染キャラコの輸入禁止」に改め、本文4.11節に次の一文を加える。「1701年には捺染したキャラコなどインド綿布の一部の輸入が禁じられ、保護措置は形を変えて1774年まで続きましたが、抜け道が多く効果は中立的だったとされます[[src:broadberry-gupta-gehn]]。{論争}」②ラベルを「1750 世界の工業生産の24.5%（推計）」「1880 2.8%（推計）」にする。③帯のラベルを「エンゲルスの休止（およそ1800〜40）」とし、4.11節の第2文を「アレンはこの停滞期（およそ1800〜40年）を「エンゲルスの休止」と呼び」とする。 | https://www.lse.ac.uk/Economic-History/Assets/Documents/Research/GEHN/GEHNConferences/conf6/Conf6-BroadberryGupta.pdf |

## 2. 自己申告リスト（_new_claims_b.md：30件）

| ID | 判定 | 理由 | 修正案 | 確認したURL |
|---|---|---|---|---|
| B1 | 確認済み | つなぎの解釈。Broadberry ら・Bassino らの要旨と整合する。 | なし | https://www.economics.ox.ac.uk/node/1345401 |
| B2（5.1 幅の理由） | 修正要 | 原典の仮定は「一家族の人数」ではない。「紡ぎ手一人が自分だけを養うか、もう一人も養うか」の仮定（A＝28.5%、B＝18.6%）で、紡ぎ手以外の家族は5人とおいている。原典は、Bagchi の18.6%という合計値には誤りがある可能性も指摘している。 | 「1809〜13年の値の幅は、紡ぎ手一人が何人を養っていたかの仮定の違いによります（著者は低い方の仮定 B をより妥当とみています）[[src:clingingsmith-williamson2004]]。」 | https://www.nber.org/system/files/working_papers/w10586/w10586.pdf |
| B3 | 確認済み | 解釈として妥当。フラウドは、所得が上がっても、成長する工業都市の生活環境と病気が栄養状態を下げた可能性を挙げる。ラベルを付ける。 | 文末に {理論} を付ける。 | https://www.nber.org/papers/h0108.pdf |
| B4 | 確認済み | 自伝を書くには読み書きと成人までの生存が必要で、論理的に導ける。 | 文末を「〜生き延びた人です（教材の推論）。」とする。 | （論理） |
| B5 | 確認済み | 方法上の注意。原表（石井2024の表4）は「長野・片倉組？」「長野・林国蔵？」と「？」を付けており、根拠がある。 | なし | https://worldheritage.pref.gunma.jp/whc/wp-content/uploads/2024/03/d3eb3978f4d380d4ac61a093d216c079.pdf |
| B6 | 確認済み | TNA は請求が労働の種類と見積もった価値で分類されたと説明し、Heblich らは補償の記録を使っている。 | なし | https://www.nationalarchives.gov.uk/explore-the-collection/explore-by-time-period/georgians/1833-abolition-of-slavery-act-and-compensation-claims/ ／ https://www.princeton.edu/~reddings/papers/SBIR_Paper.pdf |
| B7 | 確認済み | HRV 論文の脚注3が「奴隷貿易の利益」（約0.5%）と「奴隷所有の利益」（Solow、約5%）を区別しており、解釈を支える。 | なし（出典の付け替えは本文 C41 を参照） | 同上 |
| B8（ハイチの完済年） | 修正要 | BnF を開くと、独立の負債そのものの完済は1878年、1825年の借款の完済は1887〜88年、1875年の借款の完済は1921〜22年だった。Britannica の「1887年まで」は1825年の借款の返済と一致し、「何を数えたか」の推論は BnF の記述で裏づけられる。本文の表と演習はこの一致を落としている。 | 5.8節の表の右欄：「完済の年は数える対象で変わる。BnF は独立の負債を1878年、1825年の借款を1887〜88年、1875年の借款を1921〜22年とし、UN News は1947年とする」。付録A 9-2(2) の注記：「完済の年は、何を含めるかで1878年（負債本体）・1887〜88年（1825年借款）・1921〜22年（1875年借款）・1947年（UN News）と資料により異なる」。 | https://heritage.bnf.fr/france-ameriques/en/haiti-independence-debt-article ／ https://www.britannica.com/topic/Haitian-Revolution ／ https://news.un.org/en/story/2025/04/1162406 |
| B9 | 確認済み | 29.3÷12.2＝2.40。原典の幅（1220万〜2930万）と一致する。 | なし | https://par.nsf.gov/servlets/purl/10088875 |
| B10 | 確認済み | 教材の見立てであることを §0 で明示しており、{論争} も適切。 | なし | — |
| B11 | 確認済み | 教材の整理として妥当。 | なし | — |
| B12（6.2「英国の先行は長くは続かなかった」） | 根拠不足 | Broadberry & Irwin の要旨は「1840年までに米国は工業、とくに製造業で労働生産性の大きな先行をすでに持っていた」と書く。英国がそれ以前に米国より先行していたことは示しておらず、「先行が短かった」という解釈は出典から導けない。 | 小見出しを「**先行は限られていた**」に改める。本文：「ブロードベリーとアーウィンによれば、米国は1840年にはすでに製造業の労働生産性で英国を大きく上回っており、経済全体でも1890年代に決定的に追い抜きました[[src:broadberry-irwin2006]]。{事実} 英国が最先端だったと言えるのは、指標と部門によっては思われているより狭い範囲です（教材の見立て）。」 | https://www.nber.org/papers/w10364 |
| B13 | 確認済み | Mount は、Fogel & Engerman（高収益で拡大）、Blackburn（自然消滅説を退ける）、Holt（「不採算でなく不人気」）を紹介しており、見立てを支える。 | なし | https://www.aaihs.org/capitalism-and-slavery-reflections-on-the-williams-thesis/ |
| B14 | 確認済み | アレンの系列（1840年まで停滞、その後は賃金が生産を上回って伸びる）からの整理で、「教材の整理」と明示している。 | なし | https://www.nuffield.ox.ac.uk/Users/Allen/engelspause.pdf |
| B15 | 確認済み | ドーントンの講義の問い（誰が得をしたか）そのもの。 | なし | https://www.gresham.ac.uk/sites/default/files/transcript/2023-04-04-1800_DAUNTON-T.pdf |
| B16（6.6 エジプトの「工業化の後に従属」） | 修正要 | 両方の事実は確認した。Panza & Williamson は、ムハンマド・アリー（1805〜49）の国家主導の政策は1840年以降に弱まり、彼の死後に消えたとする。BnF は、運河の建設費の半分を負担したエジプトが債務を膨らませ、1875年にイスマーイールが株44%を英国に売ったとする。ただし本文の文は、二つの別々の統治期を一つの因果の連なりのように読ませる。 | 「前編4.15節のムハンマド・アリーの工業化政策は1840年代に後退しました。その後の副王イスマーイールの時代には、運河の建設費などで膨らんだ借金が、英国への株の売却という従属につながりました。」 | https://repec.cepr.org/repec/cpr/ceprdp/DP9363.pdf ／ https://heritage.bnf.fr/bibliothequesorient/en/suez-canal |
| B17 | 確認済み | 解釈。太平天国の推定死者約2000万人（Britannica）から導ける。 | なし（ただし直前の文は C52 を参照） | https://www.britannica.com/event/Taiping-Rebellion |
| B18 | 確認済み | ノーベル財団の解説は「科学革命」をひとまとまりの時期として使い、モキイアの説明の柱にしている。 | なし | https://www.nobelprize.org/uploads/2025/10/popular-economicsciences2025-1.pdf |
| B19 | 確認済み | Cambridge のページで第7章「Mass-Producing Traditions: Europe, 1870–1914」を確認した。 | なし | https://www.cambridge.org/core/services/aop-cambridge-core/content/view/05B9EDFC0304BE3F5D704BB66B286710/9781107295636c1_p1-14_CBO.pdf/introduction_inventing_traditions.pdf |
| B20 | 確認済み | Britannica（世界システム論）に、フランクは貧しい地域が単に遅れているのではなく、その低開発は工業化した中核の経済力から生じると論じた、とある。批判関係を書かず並べるだけにした判断も適切。 | なし | https://www.britannica.com/topic/world-systems-theory |
| B21 | 確認済み | 教材の方針の表明。 | なし | — |
| B22 | 確認済み | Britannica（ウェストファリア）の「国際関係論の一部の研究者」、Vartija、ノーベル財団の解説と整合する。 | なし | 上記各URL |
| B23 | 確認済み | 一般的な推論で、「なぜ決まらないか」の説明として妥当。 | なし | — |
| B24 | 確認済み | 「教材の見方」と明示している。 | なし | — |
| B25 | 確認済み | ベルリン会議にアフリカの代表がいなかったこと（WHE）、共同宣言の交渉にヘレロ・ナマの代表が「意味のある参加」をしていなかったというアムネスティの批判から導ける。 | なし | https://www.worldhistory.org/Berlin_Conference_1884-5/ ／ https://www.amnesty.org/en/latest/news/2025/10/namibia-germany-must-deliver-reparatory-justice-for-its-brutal-colonial-past/ |
| B26 | 確認済み | 独外務省の声明の "from today's perspective" に基づく解釈。 | なし | https://www.auswaertiges-amt.de/en/newsroom/news/-/2463598 |
| B27（§10 2026年の報道） | 修正要 | 古くなっている。①日付は分かる。演説は2026年4月8日の第2回施政方針演説（The Namibian／allAfrica 2026-04-08）。②「最終段階」という語は原文にない（"nearing a conclusion"）。③その後の状況：2026年6月15日の New Era はまだ締結されていないと報じ、独外務省の国別ページ（2026-03-30付）は「交渉は継続中」とする。2026年半ばの The Namibian の寄稿も未採択とする。2026年11月29日までに、締結・議会承認の報道は見つからなかった。 | §10 の該当部分を次に差し替える。「2026年4月8日の施政方針演説で、ナミビアのナンディ＝ンダイトゥワ大統領は、首長らの協議の場と技術作業部会による共同宣言の見直しが大詰めを迎え、近く議会に提出し、年内の決着を目指すと述べました[[src:allafrica2026-namibia]]。{事実} ただし2026年6月の報道でも両政府はなお最終合意に向けた作業中とされ[[src:newera2026-namibia]]、2026年11月29日時点で、締結や議会承認を伝える報道は確認できませんでした。{未知}」（`src.newera2026-namibia`＝New Era "Genocide: Germany willing to apologise", 2026-06-15, https://neweralive.na/genocide-germany-willing-to-apologise/ を登録する） | https://allafrica.com/stories/202604090063.html ／ https://futuremedianews.com.na/2026/04/08/president-says-genocide-reparations-deal-near-conclusion/ ／ https://neweralive.na/genocide-germany-willing-to-apologise/ ／ https://www.auswaertiges-amt.de/en/aussenpolitik/laenderinformationen/namibia-node/namibia-209094 ／ https://www.namibian.com.na/the-namibian-and-german-governments-post-colonial-colonialism/ |
| B28 | 確認済み | 反実仮想の推論として妥当。 | なし | — |
| B29 | 確認済み | ギリン（成功した技術だけを見る偏り、ニジェール遠征）、アドワから導ける演習の考え方。 | なし | https://eprints.whiterose.ac.uk/163482/3/Science-on-the-Niger%202017%202%20clean%20copy.pdf |
| B30 | 確認済み | 富岡は官営の模範工場（bunka）、長野・諏訪の長時間労働（石井）から導ける解釈。 | なし | （本文の出典） |

## 3. 本文からの抽出照合（前後編、数値・年代・固有名詞・引用を含む主張）

| ID | 該当箇所（引用） | 判定 | 理由 | 修正案 | 確認したURL |
|---|---|---|---|---|---|
| C01 | 4.1「1789年や1812年…1845年にはエンゲルス…1884年刊行のトインビーの講義録」 | 確認済み | Combe（1789）、Southey（1812）、Engels（1845）、Toynbee（1884）。OpenLearn はトインビーを造語者としていない。 | なし | https://www.open.edu/openlearn/history-the-arts/history/social-economic-history/the-origins-the-idea-the-industrial-revolution |
| C02 | 4.1 クズネッツの①〜⑥、「世界人口の約4分の3」 | 確認済み | 講演本文の六つの特徴と一致。⑥の "three-quarters of world population" も一致。 | なし | https://www.nobelprize.org/prizes/economic-sciences/1971/kuznets/lecture/ |
| C03 | 4.1「1820年以降…約13.7倍」、5.1「169を超える国」 | 確認済み | RUG は「1271%の増加」（＝約13.7倍）、「1820年以後にのみ加速」、"over 169" と書く。留保も保たれている。 | なし（5.1の「OWID の表示は2011年の国際ドル」はこの出典では確認できない。出典を付けるか、括弧を削る） | https://www.rug.nl/ggdc/blog/the-maddison-project-new-2023-update-illuminates-origins-of-modern-economic-growth?lang=en |
| C04 | 4.2「主な動機を…エカント」「1600年の時点で…公式の立場はなかった」 | 確認済み | SEP と一致する。ラベル（{理論}／{事実}）も適切。 | なし | https://plato.stanford.edu/archives/win2022/entries/copernicus/ |
| C05 | 4.2 マラーガ学派「どの経路で届いたかは説明していません」 | 確認済み | SEP は4人を挙げるが、伝わった経路は説明しない。 | なし | 同上 |
| C06 | 4.2 プリンキピア「単一で最も重要な著作」、大陸での受容「1730年代末〜1750年代」、「1740〜1800年に…オイラー」、錬金術・神学 | 確認済み | SEP と一致する。 | なし | https://plato.stanford.edu/ENTRIES/newton/ |
| C07 | 4.3「1660年11月28日…1662年に勅許状…Nullius in verba」 | 確認済み | 王立協会の沿革と一致する。 | なし | https://www.royalsociety.org/about-us/who-we-are/history/ |
| C08 | 4.3「論文の審査（refereeing）は1832年に始まった」 | 確認済み | 同上（"Refereeing of scientific papers began in 1832"）。 | なし。ただし src.royalsociety-phil-trans-history の書誌は壊れている（§5 の2） | 同上 |
| C09 | 4.15「富岡の約10時間20分…片倉組（表では推定）は約14時間05分…諏訪では「毎日平均十五時間を下らない」」 | 修正要 | 数値（10.20、14.05、「？」付き）は原表と一致する。ただし諏訪の引用は、原文「毎日平均十五時間を下らさるべし」を現代語に直したものを「」に入れている。引用の書き換えに当たる。 | 「諏訪では「毎日平均十五時間を下らさるべし」（十五時間を下らないだろう）とされました」 | https://worldheritage.pref.gunma.jp/whc/wp-content/uploads/2024/03/d3eb3978f4d380d4ac61a093d216c079.pdf |
| C10 | 4.15「1909年の製糸業の職工の約95%は女工」「結核が出身地に持ち帰られ」 | 確認済み | 石井2024と一致する。 | なし | 同上 |
| C11 | 5.4「紡績629人、織物241人、生糸189人」 | 確認済み | 石原修の帰郷者1万人当たり死亡者と一致する。 | なし | 同上 |
| C12 | 4.6「1789年の人口は約50万人の奴隷…それぞれ数万人…（資料によって内訳が異なる）」 | 確認済み | Britannica は約50万・3.2万・2.4万、BnF は白人約3万・自由有色人約3万とする。留保も適切。 | なし | https://www.britannica.com/topic/Haitian-Revolution ／ https://heritage.bnf.fr/france-ameriques/en/haiti-independence-debt-article |
| C13 | 4.6「1791年8月…1793年…1801年12月…1804年1月1日」 | 確認済み | Britannica と一致する。 | なし | https://www.britannica.com/topic/Haitian-Revolution |
| C14 | 4.6「1億5000万フラン…歳入の約15%、ハイチの歳入の少なくとも10倍…1838年に9000万フラン…1921〜22年」 | 確認済み | BnF と一致し、「少なくとも」も保たれている。ただし「関連する借款」は1875年借款のことで、B8 の修正に合わせて「1875年の借款の返済は1921〜22年まで」とするとよい。 | （任意）「1875年の借款の返済は1921〜22年まで続きました」 | https://heritage.bnf.fr/france-ameriques/en/haiti-independence-debt-article |
| C15 | 4.6「Britannica の本文の数字（1億フラン、1887年まで）」 | 確認済み | Britannica は "100 million francs"、返済は1887年まで。 | なし | https://www.britannica.com/topic/Haitian-Revolution |
| C16 | 4.7 ウェストファリア：オランダ・スイス、同盟権、1806年、「国際関係論の一部の研究者」 | 確認済み | Britannica と一致する。{論争} も適切。 | なし | https://britannica.com/event/Peace-of-Westphalia |
| C17 | 4.8 クラフツ「0.01%…0.02%…0.20%…0.38%…1830年頃…0.68%ポイント」 | 確認済み | Table 7 と本文に一致する。 | なし | https://www.lse.ac.uk/asset-library/information/wp7503.pdf |
| C18 | 4.11「1769年…石炭の消費をおよそ3分の2減らしました」 | 確認済み | Science Museum：1769年1月5日に特許、"burned 2/3rds less coal"。 | なし | https://blog.sciencemuseum.org.uk/james-watt-and-the-separate-condenser |
| C19 | 4.11「英国の賃金はインドのおよそ4倍で、綿布の最大の輸出国はインドでした」 | 修正要 | 4倍は確認した。しかし原典はインドを「世界の主要な綿布の生産国で、大きな輸出をしていた」と書いており、「最大の輸出国」とは順位づけていない。 | 「…英国の賃金はインドのおよそ4倍で、インドは綿布の世界の主要な生産国であり、大きな輸出をしていました」 | https://www.lse.ac.uk/Economic-History/Assets/Documents/Research/GEHN/GEHNConferences/conf6/Conf6-BroadberryGupta.pdf |
| C20 | 4.11「1790年代初め…1830年頃以降（少なくとも一部の製品で）…少なくとも1860年代まで」 | 確認済み | 原典と一致し、留保も保たれている。 | なし | 同上 |
| C21 | 4.11 ベッカート「1861年までに綿工業が世界で最も重要な製造業」 | 確認済み | Harvard WCFIA の転載記事と一致する。 | なし | https://www.wcfia.harvard.edu/publications/empire-cotton-0 |
| C22 | 4.11「1780〜1840年…約46%…約12%…1840〜1900年…約90%…約123%」「利潤率が約2倍」 | 確認済み | アレン2009と一致する。 | なし | https://www.nuffield.ox.ac.uk/Users/Allen/engelspause.pdf |
| C23 | 5.2 表「ファインスタインの実質賃金の系列」「年0.63%…年0.00%」 | 修正要 | 数値は一致する。ただし図1の系列は、アレンがファインスタインの肉体労働者の系列を修正し、俸給・自営を含めるため14%引き上げたもので、そのままの系列ではない。 | 使った史料の欄を「ファインスタインの実質賃金の系列（アレンが全労働者向けに修正）」にする。 | 同上 |
| C24 | 4.11「1820〜39年生まれ（約173cm）…1840〜59年生まれ（約171cm）…1860〜79年生まれ（約172cm）」 | 修正要 | 原典の表は1840〜59年生まれを1.72m、本文は171cmとしており、資料の中で値が揺れている。5.3節は「約171〜172cm」としており、前編と後編で書き方が違う。 | 4.11節を「1840〜59年生まれ（約171〜172cm）で下がり」に統一する。 | https://www.nber.org/papers/h0108.pdf |
| C25 | 5.3「1800〜19年生まれ約171cm…子どもの身長も1840年代から1870年代に下がり、米国の白人にも似た低下」 | 確認済み | 原典と一致する（米国の低下は1830年代の出生から始まり、谷は1880年代）。 | なし | 同上 |
| C26 | 4.11「600を超える…1800〜1830年代…父親のいない家庭の子どもほど早く」 | 確認済み | 序章と一致する（原典は「親を失った子」）。 | なし | https://assets.cambridge.org/97805218/47568/excerpt/9780521847568_excerpt.htm |
| C27 | 4.11「9歳未満の就労を禁じ、9〜13歳は1日9時間まで…4人の監督官」 | 確認済み | TNA と一致する。 | なし | https://www.nationalarchives.gov.uk/education/resources/1833-factory-act/ |
| C28 | 4.12「合成染料の世界市場の約85〜90%を占めました」 | 修正要 | 原典は "as much as 85-90 percent"。上限の推計という留保が落ちている。 | 「…合成染料の世界市場の最大85〜90%ほどを占めました」 | https://faculty.wcas.northwestern.edu/jmokyr/Rosenberg-Hall2.pdf |
| C29 | 4.12「1870〜1914年に西洋の乳児死亡率はおよそ半分…病原菌説と上下水道の分離」 | 確認済み | "declined by about 50%"。飲み水と下水の分離が明記されている。病原菌説との因果は著者の含意。 | なし | 同上 |
| C30 | 4.12「パール街発電所…1882年9月4日…中央発電所方式の…原型」 | 確認済み | ETHW と一致する。 | なし | https://ethw.org/Milestones:Pearl_Street_Station,_1882 |
| C31 | 4.13「約10%…約90%…エチオピアとリベリアだけ（面積の概数）」 | 確認済み | Britannica と一致する。 | なし | https://britannica.com/event/Scramble-for-Africa |
| C32 | 4.13「14か国…アフリカの代表は一人も…「実効的占有」…国境線を直接引いたわけではありません」 | 確認済み | WHE と一致する。 | なし | https://www.worldhistory.org/Berlin_Conference_1884-5/ |
| C33 | 4.13／5.8 コンゴ「1885〜1908」「約2000万→約800万人（言われる）」 | 確認済み | Britannica の "is said to have declined" の留保が5.8節で保たれている。 | なし | https://www.britannica.com/place/Congo-Free-State |
| C34 | 4.13 アドワ「1896年3月1日…近代的な火器…同年、保護国の主張を取り下げ」、5.5 ウッチャリ条約第17条 | 確認済み | Britannica と一致する（1896年10月のアディスアベバ条約）。 | なし | https://www.britannica.com/event/Battle-of-Adwa |
| C35 | 4.13／5.1「1750年24.5%、1800年19.7%、1830年17.6%、1880年2.8%、1913年1.4%」 | 確認済み | 原典 Table 3 と一致する。4.13節の {論争} は原因の解釈に掛かっており適切。原典は「粗い」とは書かないが、限界を自ら示している。 | なし | https://www.nber.org/system/files/working_papers/w10586/w10586.pdf |
| C36 | 5.1「ビハール…約18.6〜28.5%、1901年に8.5%」 | 確認済み | 原典と一致する（幅の理由は B2）。 | B2 を参照 | 同上 |
| C37 | 4.13／5.8「5000万人超…インド1220万〜2930万、中国1950万〜3000万、ブラジル約200万」 | 確認済み | Singh ら2018と一致する（Davis 2001 による推定）。 | なし | https://par.nsf.gov/servlets/purl/10088875 |
| C38 | 4.14「1831年のクリスマス…サミュエル・シャープ…約6万人…廃止法の成立を早めた」 | 確認済み | TNA の "accelerated the passing" と一致する。{理論} も適切。 | なし | https://www.nationalarchives.gov.uk/education/students/videos/spotlight-on/spotlight-on-baptist-war/spotlight-on-baptist-war-video-transcript/ |
| C39 | 4.14「総額2000万ポンドは英国政府の1833年の総支出の約40%に当たり、奴隷にされていた人々は何も受け取りませんでした[[src:tna-1833-abolition]]」 | 根拠不足 | TNA の該当ページ（旧版・新版とも）には2000万ポンドも40%も書かれていない（6歳以上の年季奉公、1838年の解放、所有者への補償は確認できる）。数値は Full Fact（1833年の政府総支出4880万ポンドの約40%）と UCL LBS の説明にある。 | 「…補償は所有者にだけ支払われ[[src:tna-1833-abolition]]、総額2000万ポンドは英国政府の1833年の総支出（約4880万ポンド）の約40%に当たり、奴隷にされていた人々は何も受け取りませんでした[[src:fullfact-slavery-loan]]。{事実}」 | https://www.nationalarchives.gov.uk/explore-the-collection/explore-by-time-period/georgians/1833-abolition-of-slavery-act-and-compensation-claims/ ／ https://fullfact.org/economy/slavery-abolition-act-loan/ ／ https://www.ucl.ac.uk/impact/case-studies/2014/dec/engaging-legacies-british-slave-ownership |
| C40 | 4.14／5.6／9-1「約3.5%」、5.6「対象はイングランドとウェールズ」「地価が上がった」 | 修正要 | 3.5%とイングランド・ウェールズは本文で確認した（要旨は「約10年分の成長」と書く）。ただし原典の指標は「不動産の価値」（課税評価額など）で、地価に限らない。 | 5.6節：「…製造業の割合・綿工場の数・不動産の価値が上がったことを示しました」 | https://www.princeton.edu/~reddings/papers/SBIR_Paper.pdf ／ https://www.nber.org/papers/w30451 |
| C41 | 5.6 表「従来の推計…GDPの約0.5%[[src:engerman1972]]」「ソロウ…約5%（国内投資の約80%）[[src:engerman1972]]」 | 根拠不足 | Engerman 1972 の要旨と抜粋にこの数値はない。そもそも1972年の論文は、ソロウの1985・1993年の推計を載せられない。数値は Heblich, Redding & Voth の脚注3（「従来の推計」約0.5%、Solow 1993 の約5%・国内投資の約80%）にある。 | 二つの行の出典をどちらも [[src:heblich-redding-voth2022]] に替え、ソロウの行を「ソロウ（1993、HRV論文による）」とする。Engerman 1972 は、本文で「エンガーマン（1972）は奴隷貿易の利益と英国の資本形成を比べて検証した」と述べる箇所にだけ使う。 | https://www.princeton.edu/~reddings/papers/SBIR_Paper.pdf ／ https://cambridge.org/core/journals/business-history-review/article/slave-trade-and-british-capital-formation-in-the-eighteenth-century-a-comment-on-the-williams-thesis/D1227290775CAA84BB4C468412BB2B92 |
| C42 | 4.14／5.6 エルティスとエンガーマン「とりわけ大きくはなく…結びつきも強くなかった」 | 確認済み | 要旨の "not particularly large…nor…stronger growth-inducing ties" と一致する。 | なし | https://econpapers.repec.org/RePEc:cup:jechis:v:60:y:2000:i:01:p:123-144_02 |
| C43 | 6.3 フォーゲルとエンガーマン（1974）、ブラックバーン、ホルト（1992）「不採算でなく不人気」 | 確認済み | Mount と一致する。 | なし | https://www.aaihs.org/capitalism-and-slavery-reflections-on-the-williams-thesis/ |
| C44 | 6.3「77%、フランスの90%、ロシアの92%…380万俵…ほぼゼロ」 | 確認済み | WCFIA の記事と一致する。 | なし | https://www.wcfia.harvard.edu/publications/empire-cotton-0 |
| C45 | 6.3 オルムステッドとロード「3冊が史料の扱いを誤り」 | 確認済み | 要旨（Beckert、Johnson、Baptist の3冊）と一致する。 | なし | https://econpapers.repec.org/RePEc:eee:exehis:v:67:y:2018:i:c:p:1-17 |
| C46 | 6.4「およそ100年近く」「1840〜1900年の賃金の上昇は労働者の組織化…があってから」 | 確認済み | 書評の "almost a hundred years"、"as…workers organized" と一致する。 | なし | https://www.imf.org/en/publications/fandd/issues/2023/09/book-live-long-and-prosper-loungani |
| C47 | 6.5「約15〜18%から…約10%…66%から…10%…11%から62%」 | 確認済み | ドーントンの講義録と一致する。 | なし | https://www.gresham.ac.uk/sites/default/files/transcript/2023-04-04-1800_DAUNTON-T.pdf |
| C48 | 6.5「年約3000万ポンド」「58.5%…20.8%」「オファーは…海軍は必要だった」「流出は否定しがたいが説明は単純すぎる」 | 確認済み | 同上（58.5%は帝国関連企業。外国企業は50.9%）。 | なし | 同上 |
| C49 | 6.5 CW「1810〜60年頃…グローバル化の衝撃…1815年以前の…資金の移転は大きかったが主因ではない」 | 確認済み | 原典と一致する（移転はピーク時でも英国の工業生産の2%未満）。 | なし | https://www.nber.org/system/files/working_papers/w10586/w10586.pdf |
| C50 | 6.6「145人中130人が発病し、40人が熱病で死亡…当時の報告」 | 確認済み | M'William（1843）の報告として Gillin が引く。 | なし | https://eprints.whiterose.ac.uk/163482/3/Science-on-the-Niger%202017%202%20clean%20copy.pdf |
| C51 | 6.6「10,721海里から6,260海里…約半分を負担…1875年に…株44%」 | 確認済み | BnF と一致する。 | なし | https://heritage.bnf.fr/bibliothequesorient/en/suez-canal |
| C52 | 6.6「郷紳を組織した曽国藩の軍と西洋式の常勝軍に1864年に鎮圧されるまでに、約2000万人が死んだと推定」 | 修正要 | 1853年3月の南京占領、1864年7月の陥落、推定約2000万人は Britannica で確認した。しかし Britannica は常勝軍を1860年の上海防衛で挙げるだけで、1864年の鎮圧の担い手にはしていない（鎮圧の主力は曽国藩）。出典の範囲を超えている。 | 「…太平天国の運動が1853年に南京を占領し、曽国藩が組織した軍に1864年に南京を落とされるまでに（上海の防衛には西洋式の常勝軍も加わりました）、約2000万人が死んだと推定されます[[src:britannica-taiping]]。{事実}」 | https://www.britannica.com/event/Taiping-Rebellion |
| C53 | 6.2「スペインの国債金利は17世紀末の約7〜8.5%から18世紀後半に約4%へ下がり、1800年頃には英国並み」 | 修正要 | 原典は、17世紀末が7.4〜8.6%（ザモラ大聖堂参事会の juros を代理指標とした値）、18世紀半ば〜後半が約4.1〜4.3%、1790年代末のアムステルダムで3.5〜5%（英国並み）とする。数値の丸め方がずれ、代理指標だという留保も落ちている。 | 「スペインの借入の利回り（代理指標）は17世紀末の約7.4〜8.6%から18世紀後半に約4%へ下がり、1790年代末のアムステルダムでは英国並みの3.5〜5%で借りられました[[src:irigoin-grafe2012]]。」 | https://www.lse.ac.uk/asset-library/information/wp164.pdf |
| C54 | 6.2「米国は1840年までに製造業の労働生産性で英国を上回り、経済全体でも1890年代に決定的に追い抜き」 | 確認済み | 要旨と一致する（ただし解釈の文は B12 を参照）。 | B12 の文に合わせる | https://www.nber.org/papers/w10364 |
| C55 | 4.10／6.1 ブロードベリーら「ポメランツらが言うより早いが、昔のヨーロッパ中心の説よりは遅い」 | 確認済み | 要旨と一致する。 | なし | https://www.economics.ox.ac.uk/node/1345401 |
| C56 | 4.10／6.1 バッシーノら「一貫して…低かった」「プラスの趨勢成長」「アジア内の小分岐」「最も活力のあった…」 | 確認済み | 要旨と一致する。 | なし | https://econpapers.repec.org/RePEc:eee:exehis:v:72:y:2019:i:c:p:1-22 |
| C57 | 6.7 セコード「冷戦期のヨーロッパで作られたという通説を誤り…第一次大戦後のアメリカで、女性の権利・人種平等・平和」 | 確認済み | 要旨は、両大戦間のアメリカの社会改革の議論から生まれ、女性の権利・人種平等などの進歩的な目的を支え、第二次大戦後にその目的が捨てられたとする。「平和」は要旨の範囲では確認できなかった。 | （任意）「女性の権利・人種平等など進歩的な目的を支える物語として」 | https://www.repository.cam.ac.uk/items/3f369946-e75d-46a5-ae1f-83a6730a6aea |
| C58 | 4.5／5.7／6.8 ヴァルティヤ「おそらく今日最も広くみられる」、ヒュームの脚注1748／1753〜54、ベルナスコーニ、ミルズ、クラインゲルト | 確認済み | 原文は "arguably the most prevalent today" で、訳として妥当。他も一致する。 | なし | https://dspace.library.uu.nl/bitstream/handle/1874/437074/Bloomsbury_History_Theory_and_Method_-_The_Historiography_of_Race_in_Enlightenment_Thought.pdf?sequence=1 |
| C59 | 6.9 ティリー「900〜1000年ごろの1000以上から20世紀の約30」「資本化された強制」「国家が戦争を作り」、書評の批判 | 確認済み | Stuurman の書評と一致する。 | なし | https://www.cambridge.org/core/services/aop-cambridge-core/content/view/FE766D6C81CAC57EB278C164AE67DF70/S0020859000113410a.pdf/millennium_of_european_state_formation.pdf |
| C60 | 6.9 ホブズボーム「19世紀後半〜20世紀…1932年」 | 確認済み | Cambridge と一致する。 | なし | https://www.cambridge.org/core/services/aop-cambridge-core/content/view/05B9EDFC0304BE3F5D704BB66B286710/9781107295636c1_p1-14_CBO.pdf/introduction_inventing_traditions.pdf |
| C61 | 6.11「明治8年（1875）…72人で、留学生の帰国に伴って減りました」 | 確認済み | 学制百年史「八年には七二人」と一致する。 | なし | https://www.mext.go.jp/b_menu/hakusho/html/others/detail/1317601.htm |
| C62 | 6.11 ユネスコ2021「意に反して連れてこられ」 | 確認済み | 44 COM 7B.30（2021）6(b) と一致する。 | なし | https://whc.unesco.org/en/decisions/7748 |
| C63 | 6.12「2024年3月…賛成4、反対12、棄権3、ほかに3人が投票せず…1950年ごろ」 | 確認済み | IUGS 声明と一致する。 | なし | https://www.iugs.org/_files/ugd/f1fc07_40d1a7ed58de458c9f8f24de5e739663.pdf?index=true |
| C64 | 6.12 ルイスとマスリン「1610年…1964年」 | 確認済み | 要旨と一致する（理由の詳細は本文の記述。要旨では未確認）。 | なし | https://pubmed.ncbi.nlm.nih.gov/25762280/ |
| C65 | 4.15 バウリング条約「関税を一律3%…領事裁判権…侵攻と植民地支配を避け」 | 確認済み | Britannica と一致する。 | なし | https://www.britannica.com/print/article/76293 |
| C66 | 4.15「ムハンマド・アリー（在位1805〜49）…30近い紡績工場…1838年の英土通商条約…1840年以降緩められ」 | 確認済み | Panza & Williamson と一致する。 | なし | https://repec.cepr.org/repec/cpr/ceprdp/DP9363.pdf |
| C67 | 4.15 足尾「1890年と1896年の洪水…最初の大きな環境の抗議運動…国家がおおむね…優先した」 | 確認済み | Huffman と一致する。 | なし | https://www.asianstudies.org/wp-content/uploads/nation-versus-people-ashio-and-japans-first-evironmental-crisis.pdf |
| C68 | 4.10 クラーク「1200〜1800年にほぼ横ばい…1400〜1549年頃」「狩猟採集民より良くなく」 | 確認済み | 草稿と一致する。{理論} も適切。 | なし | https://faculty.econ.ucdavis.edu/faculty/gclark/papers/FTA2006-1.pdf |
| C69 | 4.9／5.2 ハンフリーズとシュナイダー「2500件超…低くほぼ変わらなかった」 | 確認済み | EHS の要約と一致する。 | なし | https://ehs.org.uk/spinning-the-industrial-revolution/ |
| C70 | 4.9 アレン「重商主義と帝国主義に支えられた交易の成功」 | 確認済み | 要旨と一致する。 | なし | https://ehs.org.uk/article/why-the-industrial-revolution-was-british-commerce-induced-invention-and-the-scientific-revolution1/ |
| C71 | 4.9 モキイア：知識の2種類、測定・実験・再現性、大気圧と蒸気機関、2025年受賞 | 確認済み | ノーベル財団の解説と一致する。 | なし | https://www.nobelprize.org/uploads/2025/10/popular-economicsciences2025-1.pdf |
| C72 | 6.2 世界システム論「16世紀ごろから…中核と周辺」 | 確認済み | Britannica と一致する。 | なし | https://www.britannica.com/topic/world-systems-theory |
| C73 | §10「1904〜1907年（ドイツ政府の表現では1904〜1908年）」 | 確認済み | Britannica は1904〜07、独外務省とアムネスティは1904〜08。 | なし | https://britannica.com/event/Scramble-for-Africa ／ https://www.auswaertiges-amt.de/en/newsroom/news/-/2463598 |
| C74 | §10「2021年5月28日…「今日の視点から」…30年間で11億ユーロ…「法的な補償請求の根拠にはならない」」 | 修正要 | 日付・「今日の視点から」・許しを請うこと・11億ユーロ・法的請求の否定は独外務省の声明で確認した。しかし「30年間」は同声明にない（アムネスティの記述にある）。また共同宣言は2021年5月に仮署名（initialled）されただけで、2026年時点でも未締結。 | 「…復興と開発の事業に11億ユーロ（30年間で）を拠出すると表明しましたが[[src:auswaertiges-amt-2021-namibia]][[src:amnesty2025-namibia]]、これは「法的な補償請求の根拠にはならない」として…。共同宣言は2021年5月に仮署名されましたが、正式な署名には至っていません。{事実}」 | https://www.auswaertiges-amt.de/en/newsroom/news/-/2463598 ／ https://www.amnesty.org/en/latest/news/2025/10/namibia-germany-must-deliver-reparatory-justice-for-its-brutal-colonial-past/ ／ https://www.auswaertiges-amt.de/en/aussenpolitik/laenderinformationen/namibia-node/namibia-209094 |
| C75 | §10 アムネスティ「代表を交渉から実質的に排除」「2023年に…高等裁判所に違憲訴訟」 | 確認済み | アムネスティ（2025-10-02）と一致する。補足：高等裁判所はドイツを被告に加える申立てを退け、本案は2026年3月11日に延期された。本案の判決の報道は見つからなかった。 | （任意）「2023年にはナミビアの高等裁判所に違憲訴訟が起こされ、2026年11月時点で判決は確認できません。」 | 同上 ／ https://www.namibian.com.na/attempt-to-join-germany-as-party-in-namibian-genocide-case-fails/ |
| C76 | §10「2026年の報道（記事に日付の明記はない）…「最終段階」…」 | 修正要 | B27 と同じ。 | B27 の修正案 | B27 の各URL |
| C77 | §10「2025年4月にはマクロン仏大統領が…合同委員会の設置を発表したが、金銭の賠償は約束していない」 | 修正要 | 2025年4月の時点の記述としては正しい（UN News 2025-04-19）。しかしその後の動きが抜けている。仏国民議会の書面質問への政府答弁（2026-09-15）によれば、委員会は2025年12月5日に発足した。共同議長は Yves Saint-Geours と Gusti-Klara Gaillard-Pourchet。最終報告と勧告は2026年12月に予定され、任務には「ありうる償い」の検討も含まれる。 | 「…合同委員会の設置を発表し、委員会は2025年12月5日に発足しました。マクロン大統領は金銭の賠償を約束していませんが、委員会の任務には1825年の賠償金の影響と「ありうる償い」の検討も含まれ、最終報告は2026年12月に予定されています[[src:un-news-2025-haiti]][[src:assemblee-qe16980]]。{事実}」（`src.assemblee-qe16980`＝Assemblée nationale, Question écrite n° 16980 et réponse du MEAE, 2026-09-15, https://questions.assemblee-nationale.fr/q17/17-16980QE.htm を登録する） | https://news.un.org/en/story/2025/04/1162406 ／ https://questions.assemblee-nationale.fr/q17/17-16980QE.htm |
| C78 | 9-2(3)「現在の価値で約5億6000万ドル」「200億ドル超の上積み」 | 確認済み | UN News は "modern equivalent of roughly $560 million"（NYT 2022）、"more than $20 billion" とする。 | なし | https://news.un.org/en/story/2025/04/1162406 |

## 4. 集計

| 区分 | 件数 | 確認済み | 修正要 | 根拠不足 | 出典不在 |
|---|---|---|---|---|---|
| 自己申告 A（前編） | 9 | 4 | 4（A1, A2, A6, A9） | 1（A4） | 0 |
| 自己申告 B（後編） | 30 | 25 | 4（B2, B8, B16, B27） | 1（B12） | 0 |
| 本文からの抽出 C | 78 | 65 | 11（C09, C19, C23, C24, C28, C40, C52, C53, C74, C76, C77） | 2（C39, C41） | 0 |
| 合計（C76 の重複を除く） | 116 | 94 | 18 | 4 | 0 |

注：C76 は B27 と同じ事項なので、合計では1件として数えた。C14 は「確認済み（任意の改善あり）」として確認済みに数えた。

**未照合（取得の許可が得られず、判定と集計から除いたもの）**：4.2 ガリレオ（1610・1633「異端の強い疑い」）、ケプラー（1609）、4.5 カント（1784、「あえて賢くあれ」など）、8節 ゴードン（年2.82%・年1.2%）、6.5 ロイ（2000）、6.2 Nederman（スミスの「自然的自由」）、6.10 ロストウ（Halperin）。公開前に別途照合すること。

## 5. 系統的な問題

1. **書き写すときに原典の留保が落ちる**：「最大85〜90%」→「約85〜90%」（C28）、代理指標の利回り（C53）、「不動産の価値」→「地価」（C40）、年表の「24.5%」に（推計）がない（A9）、古文の引用を現代語に直して「」に入れている（C09）。数値を写すときは、原文の限定語（as much as、proxy、is said to、at least）を一語ずつ確認すること。
2. **孫引きを一次文献に帰している**：5.6節の0.5%と Solow 5%は HRV 論文の脚注にあるのに、Engerman 1972 を出典にしている（C41）。TNA のページにない2000万ポンド・40%を TNA に帰している（C39）。独外務省の声明にない「30年間」を同声明に帰している（C74）。「どの資料のどの頁にその数字があるか」を出典タグと一対一で対応させること。
3. **解釈が {事実} の文に続いて地の文で書かれ、出典の範囲を越える**：「英国の先行は長くは続かなかった」（B12）、太平天国の鎮圧への常勝軍の関与（C52）、ムハンマド・アリーとイスマーイールの連続（B16）。解釈の文には「（教材の見立て）」かラベルを付けること。
4. **時事が実行時点で古くなる**：§10 は、日付が分かる記事を「日付の明記はない」としていた。また共同宣言が2026年6月時点でも未締結であること、ハイチの合同委員会が2025年12月に発足し最終報告が2026年12月予定であることが抜けていた（B27, C77）。次回（第6回）の実行時に、ハイチ委員会の最終報告とナミビアの議会提出の有無を再確認すること。
5. **sources.json の書誌の欠陥**：`src.royalsociety-phil-trans-history` は `url` が空で、`publisher` に「2015」、`year` に URL と別の ID が入っている（項目がずれている）。`validate.py` で url の空と year の型を検査することを提案する。また、本文で使う資料（Founders Online の議事メモ、Allen 2010 の Keynes Lecture、New Era 2026、国民議会の書面質問）が未登録である。
6. **節によって時期の書き方が違う**：エンゲルスの休止の時期（1780〜1840／19世紀前半／1800〜40）、フラウドの1840〜59年生まれ（171／171〜172）。前編と後編で同じ数値は同じ書き方にそろえること。
7. **視点の面**：本文は非ヨーロッパの側（ハイチ、インド、日本、エジプト、シャム、アフリカ）を厚く扱い、各節に反論を置いている。この点は品質基準を満たしている。中国の部分は列強との関係と太平天国が中心で、清の側の改革（洋務運動など）は扱っていない。オスマン・エジプト・シャムに並べる比較が欠けているので、次の改訂で検討してよい（指摘のみ。修正を要件とはしない）。
